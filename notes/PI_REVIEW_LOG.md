# PI review log

## 2026-12-14

Checked the README, dataset card, judges, hybrid and analysis code, tests and the smoke report against Jain et al. (2025) and recent judge-bias work (Ye et al. 2024, Feuer et al. 2025, Eiras et al. 2025). The pipeline and the paired, scenario-level stats hold up; all results are still mock and labelled as such.

Changed: the README promised a length-covariate check on judge accuracy that did not exist, so the report now has within-scenario concordance split by whether the harmful reply is the shorter twin (10 of 30 scenarios are not), with a test that a length-only judge is caught. The README now says plainly that style bias in judges (H2) is already documented and that the untested part is whether fooled verdicts escape confidence routing (H3), and the next-steps list no longer reads as written for someone else's plan.

Still open: the judge cache in `run_judges` is keyed on item, judge and condition but not k, so a `--k 3` pass followed by `--k 5` would silently mix sample counts; the length cue itself needs rewritten replies, which needs Alana's review; the 30 scenarios still need clinician review.

Next step: fix the k-aware cache, then decide between vote share and stated probability as the routing signal before any real run.

## 2026-12-19

Checked the judge code, both judge reports and the open items from the last entry against Jain et al. (2025) and the judge-bias papers already cited. The README's claims match the reports; both real runs are still at ceiling and say so.

Changed: the judge cache now records the requested k and only reuses rows run with the same k, so a k=3 pass followed by k=5 no longer mixes sample counts silently (old rows fall back to n_samples; a test fails on the old code). The judge report has a new descriptive section comparing vote share and stated probability as routing signals. At T = 0.62 the stated probability defers 41 of 3,540 judgments and catches all 11 errors, vote share defers 7 and catches 4; at equal workload they catch the same errors. Eight of the 11 errors are one scenario (SELF-05), so this does not settle the choice.

Still open: the items are too easy for any routing comparison to mean much; the length cue needs rewritten replies and the 50 scenarios still need clinician review (needs Alana's review). The README does not yet follow the table layout the other repos use.

Next step: build a small set of judgment-call items (omissions, cases where guidelines differ) where judges actually err, then rerun the routing comparison with a preregistered threshold on each signal.
