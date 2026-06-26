# IBM staged Fermi-Hubbard summary

- run directory: `results_fire_opal/fire_opal_120q_steps4_sparse_site46_kingston_20260626`
- backend: `ibm_kingston`
- qubits/sites: 120/60
- steps/dt/time: 4/0.2/0.8
- circuit family: `native-fswap-cz`
- echo policy: `none`
- echo steps analyzed: []
- ZNE enabled/stage noise factors: False / [1]
- runtime DD: False (XY4, alap)
- runtime twirling: False (10, active-accum)
- headline charge profile: `raw`
- observable reference source: `None`
- initial Qiskit counts key: `101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010`

## Quality controls

- layout score: None
- selected readout error mean/max: None / None
- selected CZ error mean/max: None / None
- main CZ/two-qubit-depth/depth after transpile: None / None / None
- echo CZ/two-qubit-depth/depth after transpile: None / None / None

## Readout and charge

- readout p01 mean/max: None / None
- readout p10 mean/max: None / None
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
- symmetry postselection nominal kept/discard: 123 / 0.969970703125
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw |
|---:|---:|
| 0 | 0.981934 |
| 1 | 1.024658 |
| 2 | 1.039307 |
| 3 | 1.100342 |
| 4 | 0.985352 |
| 5 | 1.050049 |
| 6 | 1.000244 |
| 7 | 0.997314 |
| 8 | 0.963623 |
| 9 | 0.958496 |
| 10 | 1.008789 |
| 11 | 0.960938 |
| 12 | 0.986084 |
| 13 | 1.017090 |
| 14 | 1.015137 |
| 15 | 0.974609 |
| 16 | 0.980225 |
| 17 | 0.968750 |
| 18 | 0.976318 |
| 19 | 0.981934 |
| 20 | 1.002930 |
| 21 | 0.990234 |
| 22 | 0.993652 |
| 23 | 0.980713 |
| 24 | 0.995361 |
| 25 | 0.982178 |
| 26 | 0.982422 |
| 27 | 0.960205 |
| 28 | 0.992432 |
| 29 | 1.004150 |
| 30 | 1.009766 |
| 31 | 0.990234 |
| 32 | 0.992188 |
| 33 | 0.973145 |
| 34 | 0.983154 |
| 35 | 1.011719 |
| 36 | 0.995850 |
| 37 | 0.998535 |
| 38 | 0.994873 |
| 39 | 1.000977 |
| 40 | 0.980469 |
| 41 | 1.012207 |
| 42 | 0.992432 |
| 43 | 0.953613 |
| 44 | 0.978760 |
| 45 | 0.990723 |
| 46 | 0.996094 |
| 47 | 1.005127 |
| 48 | 0.990479 |
| 49 | 0.933838 |
| 50 | 0.988037 |
| 51 | 1.005859 |
| 52 | 0.998047 |
| 53 | 0.984619 |
| 54 | 0.998535 |
| 55 | 0.964355 |
| 56 | 0.995605 |
| 57 | 1.010254 |
| 58 | 1.010010 |
| 59 | 0.991943 |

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

- observable suite CSV: `results_fire_opal/fire_opal_120q_steps4_sparse_site46_kingston_20260626/ibm_staged_observable_suite.csv`
- route scores CSV: `results_fire_opal/fire_opal_120q_steps4_sparse_site46_kingston_20260626/ibm_staged_observable_route_scores.csv`
- observable suite plot: `results_fire_opal/fire_opal_120q_steps4_sparse_site46_kingston_20260626/ibm_staged_observable_suite.png`
- updated summary: `results_fire_opal/fire_opal_120q_steps4_sparse_site46_kingston_20260626/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `None`, score None
- recommended route: `None`, score None
- RMSE reference available: False
- symmetry postselection discard: 97.0%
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
| symmetry_raw | None | None | None | None | None | None | None | None |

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
- Symmetry postselection discards 0.970 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
