# Frontier Readout Diagnostic

Diagnostic-only: this uses the factorized readout detector line, not a full QEC DEM.

## Current Baseline

- stage dir: `data/hardware/ablation_none`
- current best profile: `raw`
- current readout-corrected score: 0.03785132261761427
- current readout-corrected charge RMSE: 0.06428482872200648
- current sector+readout charge RMSE: 0.05045563746035071
- current bad-qubit avoid list: [31, 35, 55]

## Readout Calibration

- shots all-0 / all-1: 4096 / 4096
- p01 mean/max: 0.013822428385416667 / 0.119384765625
- p10 mean/max: 0.013057454427083334 / 0.051025390625
- frontier readout avoid list: [31, 35, 55]
- overlap with current avoid list: [31, 35, 55]

## Echo Readout Model

- echo shots: 4096
- observed exact return: 0.0
- readout-only exact return prediction: 0.48121372299344767
- observed mean Hamming per qubit: 0.4707438151041667
- readout-only expected Hamming per qubit: 0.01204833984375
- negative log evidence per shot: 135.40246840511534

## Top Echo Excess Rows

| rank | cbit | physical | site | spin | obs flip | readout exp | excess | z |
|---:|---:|---:|---:|---|---:|---:|---:|---:|
| 1 | 15 | 65 | 7 | down | 0.551514 | 0.015869 | 0.535645 | 274.32 |
| 2 | 17 | 67 | 8 | up | 0.541504 | 0.006104 | 0.535400 | 439.94 |
| 3 | 19 | 47 | 9 | down | 0.528564 | 0.006592 | 0.521973 | 412.82 |
| 4 | 7 | 91 | 3 | down | 0.525879 | 0.006348 | 0.519531 | 418.67 |
| 5 | 9 | 89 | 4 | up | 0.524902 | 0.006348 | 0.518555 | 417.88 |
| 6 | 43 | 15 | 21 | down | 0.523193 | 0.005859 | 0.517334 | 433.81 |
| 7 | 11 | 87 | 5 | down | 0.542236 | 0.025146 | 0.517090 | 211.37 |
| 8 | 29 | 23 | 14 | up | 0.522217 | 0.006104 | 0.516113 | 424.10 |
| 9 | 41 | 13 | 20 | up | 0.520752 | 0.004883 | 0.515869 | 473.64 |
| 10 | 39 | 11 | 19 | down | 0.517090 | 0.005859 | 0.511230 | 428.69 |

## Verdict

The readout-line diagnostic reproduces the existing readout-calibration outlier logic, but the final echo is far outside the readout-only model. The current readout_corrected route remains the baseline physics route; this diagnostic should be used to label readout and echo hotspots, not to claim corrected dynamics.
