# Frontier Readout Diagnostic

Diagnostic-only: this uses the factorized readout detector line, not a full QEC DEM.

## Current Baseline

- stage dir: `data/hardware/baseline_dd_twirling`
- current best profile: `readout_corrected`
- current readout-corrected score: 0.018934904302692204
- current readout-corrected charge RMSE: 0.014712497098133846
- current sector+readout charge RMSE: 0.04045261449449673
- current bad-qubit avoid list: [54, 72]

## Readout Calibration

- shots all-0 / all-1: 4096 / 4096
- p01 mean/max: 0.010697428385416667 / 0.046630859375
- p10 mean/max: 0.01434326171875 / 0.0791015625
- frontier readout avoid list: [54, 72]
- overlap with current avoid list: [54, 72]

## Echo Readout Model

- echo shots: 4096
- observed exact return: 0.0
- readout-only exact return prediction: 0.40801450722300764
- observed mean Hamming per qubit: 0.4330810546875
- readout-only expected Hamming per qubit: 0.0147216796875
- negative log evidence per shot: 118.90247167415659

## Top Echo Excess Rows

| rank | cbit | physical | site | spin | obs flip | readout exp | excess | z |
|---:|---:|---:|---:|---|---:|---:|---:|---:|
| 1 | 48 | 69 | 24 | down | 0.480713 | 0.006348 | 0.474365 | 382.27 |
| 2 | 27 | 18 | 13 | down | 0.484619 | 0.012939 | 0.471680 | 267.11 |
| 3 | 46 | 71 | 23 | up | 0.461670 | 0.005371 | 0.456299 | 399.55 |
| 4 | 52 | 91 | 26 | down | 0.462158 | 0.006836 | 0.455322 | 353.66 |
| 5 | 47 | 70 | 23 | down | 0.483398 | 0.029541 | 0.453857 | 171.55 |
| 6 | 25 | 30 | 12 | up | 0.465332 | 0.012207 | 0.453125 | 264.09 |
| 7 | 26 | 31 | 13 | up | 0.491943 | 0.039551 | 0.452393 | 148.55 |
| 8 | 56 | 109 | 28 | down | 0.456055 | 0.003906 | 0.452148 | 463.91 |
| 9 | 44 | 73 | 22 | down | 0.464355 | 0.012939 | 0.451416 | 255.64 |
| 10 | 53 | 98 | 26 | up | 0.460205 | 0.009277 | 0.450928 | 301.02 |

## Verdict

The readout-line diagnostic reproduces the existing readout-calibration outlier logic, but the final echo is far outside the readout-only model. The current readout_corrected route remains the baseline physics route; this diagnostic should be used to label readout and echo hotspots, not to claim corrected dynamics.
