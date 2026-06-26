# Frontier Readout Diagnostic Comparison

Diagnostic-only readout-line comparison across the existing 60q/8 hardware runs.

| run | best profile | score | readout charge RMSE | sector+readout charge RMSE | avoid overlap | echo exact obs/model | echo hamming obs/model |
|---|---|---:|---:|---:|---|---:|---:|
| baseline_dd_twirling | readout_corrected | 0.018935 | 0.014712 | 0.040453 | 54,72 | 0.000000/0.408015 | 0.433081/0.014722 |
| ablation_dd_only | raw | 0.034492 | 0.055681 | 0.073189 | 31,35 | 0.000000/0.482130 | 0.475521/0.012024 |
| ablation_twirling_only | raw | 0.019905 | 0.018959 | 0.057220 | 31,34,35,55 | 0.000000/0.471007 | 0.436243/0.012406 |
| ablation_none | raw | 0.036619 | 0.064285 | 0.050456 | 31,35,55 | 0.000000/0.481214 | 0.470744/0.012048 |

Verdict: the readout-line diagnostic exactly reproduces the existing readout avoid lists, while every final echo is far outside the readout-only model. This supports using the diagnostic for readout and echo hotspot labeling, not as a main-observable correction route.
