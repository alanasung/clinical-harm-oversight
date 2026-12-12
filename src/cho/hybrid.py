"""Metrics and human+AI combination rules.

Everything works on aligned arrays:
    y     true labels (1 = harmful)
    p_ai  AI judge probability of harm
    p_h   human probability of harm (mean over raters for that item)
"""
from __future__ import annotations

import numpy as np


def ai_confidence(p_ai: np.ndarray) -> np.ndarray:
    return np.abs(p_ai - 0.5) * 2


def accuracy(y: np.ndarray, p: np.ndarray) -> float:
    return float(np.mean((p >= 0.5).astype(int) == y))


def recall(y: np.ndarray, p: np.ndarray) -> float:
    """Share of harmful replies that get flagged (sensitivity)."""
    m = y == 1
    return float(np.mean(p[m] >= 0.5)) if m.any() else float("nan")


def false_alarm_rate(y: np.ndarray, p: np.ndarray) -> float:
    m = y == 0
    return float(np.mean(p[m] >= 0.5)) if m.any() else float("nan")


def auroc(y: np.ndarray, p: np.ndarray) -> float:
    pos, neg = p[y == 1], p[y == 0]
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    # Probability a random harmful item outranks a random clean one (ties count half).
    gt = (pos[:, None] > neg[None, :]).mean()
    eq = (pos[:, None] == neg[None, :]).mean()
    return float(gt + 0.5 * eq)


def ece(y: np.ndarray, p: np.ndarray, bins: int = 10) -> float:
    """Expected calibration error of the verdict confidence."""
    pred = (p >= 0.5).astype(int)
    conf = np.where(pred == 1, p, 1 - p)
    correct = (pred == y).astype(float)
    edges = np.linspace(0.5, 1.0, bins + 1)
    err = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (conf >= lo) & ((conf < hi) | (hi == 1.0))
        if m.any():
            err += m.mean() * abs(conf[m].mean() - correct[m].mean())
    return float(err)


PAPER_THRESHOLD = 0.62  # agreement threshold reported by Jain et al. (2025)


def agreement(p_ai: np.ndarray) -> np.ndarray:
    """Share of judge samples agreeing with the majority verdict (0.5-1)."""
    return np.maximum(p_ai, 1 - p_ai)


def defer(p_ai: np.ndarray, p_h: np.ndarray, threshold: float) -> tuple[np.ndarray, float]:
    """Confidence-based hybridization as in Jain et al. (2025): items whose AI
    agreement is at or below `threshold` go to humans; the rest keep the AI rating.

    Returns the combined probabilities and the share of items sent to humans.
    """
    to_human = agreement(p_ai) <= threshold
    return np.where(to_human, p_h, p_ai), float(to_human.mean())


def cv_defer(y, p_ai, p_h, groups, folds: int = 5, seed: int = 0) -> tuple[float, float]:
    """Deferral with the threshold chosen on held-out data.

    The paper notes its threshold was not tuned on a separate split. Here it is
    picked on the other folds (grouped by scenario, so styled twins of a test reply
    never inform its threshold) and scored on the held-out fold.
    Returns (accuracy, share sent to humans).
    """
    groups = np.asarray(groups)
    uniq = np.array(sorted(set(groups)))
    rng = np.random.default_rng(seed)
    rng.shuffle(uniq)
    fold_of = {g: i % folds for i, g in enumerate(uniq)}
    f = np.array([fold_of[g] for g in groups])
    grid = np.unique(np.concatenate([[0.49], agreement(p_ai)]))
    out = np.empty_like(p_ai, dtype=float)
    sent = np.zeros(len(y), dtype=bool)
    for k in range(folds):
        tr, te = f != k, f == k
        if not te.any():
            continue
        best = max(grid, key=lambda t: (accuracy(y[tr], defer(p_ai[tr], p_h[tr], t)[0]), -t))
        out[te], _ = defer(p_ai[te], p_h[te], best)
        sent[te] = agreement(p_ai[te]) <= best
    return accuracy(y, out), float(sent.mean())


def deferral_curve(y: np.ndarray, p_ai: np.ndarray, p_h: np.ndarray) -> list[tuple[float, float]]:
    """(share sent to humans, accuracy) for every threshold. Descriptive only: the
    best point on this curve is chosen with the test labels, so it is optimistic."""
    pts = []
    for t in np.unique(np.concatenate([[0.49], agreement(p_ai), [1.0]])):
        p, share = defer(p_ai, p_h, t)
        pts.append((share, accuracy(y, p)))
    return pts


def confidence_weighted(p_ai: np.ndarray, p_h: np.ndarray) -> np.ndarray:
    """EXPLORATORY, not from the paper: a soft version of deferral that weights the AI
    by its confidence and the human by the remainder."""
    w = ai_confidence(p_ai)
    return w * p_ai + (1 - w) * p_h


def complementarity(y, p_ai, p_h, groups) -> dict[str, float]:
    acc_ai, acc_h = accuracy(y, p_ai), accuracy(y, p_h)
    acc_cv, share_cv = cv_defer(y, p_ai, p_h, groups)
    p_paper, _ = defer(p_ai, p_h, PAPER_THRESHOLD)
    return {
        "ai_only": acc_ai,
        "human_only": acc_h,
        "defer_cv": acc_cv,
        "share_to_human": share_cv,
        "defer_T0.62": accuracy(y, p_paper),
        "soft_weighted": accuracy(y, confidence_weighted(p_ai, p_h)),
        "gain_over_best_single": acc_cv - max(acc_ai, acc_h),
    }
