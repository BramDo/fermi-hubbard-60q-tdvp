# IBM staged Fermi-Hubbard summary

- run directory: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623_layout_matched_readout`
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

- readout p01 mean/max: 0.01002197265625 / 0.25
- readout p10 mean/max: 0.02423095703125 / 0.490478515625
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
| 0 | 1.013916 | 1.020356 | 1.024730 |
| 1 | 1.023682 | 1.026772 | 0.984229 |
| 2 | 0.978760 | 0.983840 | 0.968505 |
| 3 | 1.150391 | 1.319824 | 1.445722 |
| 4 | 1.016846 | 1.038279 | 1.106220 |
| 5 | 1.047363 | 1.098285 | 1.044994 |
| 6 | 1.029785 | 1.035652 | 1.106459 |
| 7 | 0.962402 | 0.980377 | 1.104474 |
| 8 | 0.959961 | 1.013855 | 1.045794 |
| 9 | 0.912109 | 0.950301 | 0.963298 |
| 10 | 1.017334 | 1.032739 | 1.144558 |
| 11 | 0.987793 | 1.000318 | 0.975742 |
| 12 | 0.722412 | 0.943065 | 0.967830 |
| 13 | 0.986816 | 0.992161 | 0.968759 |
| 14 | 0.989746 | 0.995087 | 1.089040 |
| 15 | 0.906738 | 0.914599 | 0.963847 |
| 16 | 0.937012 | 0.947933 | 1.012763 |
| 17 | 0.939453 | 0.956965 | 1.038536 |
| 18 | 0.989746 | 1.000725 | 1.001374 |
| 19 | 0.963135 | 0.970016 | 0.988889 |
| 20 | 0.984619 | 0.978298 | 0.880623 |
| 21 | 0.995850 | 1.004023 | 0.980546 |
| 22 | 0.984863 | 0.988491 | 0.957345 |
| 23 | 0.974854 | 0.990053 | 0.951114 |
| 24 | 1.009766 | 0.997909 | 1.062710 |
| 25 | 0.979248 | 0.983581 | 1.043413 |
| 26 | 0.970459 | 0.974444 | 0.996753 |
| 27 | 0.982178 | 0.986901 | 1.068839 |
| 28 | 0.958252 | 0.963951 | 1.033269 |
| 29 | 0.968018 | 0.977029 | 0.990410 |
| 30 | 1.000732 | 1.006567 | 1.143610 |
| 31 | 0.973389 | 0.978189 | 1.060377 |
| 32 | 0.953857 | 0.958796 | 0.885715 |
| 33 | 0.997559 | 1.004502 | 1.016200 |
| 34 | 0.959229 | 0.974390 | 0.906326 |
| 35 | 0.969482 | 0.973784 | 0.986097 |
| 36 | 0.985107 | 0.974522 | 1.055544 |
| 37 | 0.975342 | 0.976051 | 0.964625 |
| 38 | 0.986572 | 1.003973 | 1.064806 |
| 39 | 0.980713 | 0.992131 | 0.956208 |
| 40 | 0.974121 | 0.980517 | 1.006705 |
| 41 | 0.981934 | 0.985638 | 1.050233 |
| 42 | 1.011475 | 1.020598 | 1.036548 |
| 43 | 0.999268 | 1.027413 | 0.989970 |
| 44 | 0.942139 | 0.952114 | 1.001848 |
| 45 | 0.984619 | 0.991144 | 1.052449 |
| 46 | 0.980469 | 0.984533 | 0.903463 |
| 47 | 0.992432 | 1.007705 | 1.145072 |
| 48 | 1.001465 | 1.007483 | 0.978706 |
| 49 | 0.937988 | 0.995200 | 0.945243 |
| 50 | 1.002197 | 1.006943 | 1.059989 |
| 51 | 0.982910 | 0.987744 | 0.922156 |
| 52 | 1.015625 | 1.016725 | 1.141000 |
| 53 | 0.982666 | 0.987822 | 1.069216 |
| 54 | 0.990234 | 1.003558 | 1.099698 |
| 55 | 0.964844 | 0.973654 | 0.925959 |
| 56 | 0.973389 | 0.977845 | 0.857135 |
| 57 | 0.987061 | 0.975249 | 1.008442 |
| 58 | 0.998047 | 0.997257 | 0.960322 |
| 59 | 0.978027 | 0.992746 | 0.949819 |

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

- observable suite CSV: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623_layout_matched_readout/ibm_staged_observable_suite.csv`
- route scores CSV: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623_layout_matched_readout/ibm_staged_observable_route_scores.csv`
- observable suite plot: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623_layout_matched_readout/ibm_staged_observable_suite.png`
- updated summary: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623_layout_matched_readout/ibm_staged_summary.md`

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
| 6 | None | 3 | up | 0.250000 | 0.270996 | None | high_p01;high_p10;near_singular_readout |
| 10 | None | 5 | up | 0.004395 | 0.075195 | None | high_p10 |
| 16 | None | 8 | down | 0.018311 | 0.105225 | None | high_p10 |
| 18 | None | 9 | up | 0.027100 | 0.106934 | None | high_p10 |
| 24 | None | 12 | down | 0.014404 | 0.490479 | None | high_p10;near_singular_readout |
| 32 | None | 16 | down | 0.076904 | 0.116943 | None | high_p01;high_p10 |
| 86 | None | 43 | up | 0.006592 | 0.053955 | None | high_p10 |
| 99 | None | 49 | down | 0.000244 | 0.111328 | None | high_p10 |
| 118 | None | 59 | up | 0.000732 | 0.054688 | None | high_p10 |
| 119 | None | 59 | down | 0.054443 | 0.028320 | None | high_p01 |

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
