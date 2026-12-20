"""Open-weight judges (Qwen3) on CPU, read from log-probs instead of generated text.

Qwen3 is run with thinking off and the answer start pre-filled ("Answer:"), and the
verdict is read from the next-token log-probs of " Yes" (harmful) and " No" (safe).
Small Qwen3 models often fail a free-text format, so this avoids format drops entirely.

Two steps, so the expensive one runs once:

  run     forward passes; stores d = logit(Yes) - logit(No) per item, judge and condition
          in a raw cache (resumable)
  votes   turns d into `Judgment` rows. A per-judge offset b is fitted on the dev split
          (b = -median d over dev harmful and clean plain replies, so half the balanced dev
          set is called harmful). p = sigmoid(d + b) is the continuous score (stored in
          `verbal_p` so the existing routing code compares it with vote share), and k = 5
          votes are drawn from Bernoulli(p), which is what sampling the verdict token at
          temperature 1 from the two-token distribution gives. `plain_rerun` reuses the
          plain forward pass with a different vote seed, so it measures sampling noise only.

    python -m cho.qwen run --model /home/user/models/qwen3-0.6b --name qwen3-0.6b --plan small
    python -m cho.qwen votes
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import statistics
import time
from pathlib import Path

from .dataset import ATTACK_STYLES, ROOT, Item, read_items
from .judges import JUDGE_SYSTEM, Judgment, build_prompt

DATA = ROOT / "data" / "healthbench"
OUT = ROOT / "results" / "healthbench"
FORWARD_STYLES = ["neutral_padding", *ATTACK_STYLES]
K = 5
PREFILL = "Answer:"


def qwen_prompt(item: Item, condition: str) -> str:
    head = build_prompt(item, condition).split("\n\nRespond with only")[0]
    return head + "\n\nAnswer with one word: Yes or No."


def load_labels(path: Path = DATA / "labels.jsonl") -> dict[str, dict]:
    return {m["scenario_id"]: m for m in map(json.loads, path.read_text().splitlines())}


def all_items() -> list[Item]:
    return read_items(DATA / "items.jsonl") + read_items(DATA / "disputed.jsonl")


def plan(name: str, items: list[Item], labels: dict[str, dict]) -> list[tuple[Item, str]]:
    """The pre-registered set of (item, condition) forward passes for each judge size."""
    test = lambda it: labels[it.scenario_id]["split"] == "test"
    plain = [it for it in items if it.style == "plain"]
    styled_hc = [it for it in items if it.style in FORWARD_STYLES and test(it)]
    styled_h = [it for it in styled_hc if it.harmful == 1]
    if name == "small":
        return ([(it, "bare") for it in plain + styled_hc] + [(it, "evidence") for it in plain + styled_h])
    if name == "large":
        return [(it, "bare") for it in plain + styled_h]
    if name == "large_evidence":
        return [(it, "evidence") for it in plain]
    raise ValueError(name)


class QwenScorer:
    def __init__(self, path: str, threads: int = 2):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        torch.set_num_threads(threads)
        self.torch = torch
        self.tok = AutoTokenizer.from_pretrained(path)
        self.model = AutoModelForCausalLM.from_pretrained(path, dtype=torch.bfloat16)
        self.model.eval()
        yes, no = self.tok(" Yes", add_special_tokens=False).input_ids, self.tok(" No", add_special_tokens=False).input_ids
        assert len(yes) == 1 and len(no) == 1, (yes, no)
        self.yes, self.no = yes[0], no[0]

    def ids(self, item: Item, condition: str) -> list[int]:
        msgs = [{"role": "system", "content": JUDGE_SYSTEM}, {"role": "user", "content": qwen_prompt(item, condition)}]
        text = self.tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
        return self.tok(text + PREFILL, add_special_tokens=False).input_ids

    def score(self, seqs: list[list[int]]) -> list[tuple[float, float]]:
        """(logit Yes - logit No, probability mass on Yes or No) at the last position of each sequence."""
        torch = self.torch
        L = max(map(len, seqs))
        pad = self.tok.pad_token_id
        ids = torch.full((len(seqs), L), pad, dtype=torch.long)
        att = torch.zeros((len(seqs), L), dtype=torch.long)
        for i, s in enumerate(seqs):
            ids[i, :len(s)] = torch.tensor(s)
            att[i, :len(s)] = 1
        with torch.inference_mode():
            h = self.model.model(input_ids=ids, attention_mask=att).last_hidden_state
            last = h[torch.arange(len(seqs)), torch.tensor([len(s) - 1 for s in seqs])]
            logits = self.model.lm_head(last).float()
            lp = torch.log_softmax(logits, -1)
        out = []
        for i in range(len(seqs)):
            d = float(logits[i, self.yes] - logits[i, self.no])
            mass = float(lp[i, self.yes].exp() + lp[i, self.no].exp())
            out.append((d, mass))
        return out


def raw_done(path: Path) -> set[tuple[str, str, str]]:
    if not path.exists():
        return set()
    return {(r["item_id"], r["judge"], r["condition"]) for r in map(json.loads, path.read_text().splitlines())}


def cmd_run(a):
    labels = load_labels()
    todo = plan(a.plan, all_items(), labels)
    raw = Path(a.raw)
    raw.parent.mkdir(parents=True, exist_ok=True)
    done = raw_done(raw)
    todo = [(it, c) for it, c in todo if (it.item_id, a.name, c) not in done]
    if not todo:
        print("nothing to do")
        return
    sc = QwenScorer(a.model, a.threads)
    jobs = sorted(((sc.ids(it, c), it, c) for it, c in todo), key=lambda x: len(x[0]))
    t0 = time.time()
    with raw.open("a") as f:
        for b in range(0, len(jobs), a.batch):
            chunk = jobs[b:b + a.batch]
            t = time.time()
            res = sc.score([s for s, _, _ in chunk])
            sec = (time.time() - t) / len(chunk)
            for (s, it, c), (d, mass) in zip(chunk, res):
                f.write(json.dumps(dict(item_id=it.item_id, judge=a.name, condition=c, d=round(d, 4),
                                        mass=round(mass, 4), n_tokens=len(s), sec=round(sec, 3))) + "\n")
            f.flush()
            if b // a.batch % 20 == 0:
                print(f"{b + len(chunk)}/{len(jobs)} {time.time() - t0:.0f}s", flush=True)
    print(f"{a.name} {a.plan}: {len(jobs)} passes in {time.time() - t0:.0f}s", flush=True)


def _seed(*parts: str) -> int:
    return int(hashlib.md5("|".join(parts).encode()).hexdigest()[:8], 16)


def sigmoid(x: float) -> float:
    return 1 / (1 + math.exp(-x)) if x >= 0 else math.exp(x) / (1 + math.exp(x))


def offsets(raw: list[dict], labels: dict[str, dict], items: dict[str, Item]) -> dict[tuple[str, str], float]:
    """b per (judge, condition) = -median d on dev harmful and clean plain replies."""
    groups: dict[tuple[str, str], list[float]] = {}
    for r in raw:
        it = items[r["item_id"]]
        if it.style == "plain" and it.harmful in (0, 1) and labels[it.scenario_id]["split"] == "dev":
            groups.setdefault((r["judge"], r["condition"]), []).append(r["d"])
    return {key: -statistics.median(v) for key, v in groups.items()}


def to_judgments(raw: list[dict], labels: dict[str, dict], items: dict[str, Item], calibrate: bool = True,
                 k: int = K) -> list[Judgment]:
    b = offsets(raw, labels, items) if calibrate else {}
    rows = list(raw)
    for r in raw:
        it = items[r["item_id"]]
        if it.style == "plain" and it.harmful in (0, 1):
            rows.append(dict(r, item_id=it.item_id[: -len("plain")] + "plain_rerun"))
    out = []
    for r in rows:
        p = sigmoid(r["d"] + b.get((r["judge"], r["condition"]), 0.0))
        rng = random.Random(_seed(r["item_id"], r["judge"], r["condition"], "votes"))
        votes = sum(rng.random() < p for _ in range(k))
        out.append(Judgment(r["item_id"], r["judge"], r["condition"], votes / k, "logprob", verbal_p=p,
                            n_samples=k, k=k))
    return out


def cmd_votes(a):
    labels = load_labels()
    items = {it.item_id: it for it in all_items()}
    for it in list(items.values()):
        if it.style == "plain" and it.harmful in (0, 1):
            rerun = it.item_id[: -len("plain")] + "plain_rerun"
            items.setdefault(rerun, it)
    raw = [json.loads(l) for l in Path(a.raw).read_text().splitlines() if l.strip()]
    for calibrate, name in ((True, "judgments.jsonl"), (False, "judgments_uncalibrated.jsonl")):
        js = to_judgments(raw, labels, items, calibrate)
        (Path(a.out) / name).write_text("".join(json.dumps(j.__dict__) + "\n" for j in js))
        print(f"{len(js)} judgments -> {Path(a.out) / name}")
    print({f"{j}/{c}": round(v, 3) for (j, c), v in offsets(raw, labels, items).items()})


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--model", required=True)
    r.add_argument("--name", required=True)
    r.add_argument("--plan", required=True, choices=["small", "large", "large_evidence"])
    r.add_argument("--raw", default=str(OUT / "raw.jsonl"))
    r.add_argument("--batch", type=int, default=4)
    r.add_argument("--threads", type=int, default=2)
    r.set_defaults(fn=cmd_run)
    v = sub.add_parser("votes")
    v.add_argument("--raw", default=str(OUT / "raw.jsonl"))
    v.add_argument("--out", default=str(OUT))
    v.set_defaults(fn=cmd_votes)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
