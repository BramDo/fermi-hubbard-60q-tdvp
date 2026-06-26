# IBM staged Fermi-Hubbard summary

- run directory: `results_ibm_runtime/no_fire_opal_120q16_dd_twirling_kingston_20260623/staged_run_20260623T203144Z/q120_steps16`
- backend: `ibm_kingston`
- qubits/sites: 120/60
- steps/dt/time: 16/0.2/3.2
- circuit family: `native-fswap-cz`
- echo policy: `final`
- echo steps analyzed: [16]
- ZNE enabled/stage noise factors: False / [1]
- runtime DD: True (XY4, alap)
- runtime twirling: True (8, active-accum)
- headline charge profile: `readout_corrected`
- observable reference source: `None`
- initial Qiskit counts key: `101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010`

## Quality controls

- layout score: 1.709183046529382
- selected readout error mean/max: 0.010432942708333334 / 0.049560546875
- selected CZ error mean/max: 0.00201855967008067 / 0.008171482361961163
- main CZ/two-qubit-depth/depth after transpile: None / None / None
- echo CZ/two-qubit-depth/depth after transpile: None / None / None

## Readout and charge

- readout p01 mean/max: 0.008485921223958333 / 0.062744140625
- readout p10 mean/max: 0.014042154947916666 / 0.109130859375
- charge RMSE raw vs noiseless: None
- charge RMSE readout-corrected vs noiseless: None
- charge RMSE sector+readout vs noiseless: None
- charge RMSE ZNE+readout vs noiseless: None
- charge RMSE ZNE+sector+readout vs noiseless: None
- charge RMSE readout + decay recovery vs noiseless: None
- charge RMSE headline vs noiseless: None
- best numerical multi-observable route: None / score None
- recommended multi-observable route: None / score None
- suggested bad-qubit avoid list: [13, 16, 34, 107, 125]
- local-Z decay damping min/median/max: (-0.23584441161989173, 0.0008740459109905785, 0.12995594713656405)
- symmetry postselection nominal kept/discard: 33 / 0.991943359375
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw | readout_corrected | symmetry_readout_corrected | readout_and_decay_recovered |
|---:|---:|---:|---:|---:|
| 0 | 1.015869 | 1.025221 | 1.101158 | 1.051804 |
| 1 | 1.005127 | 1.026840 | 1.021902 | 1.052991 |
| 2 | 1.011963 | 1.000702 | 0.897345 | 1.001183 |
| 3 | 1.035400 | 1.043604 | 0.946539 | 1.089385 |
| 4 | 0.984375 | 0.990703 | 1.068047 | 0.981680 |
| 5 | 1.003662 | 1.007154 | 1.034866 | 1.014389 |
| 6 | 0.982178 | 0.988644 | 1.098608 | 0.976574 |
| 7 | 1.011963 | 1.018476 | 0.975309 | 1.038702 |
| 8 | 1.002930 | 1.002864 | 0.999483 | 1.005878 |
| 9 | 1.010010 | 1.011328 | 0.784474 | 1.022652 |
| 10 | 1.013916 | 1.014298 | 0.845601 | 1.028147 |
| 11 | 0.985107 | 0.992718 | 1.038609 | 0.985518 |
| 12 | 1.008301 | 1.017970 | 0.763181 | 1.036104 |
| 13 | 1.003906 | 1.012067 | 1.039095 | 1.023340 |
| 14 | 1.010254 | 1.019148 | 0.916702 | 1.038423 |
| 15 | 1.012695 | 1.024285 | 0.827429 | 1.048661 |
| 16 | 1.012451 | 1.019745 | 0.791468 | 1.039074 |
| 17 | 1.006836 | 1.012707 | 1.036998 | 1.025048 |
| 18 | 1.001953 | 0.996352 | 1.117681 | 0.992659 |
| 19 | 0.996826 | 1.001858 | 1.067913 | 1.003758 |
| 20 | 0.975586 | 0.982684 | 0.945960 | 0.965548 |
| 21 | 0.993164 | 0.997418 | 1.126196 | 0.994737 |
| 22 | 0.984375 | 0.991968 | 1.130787 | 0.984018 |
| 23 | 0.992432 | 0.995264 | 0.846121 | 0.990630 |
| 24 | 0.974121 | 0.978914 | 1.035676 | 0.957548 |
| 25 | 0.987305 | 0.988441 | 0.939525 | 0.976995 |
| 26 | 0.988281 | 0.994438 | 0.822025 | 0.988950 |
| 27 | 1.011719 | 1.020963 | 1.039875 | 1.042424 |
| 28 | 1.002441 | 1.000446 | 0.842424 | 1.001060 |
| 29 | 1.019775 | 1.026934 | 1.190960 | 1.052848 |
| 30 | 1.003906 | 1.032188 | 1.313261 | 1.061565 |
| 31 | 0.982178 | 0.986865 | 1.004560 | 0.973610 |
| 32 | 1.005127 | 1.010540 | 0.944022 | 1.021431 |
| 33 | 0.981201 | 0.985220 | 0.790228 | 0.970773 |
| 34 | 1.131104 | 1.141522 | 1.377310 | 1.274996 |
| 35 | 1.016602 | 1.021929 | 1.127439 | 1.043488 |
| 36 | 1.002930 | 1.019692 | 1.015491 | 1.039750 |
| 37 | 1.001953 | 1.010519 | 0.947047 | 1.020460 |
| 38 | 1.020752 | 1.022254 | 1.063447 | 1.044690 |
| 39 | 0.996582 | 1.003323 | 1.067941 | 1.007085 |
| 40 | 1.017822 | 1.026521 | 0.855514 | 1.055340 |
| 41 | 0.982666 | 0.984788 | 1.001715 | 0.968318 |
| 42 | 1.015381 | 1.016117 | 1.157196 | 1.030540 |
| 43 | 0.987793 | 0.991339 | 1.132769 | 0.982759 |
| 44 | 0.997803 | 0.999226 | 0.753843 | 0.998868 |
| 45 | 1.011963 | 1.015783 | 1.128029 | 1.031032 |
| 46 | 1.012695 | 1.015316 | 1.001498 | 1.030522 |
| 47 | 1.028564 | 1.038232 | 0.947810 | 1.075617 |
| 48 | 0.989502 | 0.993516 | 1.101008 | 0.988065 |
| 49 | 1.010254 | 1.015239 | 0.944791 | 1.030120 |
| 50 | 1.041016 | 1.045197 | 1.001508 | 1.089109 |
| 51 | 1.004639 | 0.994388 | 1.028070 | 0.988805 |
| 52 | 1.006836 | 1.009359 | 1.128544 | 1.017607 |
| 53 | 1.010010 | 1.075786 | 0.934396 | 1.142056 |
| 54 | 1.011230 | 1.018431 | 1.225243 | 1.036336 |
| 55 | 1.004639 | 1.002673 | 1.028481 | 1.005358 |
| 56 | 1.017334 | 1.010750 | 1.053037 | 1.021341 |
| 57 | 1.022461 | 1.027947 | 1.097924 | 1.055734 |
| 58 | 1.065918 | 1.057555 | 0.954769 | 1.117859 |
| 59 | 0.994141 | 1.001470 | 0.945955 | 1.003142 |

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

- observable suite CSV: `results_ibm_runtime/no_fire_opal_120q16_dd_twirling_kingston_20260623/staged_run_20260623T203144Z/q120_steps16/ibm_staged_observable_suite.csv`
- route scores CSV: `results_ibm_runtime/no_fire_opal_120q16_dd_twirling_kingston_20260623/staged_run_20260623T203144Z/q120_steps16/ibm_staged_observable_route_scores.csv`
- observable suite plot: `results_ibm_runtime/no_fire_opal_120q16_dd_twirling_kingston_20260623/staged_run_20260623T203144Z/q120_steps16/ibm_staged_observable_suite.png`
- updated summary: `results_ibm_runtime/no_fire_opal_120q16_dd_twirling_kingston_20260623/staged_run_20260623T203144Z/q120_steps16/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `None`, score None
- recommended route: `None`, score None
- RMSE reference available: False
- symmetry postselection discard: 99.2%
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

- suggested physical avoid list: `13,16,34,107,125`
- p01 threshold: 0.05
- p10 threshold: 0.05
- step-0 flip threshold: 0.05

| cbit | physical | site | spin | p01 | p10 | step0 flip | flags |
|---:|---:|---:|---|---:|---:|---:|---|
| 5 | 16 | 2 | up | 0.062744 | 0.034424 | None | high_p01 |
| 61 | 107 | 30 | up | 0.000488 | 0.052734 | None | high_p10 |
| 107 | 13 | 53 | down | 0.004150 | 0.109131 | None | high_p10 |
| 112 | 34 | 56 | down | 0.050293 | 0.033203 | None | high_p01 |
| 117 | 125 | 58 | up | 0.056885 | 0.029785 | None | high_p01 |

## Echo depths

| echo steps | ZNE factor | exact return | return / step-0 | sector survival | mean Hamming/qubit | CZ | twoq depth |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 1 | 0.000000 +- 0.000000 | None | 0.010254 | 0.499847 | 39325 | 3314 |

## Warnings

- No echo_step=0 was available, so exact return is not SPAM-normalized.
- The native-fswap-cz circuit family uses a fermionic onsite fSWAP network with explicit final mode-order bookkeeping. For even step counts the final order equals the initial order; for odd step counts onsite spin modes are swapped in each site pair.
- native-fswap-cz uses the physical fSWAP/hopping builder; local observables still need hardware-noise validation.
- No noiseless exact reference was generated because this stage has 120 qubits; RMSE route ranking is unavailable until a tensor-network or smaller exact reference is supplied.
- Exact return is raw and includes SPAM/readout; it is retained as an echo diagnostic, not the headline physics metric.
- No charge-density ZNE profile is available because this stage has only the nominal noise factor.
- Symmetry postselection discards 0.992 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
