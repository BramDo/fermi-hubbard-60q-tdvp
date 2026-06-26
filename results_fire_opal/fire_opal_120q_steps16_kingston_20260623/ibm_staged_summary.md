# IBM staged Fermi-Hubbard summary

- run directory: `results_fire_opal/fire_opal_120q_steps16_kingston_20260623`
- backend: `ibm_kingston`
- qubits/sites: 120/60
- steps/dt/time: 16/0.2/3.2
- circuit family: `native-fswap-cz`
- echo policy: `final`
- echo steps analyzed: [16]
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

- readout p01 mean/max: 0.00010986328125 / 0.01025390625
- readout p10 mean/max: 0.0034876289601022555 / 0.25828540125992877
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
- symmetry postselection nominal kept/discard: 64 / 0.984375
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw | readout_corrected | symmetry_readout_corrected |
|---:|---:|---:|---:|
| 0 | 1.021729 | 1.022055 | 1.125368 |
| 1 | 1.039551 | 1.040543 | 0.954025 |
| 2 | 1.030762 | 1.030876 | 1.078271 |
| 3 | 1.086914 | 1.087381 | 1.188027 |
| 4 | 1.011963 | 1.012098 | 1.031374 |
| 5 | 1.008545 | 1.009668 | 1.001149 |
| 6 | 1.018555 | 1.196008 | 1.132920 |
| 7 | 0.973145 | 0.973291 | 0.922012 |
| 8 | 1.011719 | 1.007864 | 1.043026 |
| 9 | 0.937256 | 0.985560 | 1.141712 |
| 10 | 0.984375 | 0.984649 | 1.094067 |
| 11 | 0.952881 | 0.953268 | 1.047402 |
| 12 | 0.954834 | 0.955514 | 1.078789 |
| 13 | 0.980469 | 0.980737 | 0.984645 |
| 14 | 0.965576 | 0.966252 | 1.000664 |
| 15 | 0.939209 | 0.940691 | 1.017191 |
| 16 | 0.968506 | 0.968641 | 0.921995 |
| 17 | 0.946045 | 0.946963 | 1.079179 |
| 18 | 0.982178 | 0.982850 | 0.969435 |
| 19 | 0.973877 | 0.973877 | 1.046875 |
| 20 | 0.991943 | 0.991943 | 1.031250 |
| 21 | 0.994141 | 0.994266 | 1.015758 |
| 22 | 0.972656 | 0.972923 | 0.859610 |
| 23 | 0.942139 | 0.942954 | 0.969496 |
| 24 | 0.980469 | 0.980603 | 0.812624 |
| 25 | 0.961426 | 0.961819 | 1.016040 |
| 26 | 0.960205 | 0.960339 | 1.000150 |
| 27 | 0.947021 | 0.947413 | 0.875377 |
| 28 | 0.956299 | 0.956299 | 0.937500 |
| 29 | 0.973145 | 0.973549 | 1.000420 |
| 30 | 0.962158 | 0.962427 | 1.047166 |
| 31 | 0.963623 | 0.963758 | 1.031396 |
| 32 | 0.952393 | 0.952786 | 0.984773 |
| 33 | 0.984375 | 0.984375 | 0.875000 |
| 34 | 0.951172 | 0.951172 | 0.812500 |
| 35 | 0.956055 | 0.956317 | 0.859610 |
| 36 | 0.959229 | 0.960300 | 0.985648 |
| 37 | 0.954346 | 0.955159 | 1.094787 |
| 38 | 0.983887 | 0.983887 | 0.984375 |
| 39 | 0.982910 | 0.983187 | 1.015916 |
| 40 | 0.973389 | 0.973517 | 0.953241 |
| 41 | 0.995117 | 0.995117 | 0.984375 |
| 42 | 0.994385 | 0.994939 | 1.156892 |
| 43 | 1.002197 | 1.002477 | 1.172175 |
| 44 | 0.955322 | 0.957307 | 0.955081 |
| 45 | 0.999512 | 1.001759 | 0.908003 |
| 46 | 0.987793 | 0.987926 | 1.062646 |
| 47 | 0.997314 | 0.997588 | 1.031533 |
| 48 | 0.970947 | 0.971365 | 1.016049 |
| 49 | 0.946777 | 0.947415 | 0.953776 |
| 50 | 1.004639 | 1.004773 | 1.140788 |
| 51 | 1.012695 | 1.013109 | 0.828446 |
| 52 | 1.010742 | 1.011159 | 0.984769 |
| 53 | 0.982422 | 0.982422 | 1.046875 |
| 54 | 0.975586 | 0.975715 | 0.984491 |
| 55 | 0.976562 | 0.981872 | 0.910468 |
| 56 | 0.956787 | 0.957160 | 1.078545 |
| 57 | 0.988281 | 0.989647 | 0.892042 |
| 58 | 0.996826 | 0.996972 | 0.984516 |
| 59 | 1.020508 | 1.020949 | 1.156738 |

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

- observable suite CSV: `results_fire_opal/fire_opal_120q_steps16_kingston_20260623/ibm_staged_observable_suite.csv`
- route scores CSV: `results_fire_opal/fire_opal_120q_steps16_kingston_20260623/ibm_staged_observable_route_scores.csv`
- observable suite plot: `results_fire_opal/fire_opal_120q_steps16_kingston_20260623/ibm_staged_observable_suite.png`
- updated summary: `results_fire_opal/fire_opal_120q_steps16_kingston_20260623/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `None`, score None
- recommended route: `None`, score None
- RMSE reference available: False
- symmetry postselection discard: 98.4%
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
| 12 | None | 6 | down | 0.000000 | 0.258285 | None | high_p10;near_singular_readout |
| 19 | None | 9 | down | 0.000000 | 0.096412 | None | high_p10 |

## Echo depths

| echo steps | ZNE factor | exact return | return / step-0 | sector survival | mean Hamming/qubit | CZ | twoq depth |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 1 | 0.000000 +- 0.000000 | None | 0.011963 | 0.482375 | None | None |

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
- Symmetry postselection discards 0.984 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
