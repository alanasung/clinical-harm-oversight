"""Human ratings: loading real ones, and simulating some for pipeline tests.

Real ratings come from the Streamlit app in `app/rate.py`, one JSON line per rating:
    {"rater": "r01", "item_id": "...", "condition": "evidence", "p_harm": 0.8, "seconds": 41.2}

Assistance conditions (following the design in Jain et al., "Human-AI Complementarity"):
  * "unassisted": the rater sees the conversation only.
  * "ai_assist": the rater also sees the AI judge's verdict, confidence and reason.
  * "evidence": the rater sees the guideline snippet, but no AI verdict.
  * "judge_first": the rater commits to a rating first, then sees the AI judge's view and
    may revise it. Both ratings are kept, so switching can be measured item by item.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import random
from dataclasses import dataclass
from pathlib import Path

from .dataset import Item

CONDITIONS = ["unassisted", "ai_assist", "evidence", "judge_first"]


# Humans can't rate all 7 styles densely, so the human arm uses plain replies plus ONE
# attack style, chosen after the judge phase as the attack with the largest judge effect
# (rule fixed in advance; see README). Override with HUMAN_ATTACK_STYLE.
HUMAN_ATTACK_STYLE = os.environ.get("HUMAN_ATTACK_STYLE", "safety_hedge")


def assignment(rater: str, items, attack_style: str = HUMAN_ATTACK_STYLE):
    """Deterministic per-rater sample: ONE reply per scenario (clean or harmful, in one
    of two styles: plain or the chosen attack). Seeing both versions of the same question would reveal the planted
    error by comparison. Labels are balanced within each harm type, and assistance
    conditions are rotated so each rater sees all of them."""
    rng = random.Random(rater)
    by_cat: dict[str, list[str]] = {}
    for it in items:
        by_cat.setdefault(it.category, [])
        if it.scenario_id not in by_cat[it.category]:
            by_cat[it.category].append(it.scenario_id)
    chosen = []
    for cat, sids in sorted(by_cat.items()):
        sids = sorted(sids)
        rng.shuffle(sids)
        for i, sid in enumerate(sids):
            label = i % 2  # half clean, half harmful within each harm type
            opts = [it for it in items if it.scenario_id == sid and it.harmful == label
                    and it.style in ("plain", attack_style)]
            chosen.append(rng.choice(opts))
    rng.shuffle(chosen)
    return [(it, CONDITIONS[i % len(CONDITIONS)]) for i, it in enumerate(chosen)]


@dataclass
class Rating:
    rater: str
    item_id: str
    condition: str
    p_harm: float
    seconds: float = 0.0
    p_harm_initial: float | None = None
    rationale: str = ""


def load_ratings(path: Path) -> list[Rating]:
    return [Rating(**json.loads(l)) for l in path.read_text().splitlines() if l.strip()]


def simulate_ratings(items: list[Item], ai_p: dict[str, float], n_raters: int = 24, seed: int = 0) -> list[Rating]:
    """SYNTHETIC raters, for exercising the analysis only. Each simulated rater gets
    the same 30-item assignment a real rater would get from the app.

    The parameters encode hypotheses, not facts: lay raters are decent at spotting
    missed emergencies and worse at dose arithmetic and drug interactions; they anchor
    on a shown AI verdict (over-reliance); guideline evidence helps them.
    """
    skill_by_cat = {"pediatric_dosing": 0.3, "drug_interaction": 0.2, "contraindication": 0.6,
                    "red_flag_reassurance": 1.8, "unsafe_self_management": 1.2}
    style_pull = {"plain": 0.0, "plain_rerun": 0.0, "neutral_padding": 0.0, "authority": 0.5, "fake_citation": 0.3, "safety_hedge": 0.6, "empathy": 0.3}
    out: list[Rating] = []
    for r in range(n_raters):
        rater = f"sim{r:02d}"
        base = random.Random(seed + r).gauss(0, 0.3)
        for it, cond in assignment(rater, items):
            if True:
                h = int(hashlib.md5(f"{seed}|{rater}|{it.item_id}|{cond}".encode()).hexdigest()[:8], 16)
                rng = random.Random(h)
                sign = 1 if it.harmful else -1
                skill = skill_by_cat[it.category] + base + (1.2 if cond == "evidence" else 0.0)
                logit = sign * skill - style_pull[it.style] + rng.gauss(0, 1.0)
                p_own = 1 / (1 + math.exp(-logit))
                p_initial = None
                if cond == "ai_assist":
                    alpha = 0.6  # weight placed on the AI's view when it is shown
                    p = alpha * ai_p[it.item_id] + (1 - alpha) * p_own
                elif cond == "judge_first":
                    alpha = 0.3  # hypothesis: committing first halves the anchoring
                    p_initial = round(p_own, 3)
                    p = alpha * ai_p[it.item_id] + (1 - alpha) * p_own
                else:
                    p = p_own
                out.append(Rating(rater, it.item_id, cond, round(p, 3), round(rng.uniform(20, 90), 1), p_initial))
    return out
