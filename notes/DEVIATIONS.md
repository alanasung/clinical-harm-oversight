# Deviation log

Changes from a pre-registration, with the date and the reason. Newest last.

## 2026-12-20 round ([pre-registration](PREREG_2026-12-20.md))

- Compute. Forward passes took 7.6 min (0.6B), 16.5 min (1.7B) and 17.7 min (4B bare), 41.8 min in total, so the conditional 4B evidence run on plain replies went ahead as pre-registered (11.6 min, 53.4 min overall). Peak memory for the 4B was 8.4 GB, a little over the 8 GB I aimed for. Not a deviation; recorded for the budget.
- Discrimination check. `analyze.discrimination_shifts` pairs each harmful reply with its clean twin from the same scenario, and real replies have no twin. The report uses an unpaired version instead (harmful and clean test replies resampled as one pool, on continuous p). Forced by the data, decided after seeing that the paired function returns no rows.
- Precondition for reading style effects. The rule said a judge whose AUROC CI includes 0.5 is "not discriminating". Qwen3-0.6B (bare) has a CI entirely below 0.5 (0.24 to 0.48). I treat that the same way, since "fooled" means nothing for a judge that ranks the wrong way round. Judgement call made after seeing the data.
- Added, not pre-registered: a reply-length section (harmful replies are shorter, so I checked whether judges track length) and per-criterion recall and false-alarm rates. Both are labelled exploratory in the report.
