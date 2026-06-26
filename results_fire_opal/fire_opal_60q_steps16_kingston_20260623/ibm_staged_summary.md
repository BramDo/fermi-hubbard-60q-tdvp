# IBM staged Fermi-Hubbard summary

- run directory: `results_fire_opal/fire_opal_60q_steps16_kingston_20260623`
- backend: `ibm_kingston`
- qubits/sites: 60/30
- steps/dt/time: 16/0.2/3.2
- circuit family: `native-fswap-cz`
- echo policy: `final`
- echo steps analyzed: [16]
- ZNE enabled/stage noise factors: False / [1]
- runtime DD: False (XY4, alap)
- runtime twirling: False (10, active-accum)
- headline charge profile: `readout_corrected`
- observable reference source: `None`
- initial Qiskit counts key: `101010101010101010101010101010101010101010101010101010101010`

## Quality controls

- layout score: None
- selected readout error mean/max: None / None
- selected CZ error mean/max: None / None
- main CZ/two-qubit-depth/depth after transpile: None / None / None
- echo CZ/two-qubit-depth/depth after transpile: None / None / None

## Readout and charge

- readout p01 mean/max: 0.0 / 0.0
- readout p10 mean/max: 0.0017079349513769713 / 0.024515812699190977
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
- symmetry postselection nominal kept/discard: 207 / 0.949462890625
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw | readout_corrected | symmetry_readout_corrected |
|---:|---:|---:|---:|
| 0 | 0.987549 | 0.996282 | 1.053171 |
| 1 | 0.958496 | 0.961470 | 1.022367 |
| 2 | 1.001221 | 1.003196 | 0.948715 |
| 3 | 0.970215 | 0.971200 | 0.947823 |
| 4 | 0.967285 | 0.967892 | 0.981287 |
| 5 | 1.000000 | 1.000476 | 0.913493 |
| 6 | 0.988525 | 0.989492 | 1.015493 |
| 7 | 1.015869 | 1.016476 | 1.048936 |
| 8 | 1.008789 | 1.010181 | 1.054638 |
| 9 | 0.998779 | 0.999246 | 1.073009 |
| 10 | 0.985107 | 0.987668 | 1.007544 |
| 11 | 0.982910 | 0.985460 | 1.051119 |
| 12 | 1.001221 | 1.001340 | 0.990467 |
| 13 | 0.982178 | 0.982666 | 1.044002 |
| 14 | 0.998291 | 0.999144 | 0.971851 |
| 15 | 0.968750 | 0.969350 | 0.971633 |
| 16 | 0.982422 | 0.982537 | 0.942140 |
| 17 | 0.991455 | 0.991574 | 1.058111 |
| 18 | 0.972656 | 0.973945 | 0.986839 |
| 19 | 0.989258 | 0.989381 | 1.019443 |
| 20 | 1.001465 | 1.004649 | 1.104934 |
| 21 | 0.958496 | 0.959078 | 0.986106 |
| 22 | 0.981689 | 0.982887 | 0.996374 |
| 23 | 0.992432 | 0.992791 | 0.947194 |
| 24 | 1.026611 | 1.026990 | 0.952045 |
| 25 | 0.970703 | 0.983283 | 0.969014 |
| 26 | 0.997803 | 0.997907 | 1.004938 |
| 27 | 0.990723 | 0.991209 | 1.019824 |
| 28 | 0.983643 | 0.983643 | 1.024155 |
| 29 | 0.979004 | 0.983697 | 0.946584 |

## Multi-Observable Analysis

This section reuses the same 60-qubit hardware counts; no extra hardware time is used for these derived diagnostics.

Additional diagonal observables in this summary:

- charge density
- spin density
- double occupancy
- nearest-neighbor charge correlations
- nearest-neighbor spin correlations
- total charge / total spin
- multi-observable route score per mitigation profile

Derived artifacts:

- observable suite CSV: `results_fire_opal/fire_opal_60q_steps16_kingston_20260623/ibm_staged_observable_suite.csv`
- route scores CSV: `results_fire_opal/fire_opal_60q_steps16_kingston_20260623/ibm_staged_observable_route_scores.csv`
- observable suite plot: `results_fire_opal/fire_opal_60q_steps16_kingston_20260623/ibm_staged_observable_suite.png`
- updated summary: `results_fire_opal/fire_opal_60q_steps16_kingston_20260623/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `None`, score None
- recommended route: `None`, score None
- RMSE reference available: False
- symmetry postselection discard: 94.9%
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

No readout/step-0 outliers were flagged.

## Echo depths

| echo steps | ZNE factor | exact return | return / step-0 | sector survival | mean Hamming/qubit | CZ | twoq depth |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 1 | 0.000000 +- 0.000000 | None | 0.035400 | 0.463041 | None | None |

## Warnings

- No echo_step=0 was available, so exact return is not SPAM-normalized.
- The native-fswap-cz circuit family uses a fermionic onsite fSWAP network with explicit final mode-order bookkeeping. For even step counts the final order equals the initial order; for odd step counts onsite spin modes are swapped in each site pair.
- native-fswap-cz uses the physical fSWAP/hopping builder; local observables still need hardware-noise validation.
- Echo circuit metadata is missing for at least one PUB; logical forward/inverse depth is not claimed for that legacy result.
- This is a local-observable hardware diagnostic, not a validation of physical Hubbard dynamics or quantum advantage.
- No noiseless exact reference was generated because this stage has 60 qubits; RMSE route ranking is unavailable until a tensor-network or smaller exact reference is supplied.
- Exact return is raw and includes SPAM/readout; it is retained as an echo diagnostic, not the headline physics metric.
- Decay recovery was not available because no matching final-depth echo local-Z data was found.
- No charge-density ZNE profile is available because this stage has only the nominal noise factor.
- Symmetry postselection discards 0.949 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
