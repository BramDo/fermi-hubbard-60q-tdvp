# IBM staged Fermi-Hubbard summary

- run directory: `data/hardware/ablation_twirling_only`
- backend: `ibm_kingston`
- qubits/sites: 60/30
- steps/dt/time: 8/0.2/1.6
- circuit family: `native-fswap-cz`
- echo policy: `final`
- echo steps analyzed: [8]
- ZNE enabled/stage noise factors: False / [1]
- runtime DD: False (XY4, alap)
- runtime twirling: True (8, active-accum)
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

- readout p01 mean/max: 0.014742024739583333 / 0.144287109375
- readout p10 mean/max: 0.0138427734375 / 0.061279296875
- charge RMSE raw vs noiseless: 0.017674668419320645
- charge RMSE readout-corrected vs noiseless: 0.01895929967101353
- charge RMSE sector+readout vs noiseless: 0.057220376624068155
- charge RMSE ZNE+readout vs noiseless: None
- charge RMSE ZNE+sector+readout vs noiseless: None
- charge RMSE readout + decay recovery vs noiseless: 0.03493889654281196
- charge RMSE headline vs noiseless: 0.01895929967101353
- best numerical multi-observable route: raw / score 0.01990548541193957
- recommended multi-observable route: raw / score 0.01990548541193957
- suggested bad-qubit avoid list: [31, 34, 35, 55]
- local-Z decay damping min/median/max: (-0.017185554171855577, 0.12397481302268512, 0.3871457489878543)
- symmetry postselection nominal kept/discard: 158 / 0.96142578125
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw | readout_corrected | symmetry_readout_corrected | readout_and_decay_recovered |
|---:|---:|---:|---:|---:|
| 0 | 0.986572 | 0.996381 | 1.010067 | 0.996202 |
| 1 | 1.000244 | 1.001034 | 1.058675 | 0.993924 |
| 2 | 1.001709 | 0.985771 | 1.010402 | 0.974194 |
| 3 | 0.973633 | 0.980807 | 0.949816 | 0.964595 |
| 4 | 0.973633 | 0.975142 | 0.976200 | 0.953086 |
| 5 | 0.971924 | 0.979435 | 1.085070 | 0.960369 |
| 6 | 0.997559 | 1.000614 | 0.861868 | 0.999372 |
| 7 | 1.003662 | 1.009469 | 1.089751 | 1.016795 |
| 8 | 0.968262 | 0.972746 | 0.979312 | 0.948657 |
| 9 | 0.986084 | 0.987398 | 0.995077 | 0.975673 |
| 10 | 0.975098 | 0.979683 | 0.915437 | 0.963822 |
| 11 | 0.970459 | 0.970818 | 0.975325 | 0.947828 |
| 12 | 0.992188 | 0.992735 | 0.903608 | 0.985576 |
| 13 | 1.014648 | 1.018565 | 1.030229 | 1.031627 |
| 14 | 1.018799 | 1.018992 | 1.057176 | 1.033108 |
| 15 | 0.970215 | 0.965061 | 0.989050 | 0.938176 |
| 16 | 1.004150 | 0.998724 | 1.061377 | 0.996600 |
| 17 | 0.958740 | 0.969276 | 0.966221 | 0.944465 |
| 18 | 1.008545 | 0.961918 | 0.924434 | 0.927204 |
| 19 | 0.995361 | 0.999132 | 0.952649 | 0.998398 |
| 20 | 0.999023 | 0.994796 | 1.057545 | 0.990520 |
| 21 | 0.989014 | 0.981086 | 0.977843 | 0.965144 |
| 22 | 0.985107 | 0.959077 | 0.963224 | 0.922528 |
| 23 | 0.985352 | 0.996029 | 1.065830 | 0.992979 |
| 24 | 1.003418 | 1.004615 | 1.084948 | 1.008124 |
| 25 | 0.995850 | 0.997773 | 1.021523 | 0.995443 |
| 26 | 1.005371 | 1.003003 | 1.017150 | 1.004563 |
| 27 | 0.995361 | 0.991458 | 1.049273 | 0.986916 |
| 28 | 0.984131 | 0.982911 | 0.998914 | 0.966786 |
| 29 | 0.991211 | 0.992871 | 0.949425 | 0.991276 |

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

- observable suite CSV: `data/hardware/ablation_twirling_only/ibm_staged_observable_suite.csv`
- route scores CSV: `data/hardware/ablation_twirling_only/ibm_staged_observable_route_scores.csv`
- observable suite plot: `data/hardware/ablation_twirling_only/ibm_staged_observable_suite.png`
- updated summary: `data/hardware/ablation_twirling_only/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `raw`, score 0.01990548541193957
- recommended route: `raw`, score 0.01990548541193957
- RMSE reference available: True
- symmetry postselection discard: 96.1%
- symmetry profile status: diagnostic-only
- ZNE improves charge RMSE versus readout-corrected: False
- echo-local-Z decay recovery improves charge RMSE versus readout-corrected: False

Interpretation: the robust noise strategy is to compare mitigation routes per observable, not to blindly stack every mitigation method. Symmetry-filtered profiles are useful diagnostics when the discard rate is high, while the recommended route excludes them from the headline in that case.

## Observable Route Ranking

Ranking uses spin-orbital occupation RMSE, charge density, spin density, double occupancy, nearest-neighbor charge/spin correlations, total charge, and total spin against the available reference.
Profiles using symmetry postselection are diagnostic-only when the discard rate is above 50%.

| profile | score | occupation RMSE | charge RMSE | spin RMSE | double RMSE | total charge err | total spin err | vacancy charge |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| raw | 0.01990548541193957 | 0.019636973744112256 | 0.017674668419320645 | 0.035072055080575 | 0.03575364231096274 | -0.29467773437500355 | -0.044189453125 | None |
| readout_corrected | 0.020287552427320256 | 0.019603152765448415 | 0.01895929967101353 | 0.03431733307479966 | 0.033452686694378425 | -0.33268024878026026 | -0.12910502196818502 | None |
| symmetry_raw | 0.034548249418186835 | 0.03914875726020501 | 0.05468979492328144 | 0.056031483215449866 | 0.05741946111018459 | -3.552713678800501e-15 | 0.0 | None |
| symmetry_readout_corrected | 0.03587732004690906 | 0.04036467309294694 | 0.057220376624068155 | 0.05694783432758172 | 0.05711284834946899 | -0.022582951700346854 | -0.08596268492130837 | None |

## Bad-Qubit Diagnostic

- suggested physical avoid list: `31,34,35,55`
- p01 threshold: 0.05
- p10 threshold: 0.05
- step-0 flip threshold: 0.05

| cbit | physical | site | spin | p01 | p10 | step0 flip | flags |
|---:|---:|---:|---|---:|---:|---:|---|
| 37 | 31 | 18 | up | 0.144287 | 0.055176 | None | high_p01;high_p10 |
| 45 | 35 | 22 | up | 0.074707 | 0.033936 | None | high_p01 |
| 46 | 34 | 23 | up | 0.032715 | 0.061279 | None | high_p10 |
| 51 | 55 | 25 | down | 0.056641 | 0.026855 | None | high_p01 |

## Echo depths

| echo steps | ZNE factor | exact return | return / step-0 | sector survival | mean Hamming/qubit | CZ | twoq depth |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 1 | 0.000000 +- 0.000000 | None | 0.028809 | 0.436243 | 4256 | 144 |

## Warnings

- No echo_step=0 was available, so exact return is not SPAM-normalized.
- The native-fswap-cz circuit family uses a fermionic onsite fSWAP network with explicit final mode-order bookkeeping. For even step counts the final order equals the initial order; for odd step counts onsite spin modes are swapped in each site pair.
- native-fswap-cz uses the physical fSWAP/hopping builder; local observables still need hardware-noise validation.
- Exact return is raw and includes SPAM/readout; it is retained as an echo diagnostic, not the headline physics metric.
- Echo-local-Z decay recovery worsened RMSE against the available noiseless reference; it is kept as a diagnostic, not selected blindly.
- No charge-density ZNE profile is available because this stage has only the nominal noise factor.
- Symmetry postselection discards 0.961 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
