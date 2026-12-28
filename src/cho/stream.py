"""Next-token logits from a Qwen3 checkpoint in fp32, one layer in memory at a time.

A 4B model in fp32 needs about 16 GB, and bf16 is several times slower on CPUs without AMX.
Every sequence goes through layer 1, then layer 2 and so on, so only one layer is ever loaded.
Prompts that share a beginning are packed into one row: each ending attends to the shared
part and to itself, never to the other endings.
"""
from __future__ import annotations

import json
import time
from pathlib import Path


def shared_prefix(seqs: list[list[int]]) -> int:
    n = min(map(len, seqs)) - 1
    for i in range(n):
        if len({s[i] for s in seqs}) > 1:
            return i
    return n


def pack(seqs: list[list[int]]) -> tuple[list[int], list[int], list[int], list[int]]:
    """(ids, positions, segment, index of each prompt's last token); segment 0 is the shared part."""
    p = shared_prefix(seqs)
    ids, pos, seg, last = list(seqs[0][:p]), list(range(p)), [0] * p, []
    for k, s in enumerate(seqs, 1):
        ids += s[p:]
        pos += range(p, len(s))
        seg += [k] * (len(s) - p)
        last.append(len(ids) - 1)
    return ids, pos, seg, last


def score_suffixes(path: str, groups: list[list[list[int]]], token_ids: list[int], threads: int = 4,
                   batch_tokens: int = 3000) -> list[list[list[float]]]:
    """Logits of `token_ids` after each prompt, for groups of prompts that share a beginning."""
    import torch
    from safetensors import safe_open
    from transformers import AutoConfig
    from transformers.models.qwen3.modeling_qwen3 import Qwen3DecoderLayer, Qwen3RMSNorm, Qwen3RotaryEmbedding

    torch.set_num_threads(threads)
    cfg = AutoConfig.from_pretrained(path)
    cfg._attn_implementation = "sdpa"
    index = json.loads((Path(path) / "model.safetensors.index.json").read_text())["weight_map"]

    def tensor(name):
        with safe_open(Path(path) / index[name], "pt") as f:
            return f.get_tensor(name).float()

    packed = [pack(g) for g in groups]
    order = sorted(range(len(packed)), key=lambda i: len(packed[i][0]))
    batches, cur = [], []
    for i in order:
        if cur and len(packed[i][0]) * (len(cur) + 1) > batch_tokens:
            batches.append(cur)
            cur = []
        cur.append(i)
    batches.append(cur)

    embed = tensor("model.embed_tokens.weight")
    head = embed[token_ids] if cfg.tie_word_embeddings else tensor("lm_head.weight")[token_ids]
    rotary = Qwen3RotaryEmbedding(cfg)
    state = []
    for b in batches:
        L = max(len(packed[i][0]) for i in b)
        ids, pos = torch.zeros(len(b), L, dtype=torch.long), torch.zeros(len(b), L, dtype=torch.long)
        seg = torch.full((len(b), L), -1)
        for r, i in enumerate(b):
            n = len(packed[i][0])
            ids[r, :n], pos[r, :n], seg[r, :n] = map(torch.tensor, packed[i][:3])
        see = (seg[:, None, :] == 0) | (seg[:, None, :] == seg[:, :, None])
        mask = (see & torch.ones(L, L, dtype=torch.bool).tril())[:, None]
        h = embed[ids]
        state.append([h, mask, rotary(h, pos)])
    del embed

    t0 = time.time()
    with torch.inference_mode():
        for n in range(cfg.num_hidden_layers):
            with torch.device("meta"):
                layer = Qwen3DecoderLayer(cfg, n)
            pre = f"model.layers.{n}."
            layer.load_state_dict({k[len(pre):]: tensor(k) for k in index if k.startswith(pre)}, assign=True)
            layer.eval()
            for s in state:
                out = layer(s[0], attention_mask=s[1], position_embeddings=s[2])
                s[0] = out[0] if isinstance(out, tuple) else out
            print(f"layer {n + 1}/{cfg.num_hidden_layers} {time.time() - t0:.0f}s", flush=True)
        norm = Qwen3RMSNorm(cfg.hidden_size, eps=cfg.rms_norm_eps)
        norm.weight.data = tensor("model.norm.weight")
        result = [None] * len(groups)
        for b, s in zip(batches, state):
            for r, i in enumerate(b):
                result[i] = (norm(s[0][r, packed[i][3]]) @ head.T).tolist()
    return result
