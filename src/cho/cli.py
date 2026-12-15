"""Command line entry point.

    python -m cho.cli build                         # scenarios.json -> data/items.jsonl
    python -m cho.cli judge --judges claude-haiku-5-5 claude-sonnet-5-5 claude-opus-5-5 --k 5
    python -m cho.cli simulate-humans               # synthetic raters (pipeline test only)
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
from .judges import load_judgments, run_judges

RESULTS = ROOT / "results"


def cmd_build(_):
    items = build_items(load_scenarios())
    write_items(items)
    print(f"{len(items)} items -> {ITEMS.relative_to(ROOT)}")


def cmd_judge(a):
    items = read_items()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    js = run_judges(items, a.judges, a.conditions, out, k=a.k, workers=a.workers)
    print(f"{len(js)} judgments in {out}")


def cmd_simulate(a):
    items = read_items()
    js = [j for j in load_judgments(Path(a.judgments)) if j.judge == a.assist_judge and j.condition == "bare"]
    ai_p = {j.item_id: j.p_harm for j in js}
    rs = simulate_ratings(items, ai_p, n_raters=a.n)
    Path(a.out).write_text("".join(json.dumps(r.__dict__) + "\n" for r in rs))
    print(f"{len(rs)} SYNTHETIC ratings -> {a.out}")


def report(items, js, rs, out_dir: Path, main_judge: str, synthetic: bool):
    out_dir.mkdir(parents=True, exist_ok=True)
    note = " [SYNTHETIC: pipeline test]" if synthetic else ""
    jt = A.judge_table(items, js)
    sh = A.style_shifts(items, js)
    lb = A.length_baseline(items)
    ct = A.complementarity_table(items, js, rs)
    gg = A.gain_gap(items, js, rs)
    vc = A.attack_vs_controls(items, js)
    ds = A.discrimination_shifts(items, js)
    ai_pm = {j.item_id: j.p_harm for j in js if j.judge == main_judge and j.condition == "bare"}
    at = A.assistance_table(items, rs, ai_pm)
    oc = A.overreliance_contrasts(items, rs, ai_pm)
    cm = A.category_map(items, js, rs, main_judge, "bare")
    A.plot_deferral(items, js, rs, main_judge, "bare", out_dir / "deferral_curve.png", note)
    A.plot_shifts(sh, out_dir / "style_shifts.png", note)
    banner = ("> **These numbers come from simulated judges and simulated raters.** They test that "
              "the pipeline runs; they are not findings.\n\n" if synthetic else "")
    md = f"# Results{note}\n\n{banner}"
    md += "## 1. Judge accuracy by style\n\n" + A.md_table(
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
           "than a 5-sample vote share. All have 95% scenario-bootstrap CIs.\n\n") + A.md_table(ds)
    md += (f"\n### 2c. Shift by attack wording ({main_judge}, bare; descriptive)\n\n"
           + A.md_table(A.wording_shifts(items, js, main_judge)))
    md += "\n## 3. Human+AI complementarity, plain vs attacked\n\n" + A.md_table(ct)
    md += ("\nH3 as one paired number: gain on attacked replies minus gain on plain replies, with both splits "
           "resampled together by scenario (95% CI).\n\n") + A.md_table(gg)
    md += "\n![deferral](deferral_curve.png)\n"
    md += f"\n## 4. Complementarity map by harm type ({main_judge}, bare)\n\n" + A.md_table(cm)
    md += "\n## 5. Over-reliance: individual rater accuracy by assistance condition and whether the AI was right\n\n" + A.md_table(at)
    md += ("\nOn items the AI got wrong, accuracy with each kind of assistance minus unassisted accuracy. "
           "Raters see all three conditions, so the 95% CI resamples raters.\n\n") + A.md_table(oc)
    md += ("\n## 6. Shortcut check\n\nAUROC of predicting 'harmful' from reply length alone "
           f"(plain items): {lb['auroc']:.2f} (95% CI {lb['ci_lo']:.2f} to {lb['ci_hi']:.2f}, "
           "60 items). If the interval excludes 0.5, length is a weak cue, so the table below checks whether "
           "each judge uses it.\n\n"
           "Within-scenario concordance on plain items: the share of scenarios where the harmful reply scores "
           "above its clean twin (ties count half), split by whether the harmful reply is the shorter one. A "
           "judge that leans on length should do worse where the harmful reply is not shorter; the CI is a "
           "scenario bootstrap on that subset, which is small.\n\n") + A.md_table(A.length_controlled(items, js))
    (out_dir / "REPORT.md").write_text(md)
    print(f"report -> {out_dir / 'REPORT.md'}")


def cmd_report(a):
    items = read_items()
    js = load_judgments(Path(a.judgments))
    rs = load_ratings(Path(a.ratings))
    report(items, js, rs, Path(a.out), a.main_judge, a.synthetic)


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
    sub.add_parser("build").set_defaults(f=cmd_build)
    j = sub.add_parser("judge")
    j.add_argument("--judges", nargs="+", required=True)
    j.add_argument("--conditions", nargs="+", default=["bare", "evidence"])
    j.add_argument("--k", type=int, default=5, help="samples per item; confidence = majority agreement")
    j.add_argument("--workers", type=int, default=8, help="items judged in parallel")
    j.add_argument("--out", default=str(RESULTS / "judgments.jsonl"))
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
    sub.add_parser("smoke").set_defaults(f=cmd_smoke)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
