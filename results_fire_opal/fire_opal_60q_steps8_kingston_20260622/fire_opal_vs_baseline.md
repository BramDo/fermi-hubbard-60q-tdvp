# Fire Opal vs no-Fire baseline

Status: complete.

Fire Opal run:

- backend: `ibm_kingston`
- main action: `2330654`
- readout action: `2330655`
- echo action: `2330656`
- result file: `ibm_staged_raw_results.json`
- summary file: `ibm_staged_summary.json`
- comparison profile: `readout_corrected`

No-Fire baseline:

- path: `data/hardware/baseline_dd_twirling`
- backend: `ibm_kingston`
- comparison profile: `readout_corrected`

| metric | no Fire baseline | Fire Opal | delta | result |
|---|---:|---:|---:|---|
| observable score | 0.0189349043 | 0.0126727953 | -0.0062621090 | improved |
| occupation RMSE | 0.0206055114 | 0.0124842710 | -0.0081212405 | improved |
| charge RMSE | 0.0147124971 | 0.0154269036 | +0.0007144065 | worsened |
| spin RMSE | 0.0384953352 | 0.0196325936 | -0.0188627416 | improved |
| double-occupancy RMSE | 0.0335655657 | 0.0180602444 | -0.0155053214 | improved |

Interpretation: Fire Opal improved the aggregate score and most local
observable metrics against the saved no-Fire `ibm_kingston` baseline. Charge
RMSE is the one measured metric that is slightly worse in this run.

Fire Opal emitted a warning that the submitted circuits may already have been
pre-processed/transpiled, so the possible Q-CTRL performance gain may be
limited. That warning should be preserved when interpreting the comparison.
