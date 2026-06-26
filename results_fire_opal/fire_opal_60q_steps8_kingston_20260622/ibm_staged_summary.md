# IBM staged Fermi-Hubbard summary

- run directory: `results_fire_opal/fire_opal_60q_steps8_kingston_20260622`
- backend: `ibm_kingston`
- qubits/sites: 60/30
- steps/dt/time: 8/0.2/1.6
- circuit family: `native-fswap-cz`
- echo policy: `final`
- echo steps analyzed: [8]
- ZNE enabled/stage noise factors: False / [1]
- runtime DD: False (XY4, alap)
- runtime twirling: False (10, active-accum)
- headline charge profile: `readout_corrected`
- observable reference source: `data/reference/itensormps_tdvp_chi64/itensormps_tdvp_observables.json`
- initial Qiskit counts key: `101010101010101010101010101010101010101010101010101010101010`

## Quality controls

- layout score: None
- selected readout error mean/max: None / None
- selected CZ error mean/max: None / None
- main CZ/two-qubit-depth/depth after transpile: None / None / None
- echo CZ/two-qubit-depth/depth after transpile: None / None / None

## Readout and charge

- readout p01 mean/max: 0.00010986328125 / 0.006591796875
- readout p10 mean/max: 0.0009487743301571789 / 0.033227461519667725
- charge RMSE raw vs noiseless: 0.016379573872409244
- charge RMSE readout-corrected vs noiseless: 0.015426903616381667
- charge RMSE sector+readout vs noiseless: 0.03152491153969206
- charge RMSE ZNE+readout vs noiseless: None
- charge RMSE ZNE+sector+readout vs noiseless: None
- charge RMSE readout + decay recovery vs noiseless: None
- charge RMSE headline vs noiseless: 0.015426903616381667
- best numerical multi-observable route: readout_corrected / score 0.01267279530232153
- recommended multi-observable route: readout_corrected / score 0.01267279530232153
- suggested bad-qubit avoid list: []
- local-Z decay damping min/median/max: None
- symmetry postselection nominal kept/discard: 326 / 0.92041015625
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw | readout_corrected | symmetry_readout_corrected |
|---:|---:|---:|---:|
| 0 | 0.979248 | 0.980409 | 0.985852 |
| 1 | 0.988281 | 0.988371 | 1.003160 |
| 2 | 0.978760 | 0.979457 | 1.003771 |
| 3 | 1.018311 | 1.018311 | 1.030675 |
| 4 | 1.000732 | 1.000732 | 1.000000 |
| 5 | 0.985352 | 0.985713 | 0.975831 |
| 6 | 0.963867 | 0.963867 | 1.012270 |
| 7 | 0.998291 | 0.998657 | 0.957409 |
| 8 | 1.004150 | 1.000888 | 1.033512 |
| 9 | 0.984619 | 0.984735 | 1.024664 |
| 10 | 0.982422 | 0.982663 | 0.984907 |
| 11 | 0.982422 | 0.982659 | 0.972612 |
| 12 | 0.998047 | 0.998789 | 1.037571 |
| 13 | 0.985840 | 0.985962 | 0.963312 |
| 14 | 1.003662 | 1.003906 | 0.981828 |
| 15 | 0.986084 | 0.986204 | 1.046140 |
| 16 | 1.004395 | 1.004395 | 1.039877 |
| 17 | 0.986328 | 0.986328 | 1.039877 |
| 18 | 1.009277 | 1.009277 | 0.969325 |
| 19 | 0.971924 | 0.971924 | 0.938650 |
| 20 | 0.976562 | 0.976681 | 1.021607 |
| 21 | 0.988770 | 0.988770 | 0.984663 |
| 22 | 1.008789 | 1.008908 | 0.975574 |
| 23 | 0.978271 | 0.978271 | 0.966258 |
| 24 | 0.998779 | 0.998896 | 1.055346 |
| 25 | 0.980713 | 0.997307 | 1.038785 |
| 26 | 1.003662 | 1.003662 | 1.018405 |
| 27 | 0.996338 | 0.996695 | 0.991151 |
| 28 | 0.993164 | 0.993164 | 1.021472 |
| 29 | 0.966309 | 0.972970 | 0.950942 |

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

- observable suite CSV: `results_fire_opal/fire_opal_60q_steps8_kingston_20260622/ibm_staged_observable_suite.csv`
- route scores CSV: `results_fire_opal/fire_opal_60q_steps8_kingston_20260622/ibm_staged_observable_route_scores.csv`
- observable suite plot: `results_fire_opal/fire_opal_60q_steps8_kingston_20260622/ibm_staged_observable_suite.png`
- updated summary: `results_fire_opal/fire_opal_60q_steps8_kingston_20260622/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `readout_corrected`, score 0.01267279530232153
- recommended route: `readout_corrected`, score 0.01267279530232153
- RMSE reference available: True
- symmetry postselection discard: 92.0%
- symmetry profile status: diagnostic-only
- ZNE improves charge RMSE versus readout-corrected: False
- echo-local-Z decay recovery improves charge RMSE versus readout-corrected: False

Interpretation: the robust noise strategy is to compare mitigation routes per observable, not to blindly stack every mitigation method. Symmetry-filtered profiles are useful diagnostics when the discard rate is high, while the recommended route excludes them from the headline in that case.

## Observable Route Ranking

Ranking uses spin-orbital occupation RMSE, charge density, spin density, double occupancy, nearest-neighbor charge/spin correlations, total charge, and total spin against the available reference.
Profiles using symmetry postselection are diagnostic-only when the discard rate is above 50%.

| profile | score | occupation RMSE | charge RMSE | spin RMSE | double RMSE | total charge err | total spin err | vacancy charge |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| readout_corrected | 0.01267279530232153 | 0.01248427096462811 | 0.015426903616381667 | 0.019632593585257572 | 0.018060244366171856 | -0.27142965457361257 | 0.04155312387108662 | None |
| raw | 0.013158292917628336 | 0.012873713568194854 | 0.016379573872409244 | 0.019865537090700217 | 0.01790059443279892 | -0.29663085937500355 | 0.061279296875 | None |
| symmetry_raw | 0.01930651279379701 | 0.024278804307462182 | 0.031452315037904195 | 0.03699450274238867 | 0.023113454675026776 | -7.105427357601002e-15 | -1.1102230246251565e-16 | None |
| symmetry_readout_corrected | 0.01956697590458472 | 0.024204502651193862 | 0.03152491153969206 | 0.03673706230472426 | 0.02342457527652486 | 0.02544649404261179 | -0.019877615618586586 | None |

## Bad-Qubit Diagnostic

- suggested physical avoid list: ``
- p01 threshold: 0.05
- p10 threshold: 0.05
- step-0 flip threshold: 0.05

No readout/step-0 outliers were flagged.

## Echo depths

| echo steps | ZNE factor | exact return | return / step-0 | sector survival | mean Hamming/qubit | CZ | twoq depth |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 1 | 0.000977 +- 0.000488 | None | 0.060547 | 0.263892 | None | None |

## Warnings

- No echo_step=0 was available, so exact return is not SPAM-normalized.
- The native-fswap-cz circuit family uses a fermionic onsite fSWAP network with explicit final mode-order bookkeeping. For even step counts the final order equals the initial order; for odd step counts onsite spin modes are swapped in each site pair.
- native-fswap-cz uses the physical fSWAP/hopping builder; local observables still need hardware-noise validation.
- Echo circuit metadata is missing for at least one PUB; logical forward/inverse depth is not claimed for that legacy result.
- This is a local-observable hardware diagnostic, not a validation of physical Hubbard dynamics or quantum advantage.
- Exact return is raw and includes SPAM/readout; it is retained as an echo diagnostic, not the headline physics metric.
- Decay recovery was not available because no matching final-depth echo local-Z data was found.
- No charge-density ZNE profile is available because this stage has only the nominal noise factor.
- Symmetry postselection discards 0.920 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
