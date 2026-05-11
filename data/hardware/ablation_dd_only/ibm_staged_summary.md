# IBM staged Fermi-Hubbard summary

- run directory: `data/hardware/ablation_dd_only`
- backend: `ibm_kingston`
- qubits/sites: 60/30
- steps/dt/time: 8/0.2/1.6
- circuit family: `native-fswap-cz`
- echo policy: `final`
- echo steps analyzed: [8]
- ZNE enabled/stage noise factors: False / [1]
- runtime DD: True (XY4, alap)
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

- readout p01 mean/max: 0.013313802083333333 / 0.10400390625
- readout p10 mean/max: 0.01318359375 / 0.052734375
- charge RMSE raw vs noiseless: 0.054362393375731316
- charge RMSE readout-corrected vs noiseless: 0.05568125818833502
- charge RMSE sector+readout vs noiseless: 0.07318947617719347
- charge RMSE ZNE+readout vs noiseless: None
- charge RMSE ZNE+sector+readout vs noiseless: None
- charge RMSE readout + decay recovery vs noiseless: 0.10927731458149392
- charge RMSE headline vs noiseless: 0.05568125818833502
- best numerical multi-observable route: raw / score 0.03449208034496764
- recommended multi-observable route: raw / score 0.03449208034496764
- suggested bad-qubit avoid list: [31, 35]
- local-Z decay damping min/median/max: (-0.10852904820766368, 0.03464846335483704, 0.29382716049382723)
- symmetry postselection nominal kept/discard: 103 / 0.974853515625
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw | readout_corrected | symmetry_readout_corrected | readout_and_decay_recovered |
|---:|---:|---:|---:|---:|
| 0 | 0.925781 | 0.933938 | 0.802728 | 0.892329 |
| 1 | 0.975830 | 0.977162 | 0.991947 | 0.935773 |
| 2 | 0.968506 | 0.953740 | 1.138081 | 0.919233 |
| 3 | 0.977051 | 0.982812 | 0.897897 | 0.964072 |
| 4 | 0.956543 | 0.957696 | 1.011378 | 0.910065 |
| 5 | 0.914551 | 0.922957 | 0.989543 | 0.845788 |
| 6 | 0.894287 | 0.896566 | 1.063587 | 0.793513 |
| 7 | 0.944092 | 0.947389 | 1.092943 | 0.893818 |
| 8 | 0.935303 | 0.937840 | 0.983661 | 0.869417 |
| 9 | 0.940918 | 0.943092 | 1.061922 | 0.887958 |
| 10 | 0.933594 | 0.938549 | 0.956730 | 0.886306 |
| 11 | 0.952881 | 0.954293 | 1.061619 | 0.900261 |
| 12 | 0.971191 | 0.970015 | 1.058736 | 0.943101 |
| 13 | 0.968262 | 0.970854 | 0.985226 | 0.943181 |
| 14 | 0.928711 | 0.921132 | 0.972253 | 0.846369 |
| 15 | 0.948242 | 0.943662 | 0.955044 | 0.891012 |
| 16 | 0.973633 | 0.972811 | 0.969698 | 0.944846 |
| 17 | 0.936279 | 0.943592 | 0.988487 | 0.893766 |
| 18 | 0.943848 | 0.913862 | 0.932393 | 0.831958 |
| 19 | 0.939697 | 0.938391 | 0.970321 | 0.876955 |
| 20 | 0.976807 | 0.971192 | 1.006484 | 0.940702 |
| 21 | 0.959961 | 0.950756 | 0.837545 | 0.901953 |
| 22 | 0.968262 | 0.949536 | 1.061353 | 0.898734 |
| 23 | 0.948730 | 0.939107 | 1.075609 | 0.875236 |
| 24 | 0.934570 | 0.936116 | 0.923994 | 0.875456 |
| 25 | 0.943115 | 0.946544 | 1.028394 | 0.899194 |
| 26 | 0.969238 | 0.967636 | 1.078842 | 0.939094 |
| 27 | 0.938721 | 0.935795 | 1.088489 | 0.893719 |
| 28 | 0.948242 | 0.951806 | 1.005276 | 0.879525 |
| 29 | 0.962158 | 0.963782 | 1.001959 | 0.948453 |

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

- observable suite CSV: `data/hardware/ablation_dd_only/ibm_staged_observable_suite.csv`
- route scores CSV: `data/hardware/ablation_dd_only/ibm_staged_observable_route_scores.csv`
- observable suite plot: `data/hardware/ablation_dd_only/ibm_staged_observable_suite.png`
- updated summary: `data/hardware/ablation_dd_only/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `raw`, score 0.03449208034496764
- recommended route: `raw`, score 0.03449208034496764
- RMSE reference available: True
- symmetry postselection discard: 97.5%
- symmetry profile status: diagnostic-only
- ZNE improves charge RMSE versus readout-corrected: False
- echo-local-Z decay recovery improves charge RMSE versus readout-corrected: False

Interpretation: the robust noise strategy is to compare mitigation routes per observable, not to blindly stack every mitigation method. Symmetry-filtered profiles are useful diagnostics when the discard rate is high, while the recommended route excludes them from the headline in that case.

## Observable Route Ranking

Ranking uses spin-orbital occupation RMSE, charge density, spin density, double occupancy, nearest-neighbor charge/spin correlations, total charge, and total spin against the available reference.
Profiles using symmetry postselection are diagnostic-only when the discard rate is above 50%.

| profile | score | occupation RMSE | charge RMSE | spin RMSE | double RMSE | total charge err | total spin err | vacancy charge |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| raw | 0.03449208034496764 | 0.03446425359192563 | 0.054362393375731316 | 0.04237769801507015 | 0.023648527712078583 | -1.5209960937500036 | -0.0419921875 | None |
| readout_corrected | 0.03494450034442131 | 0.03485365316828643 | 0.05568125818833502 | 0.041936929349498 | 0.0217749221529502 | -1.5673751859988307 | -0.09523199022491463 | None |
| symmetry_raw | 0.05037732346241142 | 0.06195338330920655 | 0.07208914929231705 | 0.10077718674452028 | 0.06744422142842454 | -3.552713678800501e-15 | 5.551115123125783e-17 | None |
| symmetry_readout_corrected | 0.051938173417630455 | 0.06388716980778639 | 0.07318947617719347 | 0.10473577440924264 | 0.06782198381781131 | -0.007863882588988957 | -0.0519752062234789 | None |

## Bad-Qubit Diagnostic

- suggested physical avoid list: `31,35`
- p01 threshold: 0.05
- p10 threshold: 0.05
- step-0 flip threshold: 0.05

| cbit | physical | site | spin | p01 | p10 | step0 flip | flags |
|---:|---:|---:|---|---:|---:|---:|---|
| 37 | 31 | 18 | up | 0.104004 | 0.052734 | None | high_p01;high_p10 |
| 45 | 35 | 22 | up | 0.067627 | 0.036377 | None | high_p01 |

## Echo depths

| echo steps | ZNE factor | exact return | return / step-0 | sector survival | mean Hamming/qubit | CZ | twoq depth |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 1 | 0.000000 +- 0.000000 | None | 0.019775 | 0.475521 | 4256 | 144 |

## Warnings

- No echo_step=0 was available, so exact return is not SPAM-normalized.
- The native-fswap-cz circuit family uses a fermionic onsite fSWAP network with explicit final mode-order bookkeeping. For even step counts the final order equals the initial order; for odd step counts onsite spin modes are swapped in each site pair.
- native-fswap-cz uses the physical fSWAP/hopping builder; local observables still need hardware-noise validation.
- Exact return is raw and includes SPAM/readout; it is retained as an echo diagnostic, not the headline physics metric.
- Echo-local-Z decay recovery worsened RMSE against the available noiseless reference; it is kept as a diagnostic, not selected blindly.
- No charge-density ZNE profile is available because this stage has only the nominal noise factor.
- Symmetry postselection discards 0.975 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
