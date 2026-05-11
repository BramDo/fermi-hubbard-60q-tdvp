# IBM staged Fermi-Hubbard summary

- run directory: `data/hardware/ablation_none`
- backend: `ibm_kingston`
- qubits/sites: 60/30
- steps/dt/time: 8/0.2/1.6
- circuit family: `native-fswap-cz`
- echo policy: `final`
- echo steps analyzed: [8]
- ZNE enabled/stage noise factors: False / [1]
- runtime DD: False (XY4, alap)
- runtime twirling: False (8, active-accum)
- headline charge profile: `readout_corrected`
- observable reference source: `data/reference/itensormps_tdvp_chi64/itensormps_tdvp_observables.json`
- initial Qiskit counts key: `101010101010101010101010101010101010101010101010101010101010`

## Quality controls

- layout score: 0.9468617665886442
- selected readout error mean/max: 0.011899820963541667 / 0.0599365234375
- selected CZ error mean/max: 0.0021568252986149928 / 0.007015083931649374
- main CZ/two-qubit-depth/depth after transpile: 2368 / 80 / 353
- echo CZ/two-qubit-depth/depth after transpile: 4256 / 144 / 689

## Readout and charge

- readout p01 mean/max: 0.013822428385416667 / 0.119384765625
- readout p10 mean/max: 0.013057454427083334 / 0.051025390625
- charge RMSE raw vs noiseless: 0.060834762173249145
- charge RMSE readout-corrected vs noiseless: 0.06428482872200648
- charge RMSE sector+readout vs noiseless: 0.05045563746035071
- charge RMSE ZNE+readout vs noiseless: None
- charge RMSE ZNE+sector+readout vs noiseless: None
- charge RMSE readout + decay recovery vs noiseless: 0.12540298267262484
- charge RMSE headline vs noiseless: 0.06428482872200648
- best numerical multi-observable route: raw / score 0.036618896219918394
- recommended multi-observable route: raw / score 0.036618896219918394
- suggested bad-qubit avoid list: [31, 35, 55]
- local-Z decay damping min/median/max: (-0.0926294820717129, 0.041458093311880745, 0.3816472916151373)
- symmetry postselection nominal kept/discard: 131 / 0.968017578125
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw | readout_corrected | symmetry_readout_corrected | readout_and_decay_recovered |
|---:|---:|---:|---:|---:|
| 0 | 0.941406 | 0.949604 | 0.931580 | 0.923456 |
| 1 | 0.957275 | 0.959468 | 1.002298 | 0.908391 |
| 2 | 0.944092 | 0.931444 | 1.012715 | 0.873313 |
| 3 | 0.958984 | 0.962544 | 1.034977 | 0.919304 |
| 4 | 0.949707 | 0.952970 | 1.057870 | 0.907022 |
| 5 | 0.904297 | 0.914094 | 0.988205 | 0.831285 |
| 6 | 0.905518 | 0.909636 | 0.996710 | 0.819333 |
| 7 | 0.940674 | 0.944812 | 1.043511 | 0.891027 |
| 8 | 0.914307 | 0.919172 | 1.075858 | 0.830088 |
| 9 | 0.932617 | 0.933111 | 0.985830 | 0.865488 |
| 10 | 0.961426 | 0.965732 | 1.012470 | 0.934009 |
| 11 | 0.951904 | 0.953947 | 1.048941 | 0.911944 |
| 12 | 0.945068 | 0.942974 | 0.905425 | 0.889632 |
| 13 | 0.958008 | 0.960243 | 1.049294 | 0.920882 |
| 14 | 0.956055 | 0.950950 | 1.026494 | 0.903548 |
| 15 | 0.956543 | 0.952692 | 1.012449 | 0.911676 |
| 16 | 0.960449 | 0.959956 | 0.961369 | 0.924060 |
| 17 | 0.927246 | 0.936002 | 1.002077 | 0.876354 |
| 18 | 0.916992 | 0.875562 | 0.925726 | 0.753737 |
| 19 | 0.947266 | 0.949350 | 1.033722 | 0.901127 |
| 20 | 0.957031 | 0.945194 | 1.093262 | 0.889343 |
| 21 | 0.941162 | 0.930644 | 1.049741 | 0.861786 |
| 22 | 0.940186 | 0.916363 | 1.038927 | 0.834483 |
| 23 | 0.937744 | 0.918434 | 0.984141 | 0.836569 |
| 24 | 0.916260 | 0.919051 | 0.926914 | 0.842887 |
| 25 | 0.938232 | 0.935000 | 0.926825 | 0.881463 |
| 26 | 0.968506 | 0.967483 | 1.030550 | 0.943141 |
| 27 | 0.947510 | 0.946783 | 0.921255 | 0.918902 |
| 28 | 0.929443 | 0.926168 | 0.951440 | 0.839089 |
| 29 | 0.939209 | 0.938528 | 0.946197 | 0.914244 |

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

- observable suite CSV: `data/hardware/ablation_none/ibm_staged_observable_suite.csv`
- route scores CSV: `data/hardware/ablation_none/ibm_staged_observable_route_scores.csv`
- observable suite plot: `data/hardware/ablation_none/ibm_staged_observable_suite.png`
- updated summary: `data/hardware/ablation_none/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `raw`, score 0.036618896219918394
- recommended route: `raw`, score 0.036618896219918394
- RMSE reference available: True
- symmetry postselection discard: 96.8%
- symmetry profile status: diagnostic-only
- ZNE improves charge RMSE versus readout-corrected: False
- echo-local-Z decay recovery improves charge RMSE versus readout-corrected: False

Interpretation: the robust noise strategy is to compare mitigation routes per observable, not to blindly stack every mitigation method. Symmetry-filtered profiles are useful diagnostics when the discard rate is high, while the recommended route excludes them from the headline in that case.

## Observable Route Ranking

Ranking uses spin-orbital occupation RMSE, charge density, spin density, double occupancy, nearest-neighbor charge/spin correlations, total charge, and total spin against the available reference.
Profiles using symmetry postselection are diagnostic-only when the discard rate is above 50%.

| profile | score | occupation RMSE | charge RMSE | spin RMSE | double RMSE | total charge err | total spin err | vacancy charge |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| raw | 0.036618896219918394 | 0.03678480771698556 | 0.060834762173249145 | 0.04137172979737033 | 0.019263744298571858 | -1.7548828125000036 | -0.0888671875 | None |
| symmetry_raw | 0.03672389742403302 | 0.04520496108945713 | 0.04943202450944097 | 0.07569959696917387 | 0.05000680197612603 | -3.552713678800501e-15 | 2.7755575615628914e-16 | None |
| symmetry_readout_corrected | 0.03717191423029189 | 0.04508200396776333 | 0.05045563746035071 | 0.07472467447548611 | 0.04981208463063857 | -0.023225410341336072 | -0.06548713508404358 | None |
| readout_corrected | 0.03785132261761427 | 0.03787553703603141 | 0.06428482872200648 | 0.04007101220649961 | 0.01779070164758403 | -1.8320880442250527 | -0.18048763858186978 | None |

## Bad-Qubit Diagnostic

- suggested physical avoid list: `31,35,55`
- p01 threshold: 0.05
- p10 threshold: 0.05
- step-0 flip threshold: 0.05

| cbit | physical | site | spin | p01 | p10 | step0 flip | flags |
|---:|---:|---:|---|---:|---:|---:|---|
| 37 | 31 | 18 | up | 0.119385 | 0.051025 | None | high_p01;high_p10 |
| 45 | 35 | 22 | up | 0.073486 | 0.040283 | None | high_p01 |
| 51 | 55 | 25 | down | 0.054688 | 0.028320 | None | high_p01 |

## Echo depths

| echo steps | ZNE factor | exact return | return / step-0 | sector survival | mean Hamming/qubit | CZ | twoq depth |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 1 | 0.000000 +- 0.000000 | None | 0.019043 | 0.470744 | 4256 | 144 |

## Warnings

- No echo_step=0 was available, so exact return is not SPAM-normalized.
- The native-fswap-cz circuit family uses a fermionic onsite fSWAP network with explicit final mode-order bookkeeping. For even step counts the final order equals the initial order; for odd step counts onsite spin modes are swapped in each site pair.
- native-fswap-cz uses the physical fSWAP/hopping builder; local observables still need hardware-noise validation.
- Exact return is raw and includes SPAM/readout; it is retained as an echo diagnostic, not the headline physics metric.
- Echo-local-Z decay recovery worsened RMSE against the available noiseless reference; it is kept as a diagnostic, not selected blindly.
- No charge-density ZNE profile is available because this stage has only the nominal noise factor.
- Symmetry postselection discards 0.968 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
