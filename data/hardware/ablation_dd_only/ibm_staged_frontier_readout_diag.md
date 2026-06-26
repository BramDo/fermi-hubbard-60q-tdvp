# Frontier Readout Diagnostic

Diagnostic-only: this uses the factorized readout detector line, not a full QEC DEM.

## Current Baseline

- stage dir: `data/hardware/ablation_dd_only`
- current best profile: `raw`
- current readout-corrected score: 0.03494450034442131
- current readout-corrected charge RMSE: 0.05568125818833502
- current sector+readout charge RMSE: 0.07318947617719347
- current bad-qubit avoid list: [31, 35]

## Readout Calibration

- shots all-0 / all-1: 4096 / 4096
- p01 mean/max: 0.013313802083333333 / 0.10400390625
- p10 mean/max: 0.01318359375 / 0.052734375
- frontier readout avoid list: [31, 35]
- overlap with current avoid list: [31, 35]

## Echo Readout Model

- echo shots: 4096
- observed exact return: 0.0
- readout-only exact return prediction: 0.48212955017353043
- observed mean Hamming per qubit: 0.47552083333333334
- readout-only expected Hamming per qubit: 0.01202392578125
- negative log evidence per shot: 135.82550564344598

## Top Echo Excess Rows

| rank | cbit | physical | site | spin | obs flip | readout exp | excess | z |
|---:|---:|---:|---:|---|---:|---:|---:|---:|
| 1 | 17 | 67 | 8 | up | 0.552490 | 0.005127 | 0.547363 | 490.50 |
| 2 | 15 | 65 | 7 | down | 0.554443 | 0.014648 | 0.539795 | 287.55 |
| 3 | 9 | 89 | 4 | up | 0.534424 | 0.003174 | 0.531250 | 604.47 |
| 4 | 43 | 15 | 21 | down | 0.529053 | 0.005371 | 0.523682 | 458.55 |
| 5 | 41 | 13 | 20 | up | 0.528809 | 0.009033 | 0.519775 | 351.60 |
| 6 | 11 | 87 | 5 | down | 0.536621 | 0.018799 | 0.517822 | 244.01 |
| 7 | 23 | 43 | 11 | down | 0.524414 | 0.008545 | 0.515869 | 358.70 |
| 8 | 57 | 93 | 28 | up | 0.526611 | 0.010742 | 0.515869 | 320.27 |
| 9 | 39 | 11 | 19 | down | 0.517090 | 0.005615 | 0.511475 | 438.07 |
| 10 | 13 | 85 | 6 | up | 0.522705 | 0.012695 | 0.510010 | 291.55 |

## Verdict

The readout-line diagnostic reproduces the existing readout-calibration outlier logic, but the final echo is far outside the readout-only model. The current readout_corrected route remains the baseline physics route; this diagnostic should be used to label readout and echo hotspots, not to claim corrected dynamics.
