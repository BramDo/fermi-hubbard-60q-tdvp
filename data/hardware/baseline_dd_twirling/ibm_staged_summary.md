# IBM staged Fermi-Hubbard summary

- run directory: `data/hardware/baseline_dd_twirling`
- backend: `ibm_kingston`
- qubits/sites: 60/30
- steps/dt/time: 8/0.2/1.6
- circuit family: `native-fswap-cz`
- echo policy: `final`
- echo steps analyzed: [8]
- ZNE enabled/stage noise factors: False / [1]
- runtime DD: True (XY4, alap)
- runtime twirling: True (8, active-accum)
- headline charge profile: `readout_corrected`
- observable reference source: `data/reference/itensormps_tdvp_chi64/itensormps_tdvp_observables.json`
- initial Qiskit counts key: `101010101010101010101010101010101010101010101010101010101010`

## Quality controls

- layout score: 1.1729567653107396
- selected readout error mean/max: 0.016267903645833335 / 0.092529296875
- selected CZ error mean/max: 0.0020062993678473568 / 0.005812926127587076
- main CZ/two-qubit-depth/depth after transpile: 2368 / 80 / 353
- echo CZ/two-qubit-depth/depth after transpile: 4256 / 144 / 689

## Readout and charge

- readout p01 mean/max: 0.010697428385416667 / 0.046630859375
- readout p10 mean/max: 0.01434326171875 / 0.0791015625
- charge RMSE raw vs noiseless: 0.018369155334871955
- charge RMSE readout-corrected vs noiseless: 0.014712497098133846
- charge RMSE sector+readout vs noiseless: 0.04045261449449673
- charge RMSE ZNE+readout vs noiseless: None
- charge RMSE ZNE+sector+readout vs noiseless: None
- charge RMSE readout + decay recovery vs noiseless: 0.02594766062486307
- charge RMSE headline vs noiseless: 0.014712497098133846
- best numerical multi-observable route: readout_corrected / score 0.018934904302692204
- recommended multi-observable route: readout_corrected / score 0.018934904302692204
- suggested bad-qubit avoid list: [54, 72]
- local-Z decay damping min/median/max: (0.02695629416383133, 0.13738976889562884, 0.38709677419354815)
- symmetry postselection nominal kept/discard: 182 / 0.95556640625
- charge ZNE available profiles: []

## Paper-style local observable headline

Headline physics output is the local charge-density observable. Exact echo return is retained below as a hardware diagnostic.

| site | raw | readout_corrected | symmetry_readout_corrected | readout_and_decay_recovered |
|---:|---:|---:|---:|---:|
| 0 | 1.006104 | 1.001978 | 0.956279 | 1.004844 |
| 1 | 1.007080 | 1.010879 | 1.009177 | 1.014450 |
| 2 | 0.971191 | 0.982412 | 0.983747 | 0.969875 |
| 3 | 0.968262 | 0.969832 | 0.968587 | 0.946093 |
| 4 | 0.987061 | 0.989889 | 1.030783 | 0.982085 |
| 5 | 0.979004 | 0.982413 | 1.009054 | 0.969052 |
| 6 | 0.977539 | 0.980892 | 0.891439 | 0.966510 |
| 7 | 0.987793 | 0.989513 | 1.063740 | 0.981654 |
| 8 | 1.019531 | 1.017196 | 0.979798 | 1.029379 |
| 9 | 0.985840 | 0.983340 | 0.998218 | 0.971366 |
| 10 | 0.991455 | 0.993521 | 1.036022 | 0.988759 |
| 11 | 1.003906 | 1.010907 | 1.001349 | 1.018188 |
| 12 | 1.001953 | 1.007616 | 1.039106 | 1.013715 |
| 13 | 1.017578 | 1.015056 | 1.007357 | 1.029108 |
| 14 | 0.982178 | 1.002465 | 0.957595 | 1.004368 |
| 15 | 1.009277 | 1.010374 | 1.057579 | 1.017618 |
| 16 | 0.987061 | 0.986051 | 1.004959 | 0.976388 |
| 17 | 0.968750 | 0.960820 | 0.929486 | 0.929276 |
| 18 | 0.984131 | 0.982117 | 1.054662 | 0.968939 |
| 19 | 0.958252 | 0.994164 | 1.008686 | 0.989903 |
| 20 | 0.998779 | 0.992290 | 1.011827 | 0.987282 |
| 21 | 1.001953 | 1.005627 | 1.014834 | 1.010210 |
| 22 | 0.956787 | 0.986333 | 0.984300 | 0.975542 |
| 23 | 1.004395 | 1.001333 | 1.012848 | 1.002238 |
| 24 | 1.002197 | 0.996564 | 1.026897 | 0.994054 |
| 25 | 1.003906 | 1.017542 | 1.052405 | 1.032497 |
| 26 | 0.985596 | 0.989434 | 0.959503 | 0.980933 |
| 27 | 1.006348 | 0.987594 | 1.031242 | 0.979478 |
| 28 | 0.986816 | 0.986424 | 0.960892 | 0.976782 |
| 29 | 0.991211 | 0.999536 | 1.064134 | 1.000454 |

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

- observable suite CSV: `data/hardware/baseline_dd_twirling/ibm_staged_observable_suite.csv`
- route scores CSV: `data/hardware/baseline_dd_twirling/ibm_staged_observable_route_scores.csv`
- observable suite plot: `data/hardware/baseline_dd_twirling/ibm_staged_observable_suite.png`
- updated summary: `data/hardware/baseline_dd_twirling/ibm_staged_summary.md`

Route verdict for this run:

- best numerical score: `readout_corrected`, score 0.018934904302692204
- recommended route: `readout_corrected`, score 0.018934904302692204
- RMSE reference available: True
- symmetry postselection discard: 95.6%
- symmetry profile status: diagnostic-only
- ZNE improves charge RMSE versus readout-corrected: False
- echo-local-Z decay recovery improves charge RMSE versus readout-corrected: False

Interpretation: the robust noise strategy is to compare mitigation routes per observable, not to blindly stack every mitigation method. Symmetry-filtered profiles are useful diagnostics when the discard rate is high, while the recommended route excludes them from the headline in that case.

## Observable Route Ranking

Ranking uses spin-orbital occupation RMSE, charge density, spin density, double occupancy, nearest-neighbor charge/spin correlations, total charge, and total spin against the available reference.
Profiles using symmetry postselection are diagnostic-only when the discard rate is above 50%.

| profile | score | occupation RMSE | charge RMSE | spin RMSE | double RMSE | total charge err | total spin err | vacancy charge |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| readout_corrected | 0.018934904302692204 | 0.02060551141501405 | 0.014712497098133846 | 0.038495335195767554 | 0.03356556573168516 | -0.16588715591995395 | -0.021028335346624294 | None |
| raw | 0.020550349523724965 | 0.021914232750175473 | 0.018369155334871955 | 0.03979332256043467 | 0.03396431878853424 | -0.26806640625000355 | 0.009765625 | None |
| symmetry_raw | 0.030742189786303886 | 0.038342801438958365 | 0.04094543441712426 | 0.06483944084538766 | 0.040325462016352905 | -3.552713678800501e-15 | 5.551115123125783e-17 | None |
| symmetry_readout_corrected | 0.03126421118569901 | 0.03783988492004431 | 0.04045261449449673 | 0.06396103144578284 | 0.04069572437749812 | 0.10650095609893029 | -0.03257940019223138 | None |

## Bad-Qubit Diagnostic

- suggested physical avoid list: `54,72`
- p01 threshold: 0.05
- p10 threshold: 0.05
- step-0 flip threshold: 0.05

| cbit | physical | site | spin | p01 | p10 | step0 flip | flags |
|---:|---:|---:|---|---:|---:|---:|---|
| 39 | 54 | 19 | down | 0.007568 | 0.079102 | None | high_p10 |
| 45 | 72 | 22 | up | 0.006592 | 0.060303 | None | high_p10 |

## Echo depths

| echo steps | ZNE factor | exact return | return / step-0 | sector survival | mean Hamming/qubit | CZ | twoq depth |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 1 | 0.000000 +- 0.000000 | None | 0.028809 | 0.433081 | 4256 | 144 |

## Warnings

- No echo_step=0 was available, so exact return is not SPAM-normalized.
- The native-fswap-cz circuit family uses a fermionic onsite fSWAP network with explicit final mode-order bookkeeping. For even step counts the final order equals the initial order; for odd step counts onsite spin modes are swapped in each site pair.
- native-fswap-cz uses the physical fSWAP/hopping builder; local observables still need hardware-noise validation.
- Exact return is raw and includes SPAM/readout; it is retained as an echo diagnostic, not the headline physics metric.
- Echo-local-Z decay recovery worsened RMSE against the available noiseless reference; it is kept as a diagnostic, not selected blindly.
- No charge-density ZNE profile is available because this stage has only the nominal noise factor.
- Symmetry postselection discards 0.956 of nominal shots; treat sector-filtered observables as diagnostic.

## Interpretation

If the step-0 echo is already low, initialization/readout/layout dominate. If step-0 is high but the curve decays quickly with echo steps, the loss is mostly circuit-depth and CZ scheduling. That is the point where a native fSWAP/CZ circuit rewrite is the right next lever.
