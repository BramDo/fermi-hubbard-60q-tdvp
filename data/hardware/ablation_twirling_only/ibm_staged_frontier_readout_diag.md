# Frontier Readout Diagnostic

Diagnostic-only: this uses the factorized readout detector line, not a full QEC DEM.

## Current Baseline

- stage dir: `data/hardware/ablation_twirling_only`
- current best profile: `raw`
- current readout-corrected score: 0.020287552427320256
- current readout-corrected charge RMSE: 0.01895929967101353
- current sector+readout charge RMSE: 0.057220376624068155
- current bad-qubit avoid list: [31, 34, 35, 55]

## Readout Calibration

- shots all-0 / all-1: 4096 / 4096
- p01 mean/max: 0.014742024739583333 / 0.144287109375
- p10 mean/max: 0.0138427734375 / 0.061279296875
- frontier readout avoid list: [31, 34, 35, 55]
- overlap with current avoid list: [31, 34, 35, 55]

## Echo Readout Model

- echo shots: 4096
- observed exact return: 0.0
- readout-only exact return prediction: 0.4710071959322215
- observed mean Hamming per qubit: 0.43624267578125
- readout-only expected Hamming per qubit: 0.012406412760416667
- negative log evidence per shot: 124.48001357346752

## Top Echo Excess Rows

| rank | cbit | physical | site | spin | obs flip | readout exp | excess | z |
|---:|---:|---:|---:|---|---:|---:|---:|---:|
| 1 | 13 | 85 | 6 | up | 0.508789 | 0.010254 | 0.498535 | 316.72 |
| 2 | 11 | 87 | 5 | down | 0.510742 | 0.020508 | 0.490234 | 221.37 |
| 3 | 15 | 65 | 7 | down | 0.503906 | 0.016602 | 0.487305 | 244.09 |
| 4 | 9 | 89 | 4 | up | 0.473877 | 0.004639 | 0.469238 | 441.96 |
| 5 | 41 | 13 | 20 | up | 0.476807 | 0.007812 | 0.468994 | 340.92 |
| 6 | 39 | 11 | 19 | down | 0.465820 | 0.004639 | 0.461182 | 434.37 |
| 7 | 10 | 88 | 5 | up | 0.467285 | 0.007080 | 0.460205 | 351.28 |
| 8 | 3 | 109 | 1 | down | 0.463379 | 0.004395 | 0.458984 | 444.10 |
| 9 | 12 | 86 | 6 | down | 0.459717 | 0.000977 | 0.458740 | 939.96 |
| 10 | 17 | 67 | 8 | up | 0.467529 | 0.009033 | 0.458496 | 310.15 |

## Verdict

The readout-line diagnostic reproduces the existing readout-calibration outlier logic, but the final echo is far outside the readout-only model. The current readout_corrected route remains the baseline physics route; this diagnostic should be used to label readout and echo hotspots, not to claim corrected dynamics.
