# IBM staged Fermi-Hubbard summary

- run directory: `results_fire_opal/fire_opal_120q_steps30_kingston_20260623`
- backend: `ibm_kingston`
- qubits/sites: 120/60
- steps/dt/time: 30/0.2/6
- circuit family: `native-fswap-cz`
- echo policy: `final`
- echo steps analyzed: []
- ZNE enabled/stage noise factors: False / [1]
- runtime DD: False (XY4, alap)
- runtime twirling: False (10, active-accum)
- headline charge profile: `readout_corrected`
- observable reference source: `None`
- initial Qiskit counts key: `101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010`

## Quality controls

- layout score: None
- selected readout error mean/max: None / None
- selected CZ error mean/max: None / None
- main CZ/two-qubit-depth/depth after transpile: None / None / None
- echo CZ/two-qubit-depth/depth after transpile: None / None / None

## Readout and charge

- readout p01 mean/max: 0.0011599511599511597 / 0.11355311355311355
- readout p10 mean/max: 0.004270749395648671 / 0.3569701853344077
- charge RMSE raw vs noiseless: None
- charge RMSE readout-corrected vs noiseless: None
- charge RMSE sector+readout vs noiseless: None
- charge RMSE ZNE+readout vs noiseless: None
- charge RMSE ZNE+sector+readout vs noiseless: None
- charge RMSE readout + decay recovery vs noiseless: None
- charge RMSE headline vs noiseless: None
- best numerical multi-observable route: None / score None
- recommended multi-observable route: None / score None
- suggested bad-qubit avoid list: []
- local-Z decay damping min/median/max: None
- symmetry postselection nominal kept/discard: 44 / 0.9892578125
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw | readout_corrected | symmetry_readout_corrected |
|---:|---:|---:|---:|
| 0 | 1.026367 | 1.027137 | 1.137244 |
| 1 | 1.008301 | 1.010091 | 1.002033 |
| 2 | 1.040527 | 1.045755 | 1.052099 |
| 3 | 1.130615 | 1.131431 | 1.205371 |
| 4 | 1.007568 | 1.007974 | 1.023112 |
| 5 | 1.001221 | 1.001889 | 0.796053 |
| 6 | 0.997070 | 1.269354 | 1.277703 |
| 7 | 1.015381 | 1.015666 | 0.977517 |
| 8 | 1.040039 | 1.032969 | 1.060712 |
| 9 | 0.985840 | 1.026847 | 1.045609 |
| 10 | 0.980713 | 0.981108 | 1.023149 |
| 11 | 0.977295 | 0.977295 | 1.022727 |
| 12 | 0.978027 | 0.978156 | 0.931959 |
| 13 | 0.998779 | 0.934739 | 0.813702 |
| 14 | 0.975830 | 0.976354 | 0.955059 |
| 15 | 0.921875 | 0.923079 | 0.910351 |
| 16 | 0.972900 | 0.973026 | 1.136498 |
| 17 | 0.961914 | 0.961789 | 1.181836 |
| 18 | 0.973389 | 0.974597 | 0.933085 |
| 19 | 0.963135 | 0.963135 | 1.000000 |
| 20 | 0.978516 | 0.978516 | 0.863636 |
| 21 | 1.008057 | 1.008333 | 0.977505 |
| 22 | 0.962158 | 0.962158 | 0.818182 |
| 23 | 0.961182 | 0.964522 | 0.935461 |
| 24 | 0.972900 | 0.973173 | 0.977541 |
| 25 | 0.975830 | 0.976092 | 1.068469 |
| 26 | 0.966553 | 0.966679 | 1.227450 |
| 27 | 0.964111 | 0.965039 | 0.887074 |
| 28 | 0.965332 | 0.965851 | 1.091495 |
| 29 | 0.990723 | 0.990993 | 0.977541 |
| 30 | 0.975098 | 0.975490 | 1.114058 |
| 31 | 0.965088 | 0.964835 | 0.954174 |
| 32 | 0.959229 | 0.959612 | 0.795772 |
| 33 | 0.985107 | 0.985107 | 1.181818 |
| 34 | 0.980469 | 0.980469 | 0.909091 |
| 35 | 0.976318 | 0.976318 | 1.045455 |
| 36 | 0.993652 | 0.995116 | 1.160657 |
| 37 | 0.977295 | 0.977451 | 1.273227 |
| 38 | 0.965576 | 0.965706 | 0.931959 |
| 39 | 0.970459 | 0.970459 | 0.818182 |
| 40 | 0.993408 | 0.993542 | 1.181971 |
| 41 | 0.980225 | 0.980355 | 1.091074 |
| 42 | 0.990723 | 0.990723 | 0.909091 |
| 43 | 0.992676 | 0.993876 | 1.001125 |
| 44 | 0.987061 | 0.988523 | 1.046941 |
| 45 | 1.007324 | 1.008008 | 1.023277 |
| 46 | 1.019287 | 1.019835 | 1.023277 |
| 47 | 0.983887 | 0.984409 | 1.068768 |
| 48 | 0.975830 | 0.976225 | 1.091355 |
| 49 | 0.923828 | 0.924300 | 0.886767 |
| 50 | 0.982178 | 0.983355 | 1.069411 |
| 51 | 0.991699 | 0.993035 | 0.887588 |
| 52 | 1.019531 | 1.019531 | 1.090909 |
| 53 | 0.974365 | 0.974502 | 0.954692 |
| 54 | 0.977539 | 0.977539 | 0.886364 |
| 55 | 0.975586 | 0.978841 | 0.912335 |
| 56 | 0.989502 | 0.989639 | 1.000147 |
| 57 | 1.004395 | 1.004925 | 0.795864 |
| 58 | 0.981934 | 0.982445 | 0.864052 |
| 59 | 1.029297 | 1.029210 | 0.999838 |

## Multi-Observable Analysis

This section reuses the same 120-qubit hardware counts; no extra hardware time is used for these derived diagnostics.

Additional diagonal observables in this summary:

- charge density
- spin density
- double occupancy
- nearest-neighbor charge correlations
- nearest-neighbor spin correlations
- total charge / total spin
- multi-observable route score per mitigation profile

Derived artifacts:

- observable suite CSV: `results_fire_opal/fire_opal_120q_steps30_kingston_20260623/ibm_staged_observable_suite.csv`
- route scores CSV: `results_fire_opal/fire_opal_120q_steps30_kingston_20260623/ibm_staged_observable_route_scores.csv`
- observable suite plot: `results_fire_opal/fire_opal_120q_steps30_kingston_20260623/ibm_staged_observable_suite.png`
- updated summary: `results_fire_opal/fire_opal_120q_steps30_kingston_20260623/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `None`, score None
- recommended route: `None`, score None
- RMSE reference available: False
- symmetry postselection discard: 98.9%
- symmetry profile status: diagnostic-only
- ZNE improves charge RMSE versus readout-corrected: False
- echo-local-Z decay recovery improves charge RMSE versus readout-corrected: False

Interpretation: the robust noise strategy is to compare mitigation routes per observable, not to blindly stack every mitigation method. Symmetry-filtered profiles are useful diagnostics when the discard rate is high, while the recommended route excludes them from the headline in that case.

## Observable Route Ranking

Ranking uses spin-orbital occupation RMSE, charge density, spin density, double occupancy, nearest-neighbor charge/spin correlations, total charge, and total spin against the available reference.
Profiles using symmetry postselection are diagnostic-only when the discard rate is above 50%.

| profile | score | occupation RMSE | charge RMSE | spin RMSE | double RMSE | total charge err | total spin err | vacancy charge |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| raw | None | None | None | None | None | None | None | None |
| readout_corrected | None | None | None | None | None | None | None | None |
| symmetry_raw | None | None | None | None | None | None | None | None |
| symmetry_readout_corrected | None | None | None | None | None | None | None | None |

## Bad-Qubit Diagnostic

- suggested physical avoid list: ``
- p01 threshold: 0.05
- p10 threshold: 0.05
- step-0 flip threshold: 0.05

| cbit | physical | site | spin | p01 | p10 | step0 flip | flags |
|---:|---:|---:|---|---:|---:|---:|---|
| 12 | None | 6 | down | 0.000000 | 0.356970 | None | high_p10;near_singular_readout |
| 19 | None | 9 | down | 0.000000 | 0.081117 | None | high_p10 |
| 27 | None | 13 | down | 0.113553 | 0.000000 | None | high_p01 |

## Echo depths

No echo circuits were available in this stage.

## Warnings

- No echo_step=0 was available, so exact return is not SPAM-normalized.
- The native-fswap-cz circuit family uses a fermionic onsite fSWAP network with explicit final mode-order bookkeeping. For even step counts the final order equals the initial order; for odd step counts onsite spin modes are swapped in each site pair.
- native-fswap-cz uses the physical fSWAP/hopping builder; local observables still need hardware-noise validation.
- No noiseless exact reference was generated because this stage has 120 qubits; RMSE route ranking is unavailable until a tensor-network or smaller exact reference is supplied.
- Exact return is raw and includes SPAM/readout; it is retained as an echo diagnostic, not the headline physics metric.
- Decay recovery was not available because no matching final-depth echo local-Z data was found.
- No charge-density ZNE profile is available because this stage has only the nominal noise factor.
- Symmetry postselection discards 0.989 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
