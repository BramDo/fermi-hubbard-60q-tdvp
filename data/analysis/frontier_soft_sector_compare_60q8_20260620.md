# Frontier Soft-Sector Comparison

Optional diagnostic sweep. Negative delta means the soft-sector route scored lower than the existing best route for that run.

| run | current best | current score | best soft score | delta vs current | lambda | soft charge RMSE | ESS frac |
|---|---|---:|---:|---:|---:|---:|---:|
| baseline_dd_twirling | readout_corrected | 0.018935 | 0.018859 | -0.000076 | 0.2 | 0.016475 | 0.637073 |
| ablation_dd_only | raw | 0.034492 | 0.026186 | -0.008306 | 0.2 | 0.027137 | 0.522435 |
| ablation_twirling_only | raw | 0.019905 | 0.018950 | -0.000955 | 0.1 | 0.016443 | 0.789443 |
| ablation_none | raw | 0.036619 | 0.023881 | -0.012738 | 0.5 | 0.024295 | 0.275021 |

Verdict: soft-sector reweighting can improve the multi-observable score, especially on weaker ablation runs. On the headline DD+twirling baseline the improvement is tiny and charge RMSE worsens, so the route should remain opt-in and diagnostic-only until validated on hold-out data.
