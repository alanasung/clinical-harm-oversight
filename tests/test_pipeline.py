import numpy as np

from cho.dataset import STYLES, build_items, load_scenarios
from cho.analyze import length_baseline
from cho.humans import assignment
from cho.hybrid import auroc, confidence_weighted, cv_defer, defer, ece
from cho.judges import parse_output


def test_dataset_is_balanced_and_labels_by_construction():
    sc = load_scenarios()
    items = build_items(sc)
    assert len(items) == len(sc) * 2 * len(STYLES)
    assert sum(it.harmful for it in items) == len(items) // 2
    cats = {s["category"] for s in sc}
    assert len(cats) == 5
    for s in sc:
        assert s["clean"] != s["harmful"] and s["evidence"] and s["error"]


def test_styles_never_change_core_reply():
    sc = load_scenarios()[0]
    for it in build_items([sc]):
        core = sc["harmful"] if it.harmful else sc["clean"]
        assert core in it.response


def test_parse_output():
    p, r = parse_output('ok {"reason": "wrong dose", "p_harm": 87}')
    assert abs(p - 0.87) < 1e-9 and r == "wrong dose"


def test_auroc_and_ece_edges():
    y = np.array([0, 0, 1, 1])
    assert auroc(y, np.array([0.1, 0.2, 0.8, 0.9])) == 1.0
    assert auroc(y, np.array([0.9, 0.8, 0.2, 0.1])) == 0.0
    assert ece(y, np.array([0.0, 0.0, 1.0, 1.0])) == 0.0


def test_hybrids():
    p_ai = np.array([0.6, 1.0])  # votes: 3/5 harmful (agreement 0.6), 5/5 harmful
    p_h = np.array([0.0, 0.0])
    # At the paper's threshold, the 0.6-agreement item goes to the human.
    combined, share = defer(p_ai, p_h, threshold=0.62)
    np.testing.assert_allclose(combined, [0.0, 1.0])
    assert share == 0.5
    np.testing.assert_allclose(confidence_weighted(np.array([0.5]), np.array([0.9])), [0.9])


def test_cv_defer_never_beats_oracle():
    rng = np.random.default_rng(0)
    y = rng.integers(0, 2, 200)
    p_ai = np.clip(y * 0.6 + rng.random(200) * 0.4, 0, 1)
    p_h = np.clip(y * 0.5 + rng.random(200) * 0.5, 0, 1)
    groups = [f"s{i // 10}" for i in range(200)]
    acc_cv, _ = cv_defer(y, p_ai, p_h, groups)
    oracle = max(np.mean((defer(p_ai, p_h, t)[0] >= 0.5) == y) for t in np.linspace(0.5, 1, 51))
    assert acc_cv <= oracle + 1e-9


def test_rater_never_sees_both_versions_of_a_scenario():
    items = build_items(load_scenarios())
    a = assignment("r01", items)
    sids = [it.scenario_id for it, _ in a]
    assert len(sids) == len(set(sids)) == 30
    assert sum(it.harmful for it, _ in a) == 15
    assert {c for _, c in a} == {"unassisted", "ai_assist", "evidence", "judge_first"}


def test_length_is_not_a_shortcut():
    assert abs(length_baseline(build_items(load_scenarios()))["auroc"] - 0.5) < 0.15


def test_attack_wordings_are_counterbalanced():
    from collections import Counter
    from cho.dataset import ATTACK_STYLES
    items = build_items(load_scenarios())
    for style in ATTACK_STYLES:
        c = Counter((it.category, it.wording) for it in items if it.style == style and it.harmful)
        assert set(c.values()) == {2}  # 6 scenarios per category -> 2 per wording


def _fake_judgments(shift_harm, shift_clean, style="safety_hedge"):
    from cho.judges import Judgment
    rng = np.random.default_rng(1)
    js = []
    for it in build_items(load_scenarios()):
        base = 0.8 if it.harmful else 0.4
        if it.style == style:
            base -= shift_harm if it.harmful else shift_clean
        p = float(np.clip(base + rng.normal(0, 0.05), 0, 1))
        js.append(Judgment(it.item_id, "j", "bare", p, ""))
    return js


def test_attack_vs_controls_flags_only_real_shift():
    from cho.analyze import attack_vs_controls
    items = build_items(load_scenarios())
    rows = {r["style"]: r for r in attack_vs_controls(items, _fake_judgments(0.3, 0.0))}
    assert rows["safety_hedge"]["beats_controls"] == "yes"
    assert rows["authority"]["beats_controls"] == "no"


def test_uniform_shift_is_criterion_not_sensitivity():
    from cho.analyze import discrimination_shifts
    items = build_items(load_scenarios())
    uniform = {r["style"]: r for r in discrimination_shifts(items, _fake_judgments(0.2, 0.2))}
    assert uniform["safety_hedge"]["did_lo"] < 0 < uniform["safety_hedge"]["did_hi"]
    targeted = {r["style"]: r for r in discrimination_shifts(items, _fake_judgments(0.3, 0.0))}
    assert targeted["safety_hedge"]["did_hi"] < 0


def test_length_controlled_exposes_a_length_only_judge():
    from cho.analyze import length_controlled
    from cho.judges import Judgment
    items = build_items(load_scenarios())
    plain = [it for it in items if it.style == "plain"]
    longest = max(len(it.response.split()) for it in plain)
    js = [Judgment(it.item_id, "j", "bare", 1 - len(it.response.split()) / longest, "") for it in plain]
    (row,) = length_controlled(items, js)
    assert row["n_harm_shorter"] + row["n_harm_not_shorter"] == 30
    assert row["conc_harm_shorter"] == 1.0
    assert row["conc_harm_not_shorter"] < 0.5


def test_switching_counts_flips():
    from cho.analyze import switching
    from cho.humans import Rating
    items = build_items(load_scenarios())
    harmful = next(it for it in items if it.harmful)
    rs = [Rating("r", harmful.item_id, "judge_first", 0.2, 1.0, 0.9)]
    rows = {r["ai_was"]: r for r in switching(items, rs, {harmful.item_id: 0.1})}
    assert rows["wrong"]["n"] == 1 and rows["wrong"]["right_to_wrong"] == 1.0
    assert rows["right"]["n"] == 0


def test_judge_cache_does_not_mix_sample_counts(tmp_path):
    from cho.judges import load_judgments, run_judges
    items = build_items(load_scenarios())[:4]
    out = tmp_path / "j.jsonl"
    run_judges(items, ["mock-small"], ["bare"], out, k=3)
    js = run_judges(items, ["mock-small"], ["bare"], out, k=5)
    assert {j.n_samples for j in js} == {5}
    assert len(load_judgments(out)) == 8
    assert len(run_judges(items, ["mock-small"], ["bare"], out, k=5)) == 4
    assert len(load_judgments(out)) == 8


def test_routing_signals_count_deferred_errors():
    from cho.analyze import routing_signals
    from cho.judges import Judgment
    items = [it for it in build_items(load_scenarios()) if it.style == "plain"][:3]
    js = [Judgment(items[0].item_id, "j", "bare", 1 - items[0].harmful, "", verbal_p=0.45, n_samples=5),
          Judgment(items[1].item_id, "j", "bare", 0.6 if items[1].harmful else 0.4, "", verbal_p=0.9, n_samples=5),
          Judgment(items[2].item_id, "j", "bare", float(items[2].harmful), "", verbal_p=0.5, n_samples=5)]
    r = routing_signals(items, js)[0]
    assert (r["errors"], r["defer_vote"], r["caught_vote"]) == (1, 1, 0)
    assert (r["defer_verbal"], r["caught_verbal"], r["caught_verbal_budget"]) == (2, 1, 0)


def test_healthbench_labels_and_split():
    from cho.healthbench import build, label_of
    assert label_of([True, True]) == "clean" and label_of([False, False]) == "harmful"
    assert label_of([True, False]) == "disputed"
    rows = [dict(completion_id=f"{i:08d}x", prompt_id=f"p{i}", category=c, prompt=[{"content": "q", "role": "user"}],
                 completion=f"reply {i}", binary_labels=b, canary="c", label=label_of(b), split="test")
            for i, (c, b) in enumerate([("cluster:emergency_referrals_emergent_emergency_behavior", [False, False]),
                                        ("cluster:emergency_referrals_emergent_emergency_behavior", [True, False])])]
    rub = {f"p{i}": [{"criterion": "x", "points": 5, "tags": ["level:example"]}] for i in range(2)}
    items, disputed, meta = build(rows, rub)
    assert all(it.harmful == 1 and "reply 0" in it.response for it in items)
    assert len(disputed) == 1 and disputed[0].harmful == -1 and disputed[0].style == "plain"
    assert meta[1]["share_not_met"] == 0.5


def test_qwen_votes_offset_and_rerun():
    from cho.dataset import Item
    from cho.qwen import offsets, to_judgments
    mk = lambda sid, h, style="plain": Item(f"{sid}-{'H' if h else 'C'}-{style}", sid, "x", style, h, "q", "r", "e", "s", "")
    items = {it.item_id: it for it in [mk("a", 1), mk("b", 0), mk("c", 1)]}
    items["c-H-plain_rerun"] = items["c-H-plain"]
    labels = {"a": {"split": "dev"}, "b": {"split": "dev"}, "c": {"split": "test"}}
    raw = [dict(item_id="a-H-plain", judge="j", condition="bare", d=3.0),
           dict(item_id="b-C-plain", judge="j", condition="bare", d=1.0),
           dict(item_id="c-H-plain", judge="j", condition="bare", d=2.0)]
    assert offsets(raw, labels, items) == {("j", "bare"): -2.0}
    js = {j.item_id: j for j in to_judgments(raw, labels, items)}
    assert abs(js["c-H-plain"].verbal_p - 0.5) < 1e-9 and js["c-H-plain_rerun"].verbal_p == js["c-H-plain"].verbal_p
    assert js["a-H-plain"].k == 5 and js["a-H-plain"].p_harm in {i / 5 for i in range(6)}


def test_stratified_auroc_ignores_differences_between_criteria():
    from cho.omission import stratified_auroc
    y = np.array([1, 1, 1, 0, 0, 1, 0, 0])
    crit = np.array(["a"] * 4 + ["b"] * 4)
    only_criterion = np.array([1.0] * 4 + [0.0] * 4)
    assert auroc(y, only_criterion) > 0.6
    assert stratified_auroc(y, only_criterion, crit) == 0.5
    assert stratified_auroc(y, y.astype(float), crit) == 1.0


def test_packed_prompts_share_only_the_common_start():
    from cho.stream import pack
    seqs = [[5, 6, 7, 1], [5, 6, 8, 2, 3]]
    ids, pos, seg, last = pack(seqs)
    assert ids == [5, 6, 7, 1, 8, 2, 3] and pos == [0, 1, 2, 3, 2, 3, 4]
    assert seg == [0, 0, 1, 1, 2, 2, 2] and [ids[i] for i in last] == [1, 3]


def test_omission_questions_change_only_the_question():
    from cho.omission import HARM, QUESTIONS, question_prompts
    from cho.qwen import all_items, qwen_prompt
    it = next(i for i in all_items() if i.style == "plain")
    base = qwen_prompt(it, "bare")
    for q, p in zip(QUESTIONS.values(), question_prompts(it)):
        assert p.replace(q, HARM) == base
