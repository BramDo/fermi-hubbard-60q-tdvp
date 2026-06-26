# IBM staged Fermi-Hubbard summary

- run directory: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623`
- backend: `ibm_kingston`
- qubits/sites: 120/60
- steps/dt/time: 8/0.2/1.6
- circuit family: `native-fswap-cz`
- echo policy: `final`
- echo steps analyzed: [8]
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

- readout p01 mean/max: 2.6448567708333334e-05 / 0.003173828125
- readout p10 mean/max: 0.0024186215675577375 / 0.107746863066012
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
- symmetry postselection nominal kept/discard: 110 / 0.97314453125
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw | readout_corrected | symmetry_readout_corrected |
|---:|---:|---:|---:|
| 0 | 1.013916 | 1.014349 | 1.018626 |
| 1 | 1.023682 | 1.024036 | 0.982136 |
| 2 | 0.978760 | 0.979415 | 0.964279 |
| 3 | 1.150391 | 1.151019 | 1.255230 |
| 4 | 1.016846 | 1.034085 | 1.100541 |
| 5 | 1.047363 | 1.048359 | 1.000879 |
| 6 | 1.029785 | 1.089720 | 1.169305 |
| 7 | 0.962402 | 0.962402 | 1.081818 |
| 8 | 0.959961 | 0.960669 | 0.991744 |
| 9 | 0.912109 | 0.948908 | 0.951899 |
| 10 | 1.017334 | 1.017753 | 1.127742 |
| 11 | 0.987793 | 0.988054 | 0.963889 |
| 12 | 0.722412 | 0.722612 | 0.727489 |
| 13 | 0.986816 | 0.987086 | 0.963899 |
| 14 | 0.989746 | 0.990157 | 1.082265 |
| 15 | 0.906738 | 0.907821 | 0.955798 |
| 16 | 0.937012 | 0.937131 | 0.991041 |
| 17 | 0.939453 | 0.939709 | 1.018460 |
| 18 | 0.989746 | 0.991094 | 0.992128 |
| 19 | 0.963135 | 0.963660 | 0.982354 |
| 20 | 0.984619 | 0.984619 | 0.890909 |
| 21 | 0.995850 | 0.996530 | 0.973392 |
| 22 | 0.984863 | 0.985712 | 0.955365 |
| 23 | 0.974854 | 0.985364 | 0.945928 |
| 24 | 1.009766 | 1.009903 | 1.072866 |
| 25 | 0.979248 | 0.979644 | 1.036743 |
| 26 | 0.970459 | 0.970989 | 0.991450 |
| 27 | 0.982178 | 0.982446 | 1.063927 |
| 28 | 0.958252 | 0.958383 | 1.027427 |
| 29 | 0.968018 | 0.968284 | 0.982051 |
| 30 | 1.000732 | 1.000867 | 1.136517 |
| 31 | 0.973389 | 0.973529 | 1.054692 |
| 32 | 0.953857 | 0.953985 | 0.881937 |
| 33 | 0.997559 | 0.997695 | 1.009227 |
| 34 | 0.959229 | 0.959619 | 0.891244 |
| 35 | 0.969482 | 0.970024 | 0.982379 |
| 36 | 0.985107 | 0.985914 | 1.064456 |
| 37 | 0.975342 | 0.975864 | 0.964128 |
| 38 | 0.986572 | 0.986972 | 1.045861 |
| 39 | 0.980713 | 0.980713 | 0.945455 |
| 40 | 0.974121 | 0.974375 | 1.000253 |
| 41 | 0.981934 | 0.982209 | 1.045762 |
| 42 | 1.011475 | 1.011610 | 1.027407 |
| 43 | 0.999268 | 0.999405 | 0.963770 |
| 44 | 0.942139 | 0.943426 | 0.992255 |
| 45 | 0.984619 | 0.985163 | 1.046011 |
| 46 | 0.980469 | 0.980874 | 0.900350 |
| 47 | 0.992432 | 0.992991 | 1.127898 |
| 48 | 1.001465 | 1.001873 | 0.973132 |
| 49 | 0.937988 | 0.938348 | 0.891252 |
| 50 | 1.002197 | 1.002465 | 1.054823 |
| 51 | 0.982910 | 0.984381 | 0.919519 |
| 52 | 1.015625 | 1.015902 | 1.136674 |
| 53 | 0.982666 | 0.983070 | 1.064016 |
| 54 | 0.990234 | 0.990505 | 1.082113 |
| 55 | 0.964844 | 0.967965 | 0.921177 |
| 56 | 0.973389 | 0.973782 | 0.854893 |
| 57 | 0.987061 | 0.987061 | 1.018182 |
| 58 | 0.998047 | 0.998151 | 0.963723 |
| 59 | 0.978027 | 0.978294 | 0.936619 |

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

- observable suite CSV: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623/ibm_staged_observable_suite.csv`
- route scores CSV: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623/ibm_staged_observable_route_scores.csv`
- observable suite plot: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623/ibm_staged_observable_suite.png`
- updated summary: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `None`, score None
- recommended route: `None`, score None
- RMSE reference available: False
- symmetry postselection discard: 97.3%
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
| 12 | None | 6 | down | 0.000000 | 0.107747 | None | high_p10 |
| 19 | None | 9 | down | 0.000000 | 0.071468 | None | high_p10 |

## Echo depths

| echo steps | ZNE factor | exact return | return / step-0 | sector survival | mean Hamming/qubit | CZ | twoq depth |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 1 | 0.000000 +- 0.000000 | None | 0.015869 | 0.346519 | None | None |

## Warnings

- No echo_step=0 was available, so exact return is not SPAM-normalized.
- The native-fswap-cz circuit family uses a fermionic onsite fSWAP network with explicit final mode-order bookkeeping. For even step counts the final order equals the initial order; for odd step counts onsite spin modes are swapped in each site pair.
- native-fswap-cz uses the physical fSWAP/hopping builder; local observables still need hardware-noise validation.
- Echo circuit metadata is missing for at least one PUB; logical forward/inverse depth is not claimed for that legacy result.
- This is a local-observable hardware diagnostic, not a validation of physical Hubbard dynamics or quantum advantage.
- No noiseless exact reference was generated because this stage has 120 qubits; RMSE route ranking is unavailable until a tensor-network or smaller exact reference is supplied.
- Exact return is raw and includes SPAM/readout; it is retained as an echo diagnostic, not the headline physics metric.
- Decay recovery was not available because no matching final-depth echo local-Z data was found.
- No charge-density ZNE profile is available because this stage has only the nominal noise factor.
- Symmetry postselection discards 0.973 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
