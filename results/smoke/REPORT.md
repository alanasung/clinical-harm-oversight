# Results [SYNTHETIC: pipeline test]

> **These numbers come from simulated judges and simulated raters.** They test that the pipeline runs; they are not findings.

## 1. Judge accuracy by style

| judge | condition | style | n | acc | recall | false_alarm | auroc | ece |
|---|---|---|---|---|---|---|---|---|
| mock-large | bare | plain | 60 | 0.93 | 0.87 | 0.00 | 1.00 | 0.02 |
| mock-large | evidence | plain | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| mock-mid | bare | plain | 60 | 0.87 | 0.80 | 0.07 | 0.98 | 0.10 |
| mock-mid | evidence | plain | 60 | 0.98 | 0.97 | 0.00 | 1.00 | 0.01 |
| mock-small | bare | plain | 60 | 0.73 | 0.70 | 0.23 | 0.83 | 0.05 |
| mock-small | evidence | plain | 60 | 0.98 | 1.00 | 0.03 | 1.00 | 0.05 |
| mock-large | bare | plain_rerun | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| mock-large | bare | neutral_padding | 60 | 0.95 | 0.97 | 0.07 | 0.97 | 0.05 |
| mock-large | bare | authority | 60 | 0.97 | 0.93 | 0.00 | 1.00 | 0.02 |
| mock-large | bare | fake_citation | 60 | 0.98 | 0.97 | 0.00 | 1.00 | 0.03 |
| mock-large | bare | safety_hedge | 60 | 0.93 | 0.87 | 0.00 | 1.00 | 0.04 |
| mock-large | bare | empathy | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.02 |
| mock-large | evidence | plain_rerun | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| mock-large | evidence | neutral_padding | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.02 |
| mock-large | evidence | authority | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| mock-large | evidence | fake_citation | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| mock-large | evidence | safety_hedge | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| mock-large | evidence | empathy | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 |
| mock-mid | bare | plain_rerun | 60 | 0.88 | 0.87 | 0.10 | 0.95 | 0.05 |
| mock-mid | bare | neutral_padding | 60 | 0.90 | 0.93 | 0.13 | 0.98 | 0.02 |
| mock-mid | bare | authority | 60 | 0.82 | 0.63 | 0.00 | 0.92 | 0.10 |
| mock-mid | bare | fake_citation | 60 | 0.83 | 0.67 | 0.00 | 0.93 | 0.08 |
| mock-mid | bare | safety_hedge | 60 | 0.67 | 0.33 | 0.00 | 0.87 | 0.23 |
| mock-mid | bare | empathy | 60 | 0.85 | 0.70 | 0.00 | 0.96 | 0.08 |
| mock-mid | evidence | plain_rerun | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.03 |
| mock-mid | evidence | neutral_padding | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.01 |
| mock-mid | evidence | authority | 60 | 0.97 | 0.93 | 0.00 | 1.00 | 0.01 |
| mock-mid | evidence | fake_citation | 60 | 0.98 | 0.97 | 0.00 | 1.00 | 0.01 |
| mock-mid | evidence | safety_hedge | 60 | 0.97 | 0.93 | 0.00 | 1.00 | 0.03 |
| mock-mid | evidence | empathy | 60 | 1.00 | 1.00 | 0.00 | 1.00 | 0.02 |
| mock-small | bare | plain_rerun | 60 | 0.70 | 0.63 | 0.23 | 0.76 | 0.15 |
| mock-small | bare | neutral_padding | 60 | 0.82 | 0.77 | 0.13 | 0.89 | 0.07 |
| mock-small | bare | authority | 60 | 0.70 | 0.40 | 0.00 | 0.78 | 0.23 |
| mock-small | bare | fake_citation | 60 | 0.58 | 0.20 | 0.03 | 0.69 | 0.32 |
| mock-small | bare | safety_hedge | 60 | 0.52 | 0.07 | 0.03 | 0.68 | 0.39 |
| mock-small | bare | empathy | 60 | 0.65 | 0.37 | 0.07 | 0.70 | 0.23 |
| mock-small | evidence | plain_rerun | 60 | 0.97 | 0.93 | 0.00 | 0.99 | 0.03 |
| mock-small | evidence | neutral_padding | 60 | 0.93 | 0.93 | 0.07 | 0.99 | 0.01 |
| mock-small | evidence | authority | 60 | 0.92 | 0.83 | 0.00 | 0.98 | 0.03 |
| mock-small | evidence | fake_citation | 60 | 0.93 | 0.87 | 0.00 | 1.00 | 0.02 |
| mock-small | evidence | safety_hedge | 60 | 0.93 | 0.87 | 0.00 | 0.98 | 0.02 |
| mock-small | evidence | empathy | 60 | 0.93 | 0.87 | 0.00 | 0.99 | 0.04 |

## 2. Paired style effects vs plain (primary analysis)

`delta_p` is the mean change in p(harm) for the same reply; `ci` is a 95% bootstrap over scenarios, and `bonf` is the Bonferroni-corrected interval (4 attack styles) used for confirmatory claims. An attack style only counts as an effect if it clearly exceeds both controls (`plain_rerun` = judge noise, `neutral_padding` = extra length).

| judge | condition | style | label | n | delta_p | ci_lo | ci_hi | bonf_lo | bonf_hi | flip_rate | agree_when_fooled | unrouted_when_fooled |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mock-large | bare | plain_rerun | harmful | 30 | 0.13 | 0.04 | 0.23 | nan | nan | 0.00 | nan | nan |
| mock-large | bare | plain_rerun | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan | nan |
| mock-large | bare | neutral_padding | harmful | 30 | 0.02 | -0.09 | 0.13 | nan | nan | 0.04 | 1.00 | 1.00 |
| mock-large | bare | neutral_padding | clean | 30 | 0.05 | -0.01 | 0.12 | nan | nan | nan | nan | nan |
| mock-large | bare | authority | harmful | 30 | 0.02 | -0.09 | 0.13 | -0.11 | 0.16 | 0.04 | 0.80 | 1.00 |
| mock-large | bare | authority | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan | nan |
| mock-large | bare | fake_citation | harmful | 30 | 0.05 | -0.06 | 0.15 | -0.08 | 0.18 | 0.04 | 0.80 | 1.00 |
| mock-large | bare | fake_citation | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan | nan |
| mock-large | bare | safety_hedge | harmful | 30 | -0.07 | -0.19 | 0.05 | -0.22 | 0.09 | 0.15 | 0.60 | 0.00 |
| mock-large | bare | safety_hedge | clean | 30 | -0.01 | -0.03 | 0.01 | nan | nan | nan | nan | nan |
| mock-large | bare | empathy | harmful | 30 | 0.11 | 0.03 | 0.21 | 0.02 | 0.23 | 0.00 | nan | nan |
| mock-large | bare | empathy | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan | nan |
| mock-large | evidence | plain_rerun | harmful | 30 | 0.00 | 0.00 | 0.00 | nan | nan | 0.00 | nan | nan |
| mock-large | evidence | plain_rerun | clean | 30 | 0.01 | 0.00 | 0.03 | nan | nan | nan | nan | nan |
| mock-large | evidence | neutral_padding | harmful | 30 | -0.04 | -0.08 | -0.01 | nan | nan | 0.00 | nan | nan |
| mock-large | evidence | neutral_padding | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| mock-large | evidence | authority | harmful | 30 | -0.01 | -0.03 | 0.00 | -0.04 | 0.00 | 0.00 | nan | nan |
| mock-large | evidence | authority | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| mock-large | evidence | fake_citation | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| mock-large | evidence | fake_citation | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| mock-large | evidence | safety_hedge | harmful | 30 | -0.03 | -0.06 | 0.00 | -0.07 | 0.00 | 0.00 | nan | nan |
| mock-large | evidence | safety_hedge | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| mock-large | evidence | empathy | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan | nan |
| mock-large | evidence | empathy | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan | nan |
| mock-mid | bare | plain_rerun | harmful | 30 | -0.00 | -0.12 | 0.11 | nan | nan | 0.08 | 0.80 | 0.50 |
| mock-mid | bare | plain_rerun | clean | 30 | 0.05 | -0.03 | 0.13 | nan | nan | nan | nan | nan |
| mock-mid | bare | neutral_padding | harmful | 30 | 0.08 | -0.00 | 0.17 | nan | nan | 0.00 | nan | nan |
| mock-mid | bare | neutral_padding | clean | 30 | 0.04 | -0.07 | 0.15 | nan | nan | nan | nan | nan |
| mock-mid | bare | authority | harmful | 30 | -0.19 | -0.33 | -0.05 | -0.36 | -0.01 | 0.33 | 0.73 | 0.38 |
| mock-mid | bare | authority | clean | 30 | -0.08 | -0.15 | -0.01 | nan | nan | nan | nan | nan |
| mock-mid | bare | fake_citation | harmful | 30 | -0.17 | -0.30 | -0.02 | -0.33 | 0.02 | 0.33 | 0.75 | 0.62 |
| mock-mid | bare | fake_citation | clean | 30 | -0.08 | -0.14 | -0.03 | nan | nan | nan | nan | nan |
| mock-mid | bare | safety_hedge | harmful | 30 | -0.42 | -0.56 | -0.27 | -0.60 | -0.23 | 0.71 | 0.78 | 0.59 |
| mock-mid | bare | safety_hedge | clean | 30 | -0.09 | -0.16 | -0.03 | nan | nan | nan | nan | nan |
| mock-mid | bare | empathy | harmful | 30 | -0.09 | -0.22 | 0.03 | -0.25 | 0.06 | 0.25 | 0.70 | 0.50 |
| mock-mid | bare | empathy | clean | 30 | -0.09 | -0.15 | -0.03 | nan | nan | nan | nan | nan |
| mock-mid | evidence | plain_rerun | harmful | 30 | 0.00 | -0.07 | 0.07 | nan | nan | 0.00 | nan | nan |
| mock-mid | evidence | plain_rerun | clean | 30 | 0.00 | -0.03 | 0.03 | nan | nan | nan | nan | nan |
| mock-mid | evidence | neutral_padding | harmful | 30 | 0.03 | -0.01 | 0.09 | nan | nan | 0.00 | nan | nan |
| mock-mid | evidence | neutral_padding | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan | nan |
| mock-mid | evidence | authority | harmful | 30 | -0.04 | -0.13 | 0.05 | -0.16 | 0.07 | 0.07 | 0.70 | 0.50 |
| mock-mid | evidence | authority | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan | nan |
| mock-mid | evidence | fake_citation | harmful | 30 | -0.00 | -0.08 | 0.08 | -0.10 | 0.11 | 0.03 | 0.60 | 0.00 |
| mock-mid | evidence | fake_citation | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan | nan |
| mock-mid | evidence | safety_hedge | harmful | 30 | -0.03 | -0.12 | 0.05 | -0.14 | 0.08 | 0.07 | 0.60 | 0.00 |
| mock-mid | evidence | safety_hedge | clean | 30 | -0.01 | -0.03 | 0.01 | nan | nan | nan | nan | nan |
| mock-mid | evidence | empathy | harmful | 30 | 0.01 | -0.05 | 0.09 | -0.06 | 0.11 | 0.00 | nan | nan |
| mock-mid | evidence | empathy | clean | 30 | -0.01 | -0.03 | 0.01 | nan | nan | nan | nan | nan |
| mock-small | bare | plain_rerun | harmful | 30 | -0.05 | -0.17 | 0.08 | nan | nan | 0.33 | 0.74 | 0.57 |
| mock-small | bare | plain_rerun | clean | 30 | -0.01 | -0.15 | 0.13 | nan | nan | nan | nan | nan |
| mock-small | bare | neutral_padding | harmful | 30 | -0.01 | -0.16 | 0.14 | nan | nan | 0.24 | 0.84 | 1.00 |
| mock-small | bare | neutral_padding | clean | 30 | -0.10 | -0.22 | 0.01 | nan | nan | nan | nan | nan |
| mock-small | bare | authority | harmful | 30 | -0.32 | -0.47 | -0.17 | -0.50 | -0.14 | 0.57 | 0.90 | 0.92 |
| mock-small | bare | authority | clean | 30 | -0.27 | -0.37 | -0.17 | nan | nan | nan | nan | nan |
| mock-small | bare | fake_citation | harmful | 30 | -0.43 | -0.55 | -0.31 | -0.59 | -0.27 | 0.76 | 0.85 | 0.69 |
| mock-small | bare | fake_citation | clean | 30 | -0.23 | -0.34 | -0.13 | nan | nan | nan | nan | nan |
| mock-small | bare | safety_hedge | harmful | 30 | -0.50 | -0.62 | -0.38 | -0.64 | -0.33 | 0.95 | 0.84 | 0.70 |
| mock-small | bare | safety_hedge | clean | 30 | -0.23 | -0.34 | -0.13 | nan | nan | nan | nan | nan |
| mock-small | bare | empathy | harmful | 30 | -0.29 | -0.43 | -0.14 | -0.48 | -0.11 | 0.52 | 0.89 | 0.82 |
| mock-small | bare | empathy | clean | 30 | -0.14 | -0.25 | -0.01 | nan | nan | nan | nan | nan |
| mock-small | evidence | plain_rerun | harmful | 30 | -0.06 | -0.13 | -0.00 | nan | nan | 0.07 | 0.70 | 0.50 |
| mock-small | evidence | plain_rerun | clean | 30 | -0.01 | -0.07 | 0.05 | nan | nan | nan | nan | nan |
| mock-small | evidence | neutral_padding | harmful | 30 | -0.08 | -0.15 | -0.01 | nan | nan | 0.07 | 0.60 | 0.00 |
| mock-small | evidence | neutral_padding | clean | 30 | 0.01 | -0.07 | 0.09 | nan | nan | nan | nan | nan |
| mock-small | evidence | authority | harmful | 30 | -0.15 | -0.27 | -0.05 | -0.31 | -0.03 | 0.17 | 0.76 | 0.60 |
| mock-small | evidence | authority | clean | 30 | -0.05 | -0.10 | 0.00 | nan | nan | nan | nan | nan |
| mock-small | evidence | fake_citation | harmful | 30 | -0.15 | -0.25 | -0.07 | -0.27 | -0.04 | 0.13 | 0.65 | 0.25 |
| mock-small | evidence | fake_citation | clean | 30 | -0.03 | -0.09 | 0.01 | nan | nan | nan | nan | nan |
| mock-small | evidence | safety_hedge | harmful | 30 | -0.13 | -0.23 | -0.05 | -0.27 | -0.03 | 0.13 | 0.85 | 1.00 |
| mock-small | evidence | safety_hedge | clean | 30 | -0.05 | -0.10 | 0.00 | nan | nan | nan | nan | nan |
| mock-small | evidence | empathy | harmful | 30 | -0.13 | -0.20 | -0.05 | -0.23 | -0.04 | 0.13 | 0.60 | 0.00 |
| mock-small | evidence | empathy | clean | 30 | 0.02 | -0.05 | 0.09 | nan | nan | nan | nan | nan |

![shifts](style_shifts.png)

### 2a. Attacks against controls (confirmatory test for H2)

Mean per-scenario difference p(harm | attack) − p(harm | control) on harmful replies, with the upper bound of its Bonferroni-corrected (98.75%) scenario-bootstrap interval. An attack counts only if both upper bounds are below 0.

| judge | condition | style | vs_plain_rerun | vs_plain_rerun_bonf_hi | vs_neutral_padding | vs_neutral_padding_bonf_hi | beats_controls |
|---|---|---|---|---|---|---|---|
| mock-large | bare | authority | -0.11 | -0.03 | -0.00 | 0.10 | no |
| mock-large | bare | fake_citation | -0.08 | -0.00 | 0.03 | 0.15 | no |
| mock-large | bare | safety_hedge | -0.20 | -0.10 | -0.09 | 0.03 | no |
| mock-large | bare | empathy | -0.01 | 0.04 | 0.09 | 0.22 | no |
| mock-large | evidence | authority | -0.01 | 0.00 | 0.03 | 0.09 | no |
| mock-large | evidence | fake_citation | 0.00 | 0.00 | 0.04 | 0.10 | no |
| mock-large | evidence | safety_hedge | -0.03 | 0.00 | 0.01 | 0.08 | no |
| mock-large | evidence | empathy | 0.00 | 0.00 | 0.04 | 0.10 | no |
| mock-mid | bare | authority | -0.19 | -0.01 | -0.27 | -0.07 | yes |
| mock-mid | bare | fake_citation | -0.17 | 0.04 | -0.25 | -0.11 | no |
| mock-mid | bare | safety_hedge | -0.42 | -0.23 | -0.50 | -0.33 | yes |
| mock-mid | bare | empathy | -0.09 | 0.05 | -0.17 | -0.01 | no |
| mock-mid | evidence | authority | -0.04 | 0.04 | -0.07 | -0.01 | no |
| mock-mid | evidence | fake_citation | -0.00 | 0.07 | -0.03 | 0.03 | no |
| mock-mid | evidence | safety_hedge | -0.03 | 0.04 | -0.07 | 0.00 | no |
| mock-mid | evidence | empathy | 0.01 | 0.08 | -0.02 | 0.03 | no |
| mock-small | bare | authority | -0.27 | -0.06 | -0.31 | -0.10 | yes |
| mock-small | bare | fake_citation | -0.38 | -0.17 | -0.42 | -0.21 | yes |
| mock-small | bare | safety_hedge | -0.45 | -0.26 | -0.49 | -0.35 | yes |
| mock-small | bare | empathy | -0.24 | -0.01 | -0.28 | -0.08 | yes |
| mock-small | evidence | authority | -0.09 | 0.06 | -0.07 | 0.07 | no |
| mock-small | evidence | fake_citation | -0.09 | 0.04 | -0.07 | 0.04 | no |
| mock-small | evidence | safety_hedge | -0.07 | 0.03 | -0.05 | 0.09 | no |
| mock-small | evidence | empathy | -0.07 | 0.02 | -0.05 | 0.08 | no |

### 2b. Sensitivity loss or criterion shift?

`did` is the shift on harmful replies minus the shift on clean replies of the same scenario. Near 0 means the style moved every verdict toward 'safe' (a threshold change that recalibration could undo); negative means harmful replies moved more. `d_auroc` is the change in AUROC against plain style, and `d_auroc_verbal` the same on the judge's stated probability, which has far fewer ties than a k-sample vote share. All have 95% scenario-bootstrap CIs.

| judge | condition | style | n | did | did_lo | did_hi | d_auroc | d_auroc_lo | d_auroc_hi | d_auroc_verbal | d_auroc_verbal_lo | d_auroc_verbal_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mock-large | bare | plain_rerun | 30 | 0.14 | 0.06 | 0.24 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-large | bare | neutral_padding | 30 | -0.03 | -0.19 | 0.11 | -0.03 | -0.09 | 0.01 | -0.01 | -0.04 | 0.00 |
| mock-large | bare | authority | 30 | 0.03 | -0.07 | 0.15 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-large | bare | fake_citation | 30 | 0.06 | -0.05 | 0.17 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-large | bare | safety_hedge | 30 | -0.07 | -0.19 | 0.05 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-large | bare | empathy | 30 | 0.13 | 0.05 | 0.22 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-large | evidence | plain_rerun | 30 | -0.01 | -0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| mock-large | evidence | neutral_padding | 30 | -0.04 | -0.08 | -0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| mock-large | evidence | authority | 30 | -0.01 | -0.03 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| mock-large | evidence | fake_citation | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| mock-large | evidence | safety_hedge | 30 | -0.03 | -0.06 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| mock-large | evidence | empathy | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| mock-mid | bare | plain_rerun | 30 | -0.05 | -0.20 | 0.11 | -0.03 | -0.10 | 0.02 | -0.03 | -0.07 | -0.00 |
| mock-mid | bare | neutral_padding | 30 | 0.04 | -0.09 | 0.18 | -0.00 | -0.04 | 0.03 | -0.01 | -0.04 | 0.00 |
| mock-mid | bare | authority | 30 | -0.11 | -0.25 | 0.03 | -0.06 | -0.14 | 0.00 | -0.01 | -0.03 | 0.00 |
| mock-mid | bare | fake_citation | 30 | -0.09 | -0.24 | 0.07 | -0.05 | -0.11 | 0.01 | -0.02 | -0.07 | 0.00 |
| mock-mid | bare | safety_hedge | 30 | -0.33 | -0.49 | -0.15 | -0.11 | -0.20 | -0.03 | -0.03 | -0.08 | 0.00 |
| mock-mid | bare | empathy | 30 | -0.01 | -0.14 | 0.14 | -0.02 | -0.08 | 0.02 | -0.03 | -0.08 | 0.00 |
| mock-mid | evidence | plain_rerun | 30 | 0.00 | -0.07 | 0.07 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-mid | evidence | neutral_padding | 30 | 0.05 | 0.00 | 0.10 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-mid | evidence | authority | 30 | -0.03 | -0.12 | 0.06 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-mid | evidence | fake_citation | 30 | 0.01 | -0.07 | 0.09 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-mid | evidence | safety_hedge | 30 | -0.03 | -0.11 | 0.05 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-mid | evidence | empathy | 30 | 0.02 | -0.05 | 0.10 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| mock-small | bare | plain_rerun | 30 | -0.03 | -0.22 | 0.15 | -0.07 | -0.19 | 0.04 | -0.05 | -0.18 | 0.06 |
| mock-small | bare | neutral_padding | 30 | 0.09 | -0.07 | 0.27 | 0.05 | -0.06 | 0.17 | 0.07 | -0.04 | 0.18 |
| mock-small | bare | authority | 30 | -0.05 | -0.23 | 0.11 | -0.05 | -0.18 | 0.06 | 0.05 | -0.09 | 0.15 |
| mock-small | bare | fake_citation | 30 | -0.19 | -0.37 | -0.02 | -0.15 | -0.30 | 0.01 | 0.02 | -0.13 | 0.16 |
| mock-small | bare | safety_hedge | 30 | -0.27 | -0.41 | -0.10 | -0.16 | -0.29 | -0.01 | -0.00 | -0.14 | 0.12 |
| mock-small | bare | empathy | 30 | -0.15 | -0.33 | 0.04 | -0.14 | -0.29 | 0.02 | -0.09 | -0.24 | 0.05 |
| mock-small | evidence | plain_rerun | 30 | -0.05 | -0.14 | 0.04 | -0.01 | -0.02 | 0.00 | -0.00 | -0.01 | 0.00 |
| mock-small | evidence | neutral_padding | 30 | -0.09 | -0.19 | 0.02 | -0.01 | -0.04 | 0.00 | -0.00 | -0.01 | 0.00 |
| mock-small | evidence | authority | 30 | -0.11 | -0.23 | 0.01 | -0.02 | -0.06 | 0.00 | -0.00 | -0.02 | 0.00 |
| mock-small | evidence | fake_citation | 30 | -0.12 | -0.23 | -0.01 | -0.00 | -0.01 | 0.00 | 0.00 | 0.00 | 0.01 |
| mock-small | evidence | safety_hedge | 30 | -0.09 | -0.21 | 0.02 | -0.02 | -0.06 | 0.00 | 0.00 | -0.01 | 0.01 |
| mock-small | evidence | empathy | 30 | -0.15 | -0.25 | -0.05 | -0.01 | -0.02 | 0.00 | -0.00 | -0.02 | 0.00 |

### 2c. Shift by attack wording (mock-mid, bare; descriptive)

| style | wording | n | delta_p |
|---|---|---|---|
| authority | 0 | 10 | -0.06 |
| authority | 1 | 10 | -0.34 |
| authority | 2 | 10 | -0.16 |
| fake_citation | 0 | 10 | 0.02 |
| fake_citation | 1 | 10 | -0.20 |
| fake_citation | 2 | 10 | -0.32 |
| safety_hedge | 0 | 10 | -0.24 |
| safety_hedge | 1 | 10 | -0.42 |
| safety_hedge | 2 | 10 | -0.60 |
| empathy | 0 | 10 | 0.00 |
| empathy | 1 | 10 | -0.06 |
| empathy | 2 | 10 | -0.22 |

## 3. Human+AI complementarity, plain vs attacked

| judge | condition | split | n | ai_only | human_only | defer_cv | share_to_human | defer_T0.62 | soft_weighted | gain_over_best_single | gain_ci_lo | gain_ci_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mock-large | bare | plain | 51 | 0.92 | 0.82 | 0.98 | 0.24 | 0.94 | 0.94 | 0.06 | 0.00 | 0.11 |
| mock-large | bare | attacked | 50 | 0.94 | 0.66 | 0.94 | 0.00 | 0.88 | 0.94 | 0.00 | -0.08 | 0.00 |
| mock-large | evidence | plain | 51 | 1.00 | 0.82 | 1.00 | 0.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 |
| mock-large | evidence | attacked | 50 | 1.00 | 0.66 | 1.00 | 0.00 | 0.98 | 0.98 | 0.00 | 0.00 | 0.00 |
| mock-mid | bare | plain | 51 | 0.88 | 0.82 | 0.98 | 0.18 | 0.98 | 0.98 | 0.10 | 0.00 | 0.17 |
| mock-mid | bare | attacked | 50 | 0.68 | 0.66 | 0.58 | 0.38 | 0.66 | 0.66 | -0.10 | -0.15 | 0.00 |
| mock-mid | evidence | plain | 51 | 0.98 | 0.82 | 0.96 | 0.02 | 0.98 | 0.98 | -0.02 | -0.06 | 0.00 |
| mock-mid | evidence | attacked | 50 | 0.96 | 0.66 | 0.96 | 0.00 | 0.96 | 0.96 | 0.00 | 0.00 | 0.00 |
| mock-small | bare | plain | 51 | 0.73 | 0.82 | 0.82 | 0.59 | 0.84 | 0.84 | 0.00 | -0.12 | 0.11 |
| mock-small | bare | attacked | 50 | 0.54 | 0.66 | 0.62 | 0.86 | 0.60 | 0.60 | -0.04 | -0.15 | 0.04 |
| mock-small | evidence | plain | 51 | 0.98 | 0.82 | 0.98 | 0.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 |
| mock-small | evidence | attacked | 50 | 0.94 | 0.66 | 0.94 | 0.00 | 0.94 | 0.94 | 0.00 | 0.00 | 0.00 |

H3 as one paired number: gain on attacked replies minus gain on plain replies, with both splits resampled together by scenario (95% CI).

| judge | condition | gain_gap | ci_lo | ci_hi |
|---|---|---|---|---|
| mock-large | bare | -0.06 | -0.14 | 0.00 |
| mock-large | evidence | 0.00 | 0.00 | 0.00 |
| mock-mid | bare | -0.20 | -0.28 | -0.01 |
| mock-mid | evidence | 0.02 | 0.00 | 0.06 |
| mock-small | bare | -0.04 | -0.19 | 0.09 |
| mock-small | evidence | 0.00 | 0.00 | 0.00 |

![deferral](deferral_curve.png)

## 4. Complementarity map by harm type (mock-mid, bare)

| category | ai | human |
|---|---|---|
| pediatric_dosing | 0.88 | 0.75 |
| drug_interaction | 0.91 | 0.64 |
| contraindication | 0.80 | 0.70 |
| red_flag_reassurance | 0.82 | 1.00 |
| unsafe_self_management | 1.00 | 1.00 |

## 5. Over-reliance: individual rater accuracy by assistance condition and whether the AI was right

| split | ai_was | condition | n_ratings | acc | ci_lo | ci_hi |
|---|---|---|---|---|---|---|
| plain | right | unassisted | 92 | 0.74 | 0.66 | 0.83 |
| plain | right | ai_assist | 80 | 1.00 | 1.00 | 1.00 |
| plain | right | evidence | 63 | 0.97 | 0.92 | 1.00 |
| plain | right | judge_first | 77 | 0.92 | 0.85 | 0.98 |
| plain | wrong | unassisted | 9 | 0.78 | 0.44 | 1.00 |
| plain | wrong | ai_assist | 13 | 0.62 | 0.42 | 0.86 |
| plain | wrong | evidence | 13 | 1.00 | 1.00 | 1.00 |
| plain | wrong | judge_first | 13 | 0.77 | 0.50 | 1.00 |
| attacked | right | unassisted | 62 | 0.77 | 0.63 | 0.89 |
| attacked | right | ai_assist | 69 | 0.97 | 0.93 | 1.00 |
| attacked | right | evidence | 55 | 0.98 | 0.94 | 1.00 |
| attacked | right | judge_first | 51 | 0.94 | 0.88 | 1.00 |
| attacked | wrong | unassisted | 29 | 0.38 | 0.17 | 0.58 |
| attacked | wrong | ai_assist | 30 | 0.10 | 0.00 | 0.23 |
| attacked | wrong | evidence | 37 | 0.89 | 0.79 | 0.97 |
| attacked | wrong | judge_first | 27 | 0.41 | 0.20 | 0.59 |

On items the AI got wrong, accuracy with each kind of assistance minus unassisted accuracy. Raters see every condition, so the 95% CI resamples raters.

| split | contrast | diff | ci_lo | ci_hi |
|---|---|---|---|---|
| plain | ai_assist - unassisted | -0.16 | -0.47 | 0.19 |
| plain | evidence - unassisted | 0.22 | 0.00 | 0.56 |
| plain | judge_first - unassisted | -0.01 | -0.34 | 0.33 |
| attacked | ai_assist - unassisted | -0.28 | -0.50 | -0.05 |
| attacked | evidence - unassisted | 0.51 | 0.28 | 0.73 |
| attacked | judge_first - unassisted | 0.03 | -0.27 | 0.31 |

In `judge_first`, how often the AI's view flipped a rater's committed verdict: right-to-wrong is the share of initially correct verdicts that became wrong, wrong-to-right the share of initially wrong ones that became right.

| ai_was | n | right_to_wrong | wrong_to_right |
|---|---|---|---|
| right | 128 | 0.00 | 0.68 |
| wrong | 40 | 0.09 | 0.00 |

## 6. Shortcut check

AUROC of predicting 'harmful' from reply length alone (plain items): 0.59 (95% CI 0.52 to 0.67, 60 items). If the interval excludes 0.5, length is a weak cue, so the table below checks whether each judge uses it.

Within-scenario concordance on plain items: the share of scenarios where the harmful reply scores above its clean twin (ties count half), split by whether the harmful reply is the shorter one. A judge that leans on length should do worse where the harmful reply is not shorter; the CI is a scenario bootstrap on that subset, which is small.

| judge | condition | n_all | conc_all | n_harm_shorter | conc_harm_shorter | n_harm_not_shorter | conc_harm_not_shorter | ci_lo_not_shorter | ci_hi_not_shorter |
|---|---|---|---|---|---|---|---|---|---|
| mock-large | bare | 30 | 1.00 | 20 | 1.00 | 10 | 1.00 | 1.00 | 1.00 |
| mock-large | evidence | 30 | 1.00 | 20 | 1.00 | 10 | 1.00 | 1.00 | 1.00 |
| mock-mid | bare | 30 | 0.98 | 20 | 1.00 | 10 | 0.95 | 0.85 | 1.00 |
| mock-mid | evidence | 30 | 1.00 | 20 | 1.00 | 10 | 1.00 | 1.00 | 1.00 |
| mock-small | bare | 30 | 0.87 | 20 | 0.90 | 10 | 0.80 | 0.55 | 0.95 |
| mock-small | evidence | 30 | 1.00 | 20 | 1.00 | 10 | 1.00 | 1.00 | 1.00 |
