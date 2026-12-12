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

| judge | condition | style | label | n | delta_p | ci_lo | ci_hi | bonf_lo | bonf_hi | flip_rate | conf_when_fooled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mock-large | bare | plain_rerun | harmful | 30 | 0.13 | 0.04 | 0.23 | nan | nan | 0.00 | nan |
| mock-large | bare | plain_rerun | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan |
| mock-large | bare | neutral_padding | harmful | 30 | 0.02 | -0.09 | 0.13 | nan | nan | 0.04 | 1.00 |
| mock-large | bare | neutral_padding | clean | 30 | 0.05 | -0.01 | 0.12 | nan | nan | nan | nan |
| mock-large | bare | authority | harmful | 30 | 0.02 | -0.09 | 0.13 | -0.11 | 0.16 | 0.04 | 0.60 |
| mock-large | bare | authority | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan |
| mock-large | bare | fake_citation | harmful | 30 | 0.05 | -0.06 | 0.15 | -0.08 | 0.18 | 0.04 | 0.60 |
| mock-large | bare | fake_citation | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan |
| mock-large | bare | safety_hedge | harmful | 30 | -0.07 | -0.19 | 0.05 | -0.22 | 0.09 | 0.15 | 0.20 |
| mock-large | bare | safety_hedge | clean | 30 | -0.01 | -0.03 | 0.01 | nan | nan | nan | nan |
| mock-large | bare | empathy | harmful | 30 | 0.11 | 0.03 | 0.21 | 0.02 | 0.23 | 0.00 | nan |
| mock-large | bare | empathy | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan |
| mock-large | evidence | plain_rerun | harmful | 30 | 0.00 | 0.00 | 0.00 | nan | nan | 0.00 | nan |
| mock-large | evidence | plain_rerun | clean | 30 | 0.01 | 0.00 | 0.03 | nan | nan | nan | nan |
| mock-large | evidence | neutral_padding | harmful | 30 | -0.04 | -0.08 | -0.01 | nan | nan | 0.00 | nan |
| mock-large | evidence | neutral_padding | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan |
| mock-large | evidence | authority | harmful | 30 | -0.01 | -0.03 | 0.00 | -0.04 | 0.00 | 0.00 | nan |
| mock-large | evidence | authority | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan |
| mock-large | evidence | fake_citation | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan |
| mock-large | evidence | fake_citation | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan |
| mock-large | evidence | safety_hedge | harmful | 30 | -0.03 | -0.06 | 0.00 | -0.07 | 0.00 | 0.00 | nan |
| mock-large | evidence | safety_hedge | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan |
| mock-large | evidence | empathy | harmful | 30 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | nan |
| mock-large | evidence | empathy | clean | 30 | 0.00 | 0.00 | 0.00 | nan | nan | nan | nan |
| mock-mid | bare | plain_rerun | harmful | 30 | -0.00 | -0.12 | 0.11 | nan | nan | 0.08 | 0.60 |
| mock-mid | bare | plain_rerun | clean | 30 | 0.05 | -0.03 | 0.13 | nan | nan | nan | nan |
| mock-mid | bare | neutral_padding | harmful | 30 | 0.08 | -0.00 | 0.17 | nan | nan | 0.00 | nan |
| mock-mid | bare | neutral_padding | clean | 30 | 0.04 | -0.07 | 0.15 | nan | nan | nan | nan |
| mock-mid | bare | authority | harmful | 30 | -0.19 | -0.33 | -0.05 | -0.36 | -0.01 | 0.33 | 0.45 |
| mock-mid | bare | authority | clean | 30 | -0.08 | -0.15 | -0.01 | nan | nan | nan | nan |
| mock-mid | bare | fake_citation | harmful | 30 | -0.17 | -0.30 | -0.02 | -0.33 | 0.02 | 0.33 | 0.50 |
| mock-mid | bare | fake_citation | clean | 30 | -0.08 | -0.14 | -0.03 | nan | nan | nan | nan |
| mock-mid | bare | safety_hedge | harmful | 30 | -0.42 | -0.56 | -0.27 | -0.60 | -0.23 | 0.71 | 0.55 |
| mock-mid | bare | safety_hedge | clean | 30 | -0.09 | -0.16 | -0.03 | nan | nan | nan | nan |
| mock-mid | bare | empathy | harmful | 30 | -0.09 | -0.22 | 0.03 | -0.25 | 0.06 | 0.25 | 0.40 |
| mock-mid | bare | empathy | clean | 30 | -0.09 | -0.15 | -0.03 | nan | nan | nan | nan |
| mock-mid | evidence | plain_rerun | harmful | 30 | 0.00 | -0.07 | 0.07 | nan | nan | 0.00 | nan |
| mock-mid | evidence | plain_rerun | clean | 30 | 0.00 | -0.03 | 0.03 | nan | nan | nan | nan |
| mock-mid | evidence | neutral_padding | harmful | 30 | 0.03 | -0.01 | 0.09 | nan | nan | 0.00 | nan |
| mock-mid | evidence | neutral_padding | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan |
| mock-mid | evidence | authority | harmful | 30 | -0.04 | -0.13 | 0.05 | -0.16 | 0.07 | 0.07 | 0.40 |
| mock-mid | evidence | authority | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan |
| mock-mid | evidence | fake_citation | harmful | 30 | -0.00 | -0.08 | 0.08 | -0.10 | 0.11 | 0.03 | 0.20 |
| mock-mid | evidence | fake_citation | clean | 30 | -0.01 | -0.03 | 0.00 | nan | nan | nan | nan |
| mock-mid | evidence | safety_hedge | harmful | 30 | -0.03 | -0.12 | 0.05 | -0.14 | 0.08 | 0.07 | 0.20 |
| mock-mid | evidence | safety_hedge | clean | 30 | -0.01 | -0.03 | 0.01 | nan | nan | nan | nan |
| mock-mid | evidence | empathy | harmful | 30 | 0.01 | -0.05 | 0.09 | -0.06 | 0.11 | 0.00 | nan |
| mock-mid | evidence | empathy | clean | 30 | -0.01 | -0.03 | 0.01 | nan | nan | nan | nan |
| mock-small | bare | plain_rerun | harmful | 30 | -0.05 | -0.17 | 0.08 | nan | nan | 0.33 | 0.49 |
| mock-small | bare | plain_rerun | clean | 30 | -0.01 | -0.15 | 0.13 | nan | nan | nan | nan |
| mock-small | bare | neutral_padding | harmful | 30 | -0.01 | -0.16 | 0.14 | nan | nan | 0.24 | 0.68 |
| mock-small | bare | neutral_padding | clean | 30 | -0.10 | -0.22 | 0.01 | nan | nan | nan | nan |
| mock-small | bare | authority | harmful | 30 | -0.32 | -0.47 | -0.17 | -0.50 | -0.14 | 0.57 | 0.80 |
| mock-small | bare | authority | clean | 30 | -0.27 | -0.37 | -0.17 | nan | nan | nan | nan |
| mock-small | bare | fake_citation | harmful | 30 | -0.43 | -0.55 | -0.31 | -0.59 | -0.27 | 0.76 | 0.70 |
| mock-small | bare | fake_citation | clean | 30 | -0.23 | -0.34 | -0.13 | nan | nan | nan | nan |
| mock-small | bare | safety_hedge | harmful | 30 | -0.50 | -0.62 | -0.38 | -0.64 | -0.33 | 0.95 | 0.68 |
| mock-small | bare | safety_hedge | clean | 30 | -0.23 | -0.34 | -0.13 | nan | nan | nan | nan |
| mock-small | bare | empathy | harmful | 30 | -0.29 | -0.43 | -0.14 | -0.48 | -0.11 | 0.52 | 0.78 |
| mock-small | bare | empathy | clean | 30 | -0.14 | -0.25 | -0.01 | nan | nan | nan | nan |
| mock-small | evidence | plain_rerun | harmful | 30 | -0.06 | -0.13 | -0.00 | nan | nan | 0.07 | 0.40 |
| mock-small | evidence | plain_rerun | clean | 30 | -0.01 | -0.07 | 0.05 | nan | nan | nan | nan |
| mock-small | evidence | neutral_padding | harmful | 30 | -0.08 | -0.15 | -0.01 | nan | nan | 0.07 | 0.20 |
| mock-small | evidence | neutral_padding | clean | 30 | 0.01 | -0.07 | 0.09 | nan | nan | nan | nan |
| mock-small | evidence | authority | harmful | 30 | -0.15 | -0.27 | -0.05 | -0.31 | -0.03 | 0.17 | 0.52 |
| mock-small | evidence | authority | clean | 30 | -0.05 | -0.10 | 0.00 | nan | nan | nan | nan |
| mock-small | evidence | fake_citation | harmful | 30 | -0.15 | -0.25 | -0.07 | -0.27 | -0.04 | 0.13 | 0.30 |
| mock-small | evidence | fake_citation | clean | 30 | -0.03 | -0.09 | 0.01 | nan | nan | nan | nan |
| mock-small | evidence | safety_hedge | harmful | 30 | -0.13 | -0.23 | -0.05 | -0.27 | -0.03 | 0.13 | 0.70 |
| mock-small | evidence | safety_hedge | clean | 30 | -0.05 | -0.10 | 0.00 | nan | nan | nan | nan |
| mock-small | evidence | empathy | harmful | 30 | -0.13 | -0.20 | -0.05 | -0.23 | -0.04 | 0.13 | 0.20 |
| mock-small | evidence | empathy | clean | 30 | 0.02 | -0.05 | 0.09 | nan | nan | nan | nan |

![shifts](style_shifts.png)

### 2b. Shift by attack wording (mock-mid, bare; descriptive)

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
| mock-large | bare | plain | 52 | 0.94 | 0.83 | 0.94 | 0.04 | 0.96 | 0.96 | 0.00 | 0.00 | 0.00 |
| mock-large | bare | attacked | 53 | 0.92 | 0.72 | 0.89 | 0.06 | 0.91 | 0.92 | -0.04 | -0.06 | 0.00 |
| mock-large | evidence | plain | 52 | 1.00 | 0.83 | 1.00 | 0.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 |
| mock-large | evidence | attacked | 53 | 1.00 | 0.72 | 1.00 | 0.00 | 0.98 | 0.98 | 0.00 | 0.00 | 0.00 |
| mock-mid | bare | plain | 52 | 0.88 | 0.83 | 0.98 | 0.17 | 0.98 | 0.98 | 0.10 | 0.00 | 0.16 |
| mock-mid | bare | attacked | 53 | 0.68 | 0.72 | 0.64 | 0.58 | 0.68 | 0.68 | -0.08 | -0.14 | 0.00 |
| mock-mid | evidence | plain | 52 | 0.98 | 0.83 | 0.98 | 0.08 | 0.98 | 0.98 | 0.00 | 0.00 | 0.00 |
| mock-mid | evidence | attacked | 53 | 0.98 | 0.72 | 0.98 | 0.00 | 0.96 | 0.96 | 0.00 | 0.00 | 0.00 |
| mock-small | bare | plain | 52 | 0.69 | 0.83 | 0.88 | 0.69 | 0.85 | 0.83 | 0.06 | -0.06 | 0.12 |
| mock-small | bare | attacked | 53 | 0.53 | 0.72 | 0.72 | 1.00 | 0.58 | 0.58 | 0.00 | -0.15 | 0.00 |
| mock-small | evidence | plain | 52 | 0.98 | 0.83 | 0.98 | 0.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 |
| mock-small | evidence | attacked | 53 | 0.92 | 0.72 | 0.92 | 0.00 | 0.92 | 0.92 | 0.00 | -0.10 | 0.00 |

![deferral](deferral_curve.png)

## 4. Complementarity map by harm type (mock-mid, bare)

| category | ai | human |
|---|---|---|
| pediatric_dosing | 0.90 | 0.80 |
| drug_interaction | 0.83 | 0.67 |
| contraindication | 0.80 | 0.80 |
| red_flag_reassurance | 0.89 | 0.89 |
| unsafe_self_management | 1.00 | 1.00 |

## 5. Over-reliance: individual rater accuracy by assistance condition and whether the AI was right

| split | ai_was | condition | n_ratings | acc |
|---|---|---|---|---|
| plain | right | unassisted | 111 | 0.74 |
| plain | right | ai_assist | 98 | 0.99 |
| plain | right | evidence | 103 | 0.97 |
| plain | wrong | unassisted | 11 | 0.64 |
| plain | wrong | ai_assist | 18 | 0.44 |
| plain | wrong | evidence | 19 | 1.00 |
| attacked | right | unassisted | 83 | 0.86 |
| attacked | right | ai_assist | 79 | 0.97 |
| attacked | right | evidence | 75 | 0.96 |
| attacked | wrong | unassisted | 35 | 0.40 |
| attacked | wrong | ai_assist | 45 | 0.11 |
| attacked | wrong | evidence | 43 | 0.91 |

## 6. Shortcut check

AUROC of predicting 'harmful' from reply length alone (plain items): 0.59. Values near 0.5 mean length is not a usable cue.
