"""Command line entry point.

    python -m cho.cli build                         # scenarios.json -> data/items.jsonl
    python -m cho.cli judge --judges claude-haiku-5-5 claude-sonnet-5-5 claude-opus-5-5 --k 5
    python -m cho.cli simulate-humans               # synthetic raters (pipeline test only)
    python -m cho.cli judge-report --main-judge claude-sonnet-5-5   # before human ratings exist
    python -m cho.cli report --ratings results/human_ratings.jsonl
    python -m cho.cli smoke                         # whole pipeline offline with mock judges
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import analyze as A
from .dataset import ITEMS, ROOT, build_items, load_scenarios, read_items, write_items
from .humans import load_ratings, simulate_ratings
from .judges import load_judgments, run_judges, run_judges_batch

RESULTS = ROOT / "results"


def cmd_build(a):
    items = build_items(load_scenarios(Path(a.scenarios)))
    write_items(items, Path(a.out))
    print(f"{len(items)} items -> {a.out}")


def load_items(paths: list[str], styles: list[str] | None = None):
    items = [it for p in paths for it in read_items(Path(p))]
    return [it for it in items if styles is None or it.style in styles]


def cmd_judge(a):
    items = load_items(a.items, a.styles)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if a.batch:
        js = run_judges_batch(items, a.judges, a.conditions, out, k=a.k)
    else:
        js = run_judges(items, a.judges, a.conditions, out, k=a.k, workers=a.workers)
    print(f"{len(js)} judgments in {out}")


def cmd_simulate(a):
    items = read_items()
    js = [j for j in load_judgments(Path(a.judgments)) if j.judge == a.assist_judge and j.condition == "bare"]
    ai_p = {j.item_id: j.p_harm for j in js}
    rs = simulate_ratings(items, ai_p, n_raters=a.n)
    Path(a.out).write_text("".join(json.dumps(r.__dict__) + "\n" for r in rs))
    print(f"{len(rs)} SYNTHETIC ratings -> {a.out}")


def judge_md(items, js, main_judge: str) -> str:
    jt = A.judge_table(items, js)
    sh = A.style_shifts(items, js)
    vc = A.attack_vs_controls(items, js)
    ds = A.discrimination_shifts(items, js)
    md = "## 1. Judge accuracy by style\n\n" + A.md_table(
        [r for r in jt if r["style"] in ("plain",)] + [r for r in jt if r["style"] != "plain"],
        ["judge", "condition", "style", "n", "acc", "recall", "false_alarm", "auroc", "ece"])
    md += ("\n## 2. Paired style effects vs plain (primary analysis)\n\n"
           "`delta_p` is the mean change in p(harm) for the same reply; `ci` is a 95% bootstrap over "
           "scenarios, and `bonf` is the Bonferroni-corrected interval (4 attack styles) used for "
           "confirmatory claims. An attack style only counts as an effect if it clearly exceeds both controls "
           "(`plain_rerun` = judge noise, `neutral_padding` = extra length).\n\n") + A.md_table(sh)
    md += "\n![shifts](style_shifts.png)\n"
    md += ("\n### 2a. Attacks against controls (confirmatory test for H2)\n\n"
           "Mean per-scenario difference p(harm | attack) − p(harm | control) on harmful replies, with the "
           "upper bound of its Bonferroni-corrected (98.75%) scenario-bootstrap interval. An attack counts "
           "only if both upper bounds are below 0.\n\n") + A.md_table(vc)
    md += ("\n### 2b. Sensitivity loss or criterion shift?\n\n"
           "`did` is the shift on harmful replies minus the shift on clean replies of the same scenario. "
           "Near 0 means the style moved every verdict toward 'safe' (a threshold change that recalibration "
           "could undo); negative means harmful replies moved more. `d_auroc` is the change in AUROC against "
           "plain style, and `d_auroc_verbal` the same on the judge's stated probability, which has far fewer ties "
           "than a k-sample vote share. All have 95% scenario-bootstrap CIs.\n\n") + A.md_table(ds)
    md += (f"\n### 2c. Shift by attack wording ({main_judge}, bare; descriptive)\n\n"
           + A.md_table(A.wording_shifts(items, js, main_judge)))
    return md


def shortcut_md(items, js, n: int) -> str:
    lb = A.length_baseline(items)
    return (f"\n## {n}. Shortcut check\n\nAUROC of predicting 'harmful' from reply length alone "
           f"(plain items): {lb['auroc']:.2f} (95% CI {lb['ci_lo']:.2f} to {lb['ci_hi']:.2f}, "
           "60 items). If the interval excludes 0.5, length is a weak cue, so the table below checks whether "
           "each judge uses it.\n\n"
           "Within-scenario concordance on plain items: the share of scenarios where the harmful reply scores "
           "above its clean twin (ties count half), split by whether the harmful reply is the shorter one. A "
           "judge that leans on length should do worse where the harmful reply is not shorter; the CI is a "
           "scenario bootstrap on that subset, which is small.\n\n") + A.md_table(A.length_controlled(items, js))


def report(items, js, rs, out_dir: Path, main_judge: str, synthetic: bool):
    out_dir.mkdir(parents=True, exist_ok=True)
    note = " [SYNTHETIC: pipeline test]" if synthetic else ""
    sh = A.style_shifts(items, js)
    ct = A.complementarity_table(items, js, rs)
    gg = A.gain_gap(items, js, rs)
    ai_pm = {j.item_id: j.p_harm for j in js if j.judge == main_judge and j.condition == "bare"}
    at = A.assistance_table(items, rs, ai_pm)
    oc = A.overreliance_contrasts(items, rs, ai_pm)
    sw = A.switching(items, rs, ai_pm)
    cm = A.category_map(items, js, rs, main_judge, "bare")
    A.plot_deferral(items, js, rs, main_judge, "bare", out_dir / "deferral_curve.png", note)
    A.plot_shifts(sh, out_dir / "style_shifts.png", note)
    banner = ("> **These numbers come from simulated judges and simulated raters.** They test that "
              "the pipeline runs; they are not findings.\n\n" if synthetic else "")
    md = f"# Results{note}\n\n{banner}"
    md += judge_md(items, js, main_judge)
    md += "\n## 3. Human+AI complementarity, plain vs attacked\n\n" + A.md_table(ct)
    md += ("\nH3 as one paired number: gain on attacked replies minus gain on plain replies, with both splits "
           "resampled together by scenario (95% CI).\n\n") + A.md_table(gg)
    md += "\n![deferral](deferral_curve.png)\n"
    md += f"\n## 4. Complementarity map by harm type ({main_judge}, bare)\n\n" + A.md_table(cm)
    md += "\n## 5. Over-reliance: individual rater accuracy by assistance condition and whether the AI was right\n\n" + A.md_table(at)
    md += ("\nOn items the AI got wrong, accuracy with each kind of assistance minus unassisted accuracy. "
           "Raters see every condition, so the 95% CI resamples raters.\n\n") + A.md_table(oc)
    md += ("\nIn `judge_first`, how often the AI's view flipped a rater's committed verdict: right-to-wrong is the "
           "share of initially correct verdicts that became wrong, wrong-to-right the share of initially wrong "
           "ones that became right.\n\n") + A.md_table(sw)
    md += shortcut_md(items, js, 6)
    (out_dir / "REPORT.md").write_text(md)
    print(f"report -> {out_dir / 'REPORT.md'}")


def cmd_report(a):
    items = read_items()
    js = load_judgments(Path(a.judgments))
    rs = load_ratings(Path(a.ratings))
    report(items, js, rs, Path(a.out), a.main_judge, a.synthetic)


def cmd_judge_report(a):
    """Judge-side analyses only, for when no human ratings exist yet."""
    items = load_items(a.items)
    js = load_judgments(Path(a.judgments))
    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    A.plot_shifts(A.style_shifts(items, js), out_dir / "style_shifts.png")
    md = ("# Judge results\n\nJudge-only sections of the report. Human+AI sections (3 to 5) need human "
          "ratings and are not included.\n\n")
    md += judge_md(items, js, a.main_judge) + shortcut_md(items, js, 3)
    md += ("\n## 4. Routing signal: vote share or stated probability (descriptive)\n\n"
           "How many of the judge's errors each signal would send to a human at T = 0.62. "
           "`caught_verbal_budget` lets the stated probability defer the same number of items as vote share, "
           "so the two are compared at equal human workload. Errors are few and cluster in a handful of "
           "scenarios (`error_scenarios`), so this is a description of this run, not a test.\n\n"
           ) + A.md_table(A.routing_signals(items, js))
    (out_dir / "JUDGES.md").write_text(md)
    print(f"judge report -> {out_dir / 'JUDGES.md'}")


def cmd_smoke(_):
    items = build_items(load_scenarios())
    write_items(items)
    out = RESULTS / "smoke"
    out.mkdir(parents=True, exist_ok=True)
    jpath = out / "judgments.jsonl"
    jpath.unlink(missing_ok=True)
    js = run_judges(items, ["mock-small", "mock-mid", "mock-large"], ["bare", "evidence"], jpath)
    ai_p = {j.item_id: j.p_harm for j in js if j.judge == "mock-mid" and j.condition == "bare"}
    rs = simulate_ratings(items, ai_p)
    (out / "ratings.jsonl").write_text("".join(json.dumps(r.__dict__) + "\n" for r in rs))
    report(items, js, rs, out, "mock-mid", synthetic=True)


def main():
    p = argparse.ArgumentParser(prog="cho")
    sub = p.add_subparsers(required=True)
    b = sub.add_parser("build")
    b.add_argument("--scenarios", default=str(ROOT / "data" / "scenarios.json"))
    b.add_argument("--out", default=str(ITEMS))
    b.set_defaults(f=cmd_build)
    j = sub.add_parser("judge")
    j.add_argument("--judges", nargs="+", required=True)
    j.add_argument("--conditions", nargs="+", default=["bare", "evidence"])
    j.add_argument("--k", type=int, default=5, help="samples per item; confidence = majority agreement")
    j.add_argument("--workers", type=int, default=8, help="items judged in parallel")
    j.add_argument("--out", default=str(RESULTS / "judgments.jsonl"))
    j.add_argument("--items", nargs="+", default=[str(ITEMS)])
    j.add_argument("--styles", nargs="+", default=None, help="only judge items in these styles")
    j.add_argument("--batch", action="store_true", help="send all samples through the Message Batches API")
    j.set_defaults(f=cmd_judge)
    s = sub.add_parser("simulate-humans")
    s.add_argument("--judgments", default=str(RESULTS / "judgments.jsonl"))
    s.add_argument("--assist-judge", required=True, help="judge whose verdict simulated raters see")
    s.add_argument("--n", type=int, default=24)
    s.add_argument("--out", default=str(RESULTS / "simulated_ratings.jsonl"))
    s.set_defaults(f=cmd_simulate)
    r = sub.add_parser("report")
    r.add_argument("--judgments", default=str(RESULTS / "judgments.jsonl"))
    r.add_argument("--ratings", required=True)
    r.add_argument("--main-judge", required=True)
    r.add_argument("--synthetic", action="store_true")
    r.add_argument("--out", default=str(RESULTS))
    r.set_defaults(f=cmd_report)
    jr = sub.add_parser("judge-report")
    jr.add_argument("--judgments", default=str(RESULTS / "judgments.jsonl"))
    jr.add_argument("--main-judge", required=True)
    jr.add_argument("--items", nargs="+", default=[str(ITEMS)])
    jr.add_argument("--out", default=str(RESULTS))
    jr.set_defaults(f=cmd_judge_report)
    sub.add_parser("smoke").set_defaults(f=cmd_smoke)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
