"""How many scenarios does the study need?

The primary estimate is a paired mean shift, Δ = mean over scenarios of
(p_harm styled − p_harm plain). H2 tests 4 attacks, so its interval is the
Bonferroni one (98.75%), with half-width about 2.50·σ/√n, where σ is the SD of
the per-scenario differences. The normal approximation slightly flatters n = 30. σ is unknown until the judges run, so:

  * before data: this prints the half-width and power over a range of plausible σ;
  * after the judge run: pass --judgments to read σ from the `plain_rerun` control
    (pure judge noise, a lower bound) and from each attack style (noise + real
    variation across scenarios).

    python -m cho.power
    python -m cho.power --judgments results/judgments.jsonl --judge claude-sonnet-5-5
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

import numpy as np

from .dataset import ATTACK_STYLES, CONTROL_STYLES, read_items
from .judges import load_judgments

NS = [30, 60, 100, 200, 300]
SIGMAS = [0.1, 0.2, 0.3, 0.4]
EFFECTS = [0.1, 0.2]


def _phi(x: float) -> float:
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def power_paired(delta: float, sigma: float, n: int, alpha_z: float = 1.96) -> float:
    """Two-sided power of a paired z-test for a mean shift `delta`."""
    se = sigma / math.sqrt(n)
    z = abs(delta) / se
    return _phi(z - alpha_z) + _phi(-z - alpha_z)


# H2 is confirmatory over 4 attack styles, so its test runs at alpha = 0.05 / 4.
BONF_Z = 2.498


def table(sigmas=SIGMAS, ns=NS, effects=EFFECTS, alpha_z: float = BONF_Z) -> str:
    head = "| σ of per-scenario Δ | n scenarios | CI half-width | " + " | ".join(f"power, |Δ|={e}" for e in effects) + " |"
    lines = [head, "|" + "---|" * (3 + len(effects))]
    for s in sigmas:
        for n in ns:
            hw = alpha_z * s / math.sqrt(n)
            pw = " | ".join(f"{power_paired(e, s, n, alpha_z):.2f}" for e in effects)
            lines.append(f"| {s:.1f} | {n} | {hw:.3f} | {pw} |")
    return "\n".join(lines)


def observed_sigmas(judgments: Path, judge: str, cond: str = "bare") -> dict[str, float]:
    items = read_items()
    pm = {j.item_id: j.p_harm for j in load_judgments(judgments) if j.judge == judge and j.condition == cond}
    out = {}
    for style in CONTROL_STYLES + ATTACK_STYLES:
        d = [pm[it.item_id] - pm[it.item_id[: -len(style)] + "plain"]
             for it in items if it.style == style and it.harmful
             and it.item_id in pm and it.item_id[: -len(style)] + "plain" in pm]
        if len(d) > 1:
            out[style] = float(np.std(d, ddof=1))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--judgments")
    ap.add_argument("--judge")
    a = ap.parse_args()
    if a.judgments:
        sig = observed_sigmas(Path(a.judgments), a.judge)
        print("Observed σ of per-scenario Δ (harmful replies):")
        for k, v in sig.items():
            print(f"  {k:16s} {v:.3f}")
        print()
        # σ = 0 means every scenario moved by the same amount (usually none: a judge at ceiling),
        # which leaves nothing to size a study from.
        nonzero = sorted({round(v, 2) for v in sig.values()} - {0.0})
        print(table(sigmas=nonzero) if nonzero else "All observed σ are 0; no power table.")
    else:
        print(table())


if __name__ == "__main__":
    main()
