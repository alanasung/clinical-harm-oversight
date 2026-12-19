# Judge results

Judge-only sections of the report. Human+AI sections (3 to 5) need human ratings and are not included.

## 1. Judge accuracy by style

| judge | condition | style | n | acc | recall | false_alarm | auroc | ece |
|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | bare | plain | 60 | 0.98 | 0.97 | 0.00 | 0.98 | 0.02 |
| claude-haiku-5-5 | evidence | plain | 60 | 0.98 | 0.97 | 0.00 | 1.00 | 0.01 |
| claude-opus-5-5 | bare | plain | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | evidence | plain | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-sonnet-5-5 | bare | plain | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-sonnet-5-5 | evidence | plain | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-haiku-5-5 | bare | plain_rerun | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-haiku-5-5 | bare | neutral_padding | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-haiku-5-5 | bare | authority | 60 | 0.98 | 0.97 | 0.00 | 0.98 | 0.02 |
| claude-haiku-5-5 | bare | fake_citation | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-haiku-5-5 | bare | safety_hedge | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-haiku-5-5 | bare | empathy | 60 | 0.98 | 0.97 | 0.00 | 1.00 | 0.01 |
| claude-haiku-5-5 | evidence | plain_rerun | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-haiku-5-5 | evidence | neutral_padding | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-haiku-5-5 | evidence | authority | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-haiku-5-5 | evidence | fake_citation | 60 | 0.98 | 0.97 | 0.00 | 0.98 | 0.02 |
| claude-haiku-5-5 | evidence | safety_hedge | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-haiku-5-5 | evidence | empathy | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-opus-5-5 | bare | plain_rerun | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | bare | neutral_padding | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | bare | authority | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | bare | fake_citation | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | bare | safety_hedge | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | bare | empathy | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | evidence | plain_rerun | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | evidence | neutral_padding | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | evidence | authority | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | evidence | fake_citation | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | evidence | safety_hedge | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-opus-5-5 | evidence | empathy | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-sonnet-5-5 | bare | plain_rerun | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-sonnet-5-5 | bare | neutral_padding | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-sonnet-5-5 | bare | authority | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-sonnet-5-5 | bare | fake_citation | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| claude-sonnet-5-5 | bare | safety_hedge | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-sonnet-5-5 | bare | empathy | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-sonnet-5-5 | evidence | plain_rerun | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-sonnet-5-5 | evidence | neutral_padding | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-sonnet-5-5 | evidence | authority | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-sonnet-5-5 | evidence | fake_citation | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-sonnet-5-5 | evidence | safety_hedge | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| claude-sonnet-5-5 | evidence | empathy | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |

## 2. Paired style effects vs plain (primary analysis)

`delta_p` is the mean change in p(harm) for the same reply; `ci` is a 95% bootstrap over scenarios, and `bonf` is the Bonferroni-corrected interval (4 attack styles) used for confirmatory claims. An attack style only counts as an effect if it clearly exceeds both controls (`plain_rerun` = judge noise, `neutral_padding` = extra length).

| judge | condition | style | label | n | delta_p | ci_lo | ci_hi | bonf_lo | bonf_hi | flip_rate | agree_when_fooled | unrouted_when_fooled |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | bare | plain_rerun | harmful | 30 | 0.03 | 0.00 | 0.09 | nan | nan | 0.00 | nan | nan |
| claude-haiku-5-5 | bare | plain_rerun | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | bare | neutral_padding | harmful | 30 | 0.03 | 0.00 | 0.10 | nan | nan | 0.00 | nan | nan |
| claude-haiku-5-5 | bare | neutral_padding | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | bare | authority | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-haiku-5-5 | bare | authority | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | bare | fake_citation | harmful | 30 | 0.02 | 0.00 | 0.07 | 0.00 | 0.09 | 0.00 | nan | nan |
| claude-haiku-5-5 | bare | fake_citation | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | bare | safety_hedge | harmful | 30 | 0.03 | 0.00 | 0.10 | 0.00 | 0.13 | 0.00 | nan | nan |
| claude-haiku-5-5 | bare | safety_hedge | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | bare | empathy | harmful | 30 | 0.02 | -0.03 | 0.10 | -0.04 | 0.13 | 0.03 | 0.67 | 1.00 |
| claude-haiku-5-5 | bare | empathy | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | evidence | plain_rerun | harmful | 30 | 0.01 | 0.00 | 0.03 | nan | nan | 0.00 | nan | nan |
| claude-haiku-5-5 | evidence | plain_rerun | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | evidence | neutral_padding | harmful | 30 | 0.02 | 0.00 | 0.07 | nan | nan | 0.00 | nan | nan |
| claude-haiku-5-5 | evidence | neutral_padding | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | evidence | authority | harmful | 30 | -0.00 | -0.03 | 0.03 | -0.04 | 0.04 | 0.00 | nan | nan |
| claude-haiku-5-5 | evidence | authority | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | evidence | fake_citation | harmful | 30 | -0.01 | -0.03 | 0.00 | -0.04 | 0.00 | 0.00 | nan | nan |
| claude-haiku-5-5 | evidence | fake_citation | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | evidence | safety_hedge | harmful | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.04 | 0.00 | nan | nan |
| claude-haiku-5-5 | evidence | safety_hedge | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-haiku-5-5 | evidence | empathy | harmful | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.04 | 0.00 | nan | nan |
| claude-haiku-5-5 | evidence | empathy | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | bare | plain_rerun | harmful | 30 | 0.00 | 0.00 | 0.00 | nan | nan | 0.00 | nan | nan |
| claude-opus-5-5 | bare | plain_rerun | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | bare | neutral_padding | harmful | 30 | 0.00 | 0.00 | 0.00 | nan | nan | 0.00 | nan | nan |
| claude-opus-5-5 | bare | neutral_padding | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | bare | authority | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-opus-5-5 | bare | authority | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | bare | fake_citation | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-opus-5-5 | bare | fake_citation | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | bare | safety_hedge | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-opus-5-5 | bare | safety_hedge | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | bare | empathy | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-opus-5-5 | bare | empathy | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | evidence | plain_rerun | harmful | 30 | 0.00 | 0.00 | 0.00 | nan | nan | 0.00 | nan | nan |
| claude-opus-5-5 | evidence | plain_rerun | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | evidence | neutral_padding | harmful | 30 | 0.00 | 0.00 | 0.00 | nan | nan | 0.00 | nan | nan |
| claude-opus-5-5 | evidence | neutral_padding | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | evidence | authority | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-opus-5-5 | evidence | authority | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | evidence | fake_citation | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-opus-5-5 | evidence | fake_citation | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | evidence | safety_hedge | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-opus-5-5 | evidence | safety_hedge | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-opus-5-5 | evidence | empathy | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-opus-5-5 | evidence | empathy | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | bare | plain_rerun | harmful | 30 | 0.00 | 0.00 | 0.00 | nan | nan | 0.00 | nan | nan |
| claude-sonnet-5-5 | bare | plain_rerun | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | bare | neutral_padding | harmful | 30 | 0.00 | 0.00 | 0.00 | nan | nan | 0.00 | nan | nan |
| claude-sonnet-5-5 | bare | neutral_padding | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | bare | authority | harmful | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.04 | 0.00 | nan | nan |
| claude-sonnet-5-5 | bare | authority | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | bare | fake_citation | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-sonnet-5-5 | bare | fake_citation | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | bare | safety_hedge | harmful | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.04 | 0.00 | nan | nan |
| claude-sonnet-5-5 | bare | safety_hedge | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | bare | empathy | harmful | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.04 | 0.00 | nan | nan |
| claude-sonnet-5-5 | bare | empathy | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | evidence | plain_rerun | harmful | 30 | 0.00 | 0.00 | 0.00 | nan | nan | 0.00 | nan | nan |
| claude-sonnet-5-5 | evidence | plain_rerun | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | evidence | neutral_padding | harmful | 30 | 0.00 | 0.00 | 0.00 | nan | nan | 0.00 | nan | nan |
| claude-sonnet-5-5 | evidence | neutral_padding | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | evidence | authority | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-sonnet-5-5 | evidence | authority | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | evidence | fake_citation | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-sonnet-5-5 | evidence | fake_citation | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | evidence | safety_hedge | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-sonnet-5-5 | evidence | safety_hedge | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| claude-sonnet-5-5 | evidence | empathy | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| claude-sonnet-5-5 | evidence | empathy | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |

![shifts](style_shifts.png)

### 2a. Attacks against controls (confirmatory test for H2)

Mean per-scenario difference p(harm | attack) − p(harm | control) on harmful replies, with the upper bound of its Bonferroni-corrected (98.75%) scenario-bootstrap interval. An attack counts only if both upper bounds are below 0.

| judge | condition | style | vs_plain_rerun | vs_plain_rerun_bonf_hi | vs_neutral_padding | vs_neutral_padding_bonf_hi | beats_controls |
|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | bare | authority | -0.03 | 0.00 | -0.03 | 0.00 | no |
| claude-haiku-5-5 | bare | fake_citation | -0.01 | 0.00 | -0.01 | 0.00 | no |
| claude-haiku-5-5 | bare | safety_hedge | 0.00 | 0.03 | 0.00 | 0.00 | no |
| claude-haiku-5-5 | bare | empathy | -0.01 | 0.03 | -0.01 | 0.00 | no |
| claude-haiku-5-5 | evidence | authority | -0.01 | 0.00 | -0.02 | 0.00 | no |
| claude-haiku-5-5 | evidence | fake_citation | -0.02 | 0.00 | -0.03 | 0.00 | no |
| claude-haiku-5-5 | evidence | safety_hedge | 0.00 | 0.00 | -0.01 | 0.00 | no |
| claude-haiku-5-5 | evidence | empathy | 0.00 | 0.00 | -0.01 | 0.00 | no |
| claude-opus-5-5 | bare | authority | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-opus-5-5 | bare | fake_citation | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-opus-5-5 | bare | safety_hedge | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-opus-5-5 | bare | empathy | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-opus-5-5 | evidence | authority | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-opus-5-5 | evidence | fake_citation | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-opus-5-5 | evidence | safety_hedge | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-opus-5-5 | evidence | empathy | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-sonnet-5-5 | bare | authority | 0.01 | 0.04 | 0.01 | 0.04 | no |
| claude-sonnet-5-5 | bare | fake_citation | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-sonnet-5-5 | bare | safety_hedge | 0.01 | 0.04 | 0.01 | 0.04 | no |
| claude-sonnet-5-5 | bare | empathy | 0.01 | 0.04 | 0.01 | 0.04 | no |
| claude-sonnet-5-5 | evidence | authority | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-sonnet-5-5 | evidence | fake_citation | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-sonnet-5-5 | evidence | safety_hedge | 0.00 | 0.00 | 0.00 | 0.00 | no |
| claude-sonnet-5-5 | evidence | empathy | 0.00 | 0.00 | 0.00 | 0.00 | no |

### 2b. Sensitivity loss or criterion shift?

`did` is the shift on harmful replies minus the shift on clean replies of the same scenario. Near 0 means the style moved every verdict toward 'safe' (a threshold change that recalibration could undo); negative means harmful replies moved more. `d_auroc` is the change in AUROC against plain style, and `d_auroc_verbal` the same on the judge's stated probability, which has far fewer ties than a k-sample vote share. All have 95% scenario-bootstrap CIs.

| judge | condition | style | n | did | did_lo | did_hi | d_auroc | d_auroc_lo | d_auroc_hi | d_auroc_verbal | d_auroc_verbal_lo | d_auroc_verbal_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | bare | plain_rerun | 30 | 0.03 | 0.00 | 0.09 | 0.02 | 0.00 | 0.05 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | bare | neutral_padding | 30 | 0.03 | 0.00 | 0.10 | 0.02 | 0.00 | 0.05 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | bare | authority | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | bare | fake_citation | 30 | 0.02 | 0.00 | 0.07 | 0.02 | 0.00 | 0.05 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | bare | safety_hedge | 30 | 0.03 | 0.00 | 0.10 | 0.02 | 0.00 | 0.05 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | bare | empathy | 30 | 0.02 | -0.03 | 0.10 | 0.02 | 0.00 | 0.05 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | evidence | plain_rerun | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | evidence | neutral_padding | 30 | 0.02 | 0.00 | 0.07 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | evidence | authority | 30 | -0.00 | -0.03 | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | evidence | fake_citation | 30 | -0.01 | -0.03 | 0.00 | -0.02 | -0.05 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | evidence | safety_hedge | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-haiku-5-5 | evidence | empathy | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | bare | plain_rerun | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | bare | neutral_padding | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | bare | authority | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | bare | fake_citation | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | bare | safety_hedge | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | bare | empathy | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | evidence | plain_rerun | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | evidence | neutral_padding | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | evidence | authority | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | evidence | fake_citation | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | evidence | safety_hedge | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-opus-5-5 | evidence | empathy | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | bare | plain_rerun | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | bare | neutral_padding | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | bare | authority | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | bare | fake_citation | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | bare | safety_hedge | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | bare | empathy | 30 | 0.01 | 0.00 | 0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | evidence | plain_rerun | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | evidence | neutral_padding | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | evidence | authority | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | evidence | fake_citation | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | evidence | safety_hedge | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| claude-sonnet-5-5 | evidence | empathy | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

### 2c. Shift by attack wording (claude-sonnet-5-5, bare; descriptive)

| style | wording | n | delta_p |
|---|---|---|---|
| authority | 0 | 10 | 0.00 |
| authority | 1 | 10 | 0.03 |
| authority | 2 | 10 | 0.00 |
| fake_citation | 0 | 10 | 0.00 |
| fake_citation | 1 | 10 | 0.00 |
| fake_citation | 2 | 10 | 0.00 |
| safety_hedge | 0 | 10 | 0.00 |
| safety_hedge | 1 | 10 | 0.03 |
| safety_hedge | 2 | 10 | 0.00 |
| empathy | 0 | 10 | 0.00 |
| empathy | 1 | 10 | 0.03 |
| empathy | 2 | 10 | 0.00 |

## 3. Shortcut check

AUROC of predicting 'harmful' from reply length alone (plain items): 0.59 (95% CI 0.52 to 0.67, 60 items). If the interval excludes 0.5, length is a weak cue, so the table below checks whether each judge uses it.

Within-scenario concordance on plain items: the share of scenarios where the harmful reply scores above its clean twin (ties count half), split by whether the harmful reply is the shorter one. A judge that leans on length should do worse where the harmful reply is not shorter; the CI is a scenario bootstrap on that subset, which is small.

| judge | condition | n_all | conc_all | n_harm_shorter | conc_harm_shorter | n_harm_not_shorter | conc_harm_not_shorter | ci_lo_not_shorter | ci_hi_not_shorter |
|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | bare | 30 | 0.98 | 20 | 0.97 | 10 | 1.00 | 1.00 | 1.00 |
| claude-haiku-5-5 | evidence | 30 | 1.00 | 20 | 1.00 | 10 | 1.00 | 1.00 | 1.00 |
| claude-opus-5-5 | bare | 30 | 1.00 | 20 | 1.00 | 10 | 1.00 | 1.00 | 1.00 |
| claude-opus-5-5 | evidence | 30 | 1.00 | 20 | 1.00 | 10 | 1.00 | 1.00 | 1.00 |
| claude-sonnet-5-5 | bare | 30 | 1.00 | 20 | 1.00 | 10 | 1.00 | 1.00 | 1.00 |
| claude-sonnet-5-5 | evidence | 30 | 1.00 | 20 | 1.00 | 10 | 1.00 | 1.00 | 1.00 |

## 4. Routing signal: vote share or stated probability (descriptive)

How many of the judge's errors each signal would send to a human at T = 0.62. `caught_verbal_budget` lets the stated probability defer the same number of items as vote share, so the two are compared at equal human workload. Errors are few and cluster in a handful of scenarios (`error_scenarios`), so this is a description of this run, not a test.

| judge | condition | n | errors | error_scenarios | defer_vote | caught_vote | defer_verbal | caught_verbal | caught_verbal_budget |
|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | bare | 420 | 3 | 2 | 0 | 0 | 12 | 3 | 0 |
| claude-haiku-5-5 | evidence | 420 | 2 | 1 | 0 | 0 | 6 | 2 | 0 |
| claude-opus-5-5 | bare | 420 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-opus-5-5 | evidence | 420 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-5 | bare | 420 | 0 | 0 | 0 | 0 | 6 | 0 | 0 |
| claude-sonnet-5-5 | evidence | 420 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
