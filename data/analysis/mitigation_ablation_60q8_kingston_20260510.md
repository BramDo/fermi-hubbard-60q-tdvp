# 60q/8 Kingston DD/twirling ablation - 2026-05-10

Setup: 60 qubits / 30 sites, steps=8, native-fswap-cz, ibm_kingston, avoid qubits `[51,80,81,127,147]`, 4096 shots, same MPS reference as the prior 60q/8 comparison.

Verdict: keep `DD+twirling` as the headline noise route. `twirling only` is competitive for occupation/spin RMSE, but loses on charge conservation and total observable score. `DD only` and `none` are not good routes for this circuit depth.

| variant | DD | twirl | recommended | score | occ RMSE | charge RMSE | spin RMSE | double RMSE | total charge err | sector | hamming/q |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DD+twirling baseline | yes | yes | readout_corrected | 0.01892 | 0.02322 | 0.01446 | 0.04413 | 0.02550 | -0.16589 | 0.02881 | 0.43308 |
| twirling only | no | yes | readout_corrected | 0.02016 | 0.02184 | 0.01885 | 0.03941 | 0.02544 | -0.33268 | 0.02881 | 0.43624 |
| DD only | yes | no | raw | 0.03527 | 0.03719 | 0.05430 | 0.05083 | 0.01719 | -1.52100 | 0.01978 | 0.47552 |
| none | no | no | raw | 0.03836 | 0.04034 | 0.06078 | 0.05306 | 0.01451 | -1.75488 | 0.01904 | 0.47074 |

Notes: exact echo return is zero for all variants at this size/depth, so it is diagnostic only. The useful comparison is local-observable RMSE against the MPS reference plus sector survival and charge bias.

CSV: `results_ibm_staged/mitigation_ablation_60q8_kingston_20260510.csv`

Run dirs:
- DD+twirling baseline: `results_ibm_staged_paper_route_60q_steps8_kingston_avoid_bad_hw/staged_run_20260510T205438Z/q60_steps8`
- twirling only: `results_ibm_staged_ablation_60q8_twirling_only_hw/staged_run_20260510T213249Z/q60_steps8`
- DD only: `results_ibm_staged_ablation_60q8_dd_only_hw/staged_run_20260510T213030Z/q60_steps8`
- none: `results_ibm_staged_ablation_60q8_none_hw/staged_run_20260510T213503Z/q60_steps8`
