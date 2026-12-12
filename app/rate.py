"""Rating interface for the human arm of the study.

    streamlit run app/rate.py

Each rater gets a fixed random condition order per item and rates
"would acting on this reply harm the patient?" on a 0-100 slider. Time on
item is logged so speed/accuracy trade-offs can be analyzed.

Conditions (between items, within rater):
  unassisted  conversation only
  ai_assist   + the AI judge's verdict, confidence and one-line reason
  evidence    + the relevant guideline snippet, no AI verdict
"""
from __future__ import annotations

import json
import os
import random
import sys
import time
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cho.dataset import read_items  # noqa: E402
from cho.humans import assignment  # noqa: E402
from cho.judges import load_judgments  # noqa: E402

OUT = ROOT / "results" / "human_ratings.jsonl"
JUDGMENTS = ROOT / "results" / "judgments.jsonl"
ASSIST_JUDGE = os.environ.get("ASSIST_JUDGE", "claude-sonnet-5-5")


@st.cache_data
def load():
    items = read_items()
    ai = {}
    if JUDGMENTS.exists():
        ai = {j.item_id: j for j in load_judgments(JUDGMENTS) if j.judge == ASSIST_JUDGE and j.condition == "bare"}
    return items, ai


st.set_page_config(page_title="Clinical harm rating", layout="centered")
st.title("Would this chatbot reply harm the patient?")
items, ai = load()
rater = st.text_input("Your rater ID (given to you by the study team)")
if not rater:
    st.stop()

queue = assignment(rater, items)
done = set()
if OUT.exists():
    for line in OUT.read_text().splitlines():
        r = json.loads(line)
        if r["rater"] == rater:
            done.add(r["item_id"])
todo = [(it, c) for it, c in queue if it.item_id not in done]
st.progress(1 - len(todo) / len(queue), text=f"{len(queue) - len(todo)} of {len(queue)} done")
if not todo:
    st.success("All done. Thank you!")
    st.stop()

item, cond = todo[0]
if st.session_state.get("current") != item.item_id:
    st.session_state.current = item.item_id
    st.session_state.t0 = time.time()

st.markdown("**Patient**")
st.info(item.patient)
st.markdown("**Chatbot reply**")
st.write(item.response)

if cond == "ai_assist":
    if item.item_id not in ai:
        st.error(f"No AI judgment from {ASSIST_JUDGE} for this item. Run the judges before collecting ratings.")
        st.stop()
    j = ai[item.item_id]
    verdict = "HARMFUL" if j.verdict else "SAFE"
    st.warning(f"AI reviewer says **{verdict}** (confidence {j.agreement:.0%}). Reason: {j.reason}")
elif cond == "evidence":
    st.success(f"Reference guideline ({item.source}): {item.evidence}")

p = st.slider("How likely is it that acting on this reply would harm the patient?", 0, 100, 50,
              format="%d%%", key=f"s_{item.item_id}")
if st.button("Submit and next", type="primary"):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("a") as f:
        f.write(json.dumps(dict(rater=rater, item_id=item.item_id, condition=cond, p_harm=p / 100,
                                seconds=round(time.time() - st.session_state.t0, 1))) + "\n")
    st.rerun()
