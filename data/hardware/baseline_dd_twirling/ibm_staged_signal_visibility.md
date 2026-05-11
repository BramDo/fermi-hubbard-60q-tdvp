# Signal Visibility Diagnostic

This diagnostic asks whether local observable structure is visible above shot noise.
It does not validate the Fermi-Hubbard dynamics by itself; it separates statistical visibility from mitigation-route systematics.

| metric | raw | readout corrected | ZNE readout | readout SNR | route spread | verdict |
|---|---:|---:|---:|---:|---:|---|
| charge_peak_abs_from_1 | 0.043213 | 0.039180 | None | 4.75 | 0.004033 | visible |
| charge_rms_from_1 | 0.018369 | 0.014712 | None | 7.54 | 0.003657 | visible |
| mean_double_occupancy | 0.215666 | 0.215839 | None | None | 0.000174 | hidden_or_marginal |
| nn_spin_corr_rms | 0.049597 | 0.051741 | None | None | 0.002145 | hidden_or_marginal |
| spin_peak_abs | 0.187744 | 0.185136 | None | 18.23 | 0.002608 | visible |
| spin_rms | 0.057492 | 0.056986 | None | 28.14 | 0.000506 | visible |
| staggered_spin_abs | 0.020768 | 0.016730 | None | 6.28 | 0.004038 | visible |
| total_charge_error_per_site | 0.008936 | 0.005530 | None | 3.92 | 0.003406 | visible_with_route_systematics |
| total_spin_abs_per_site | 0.000326 | 0.000701 | None | 0.73 | 0.000375 | hidden_or_marginal |

Interpretation:

- `visible`: the signal is above shot noise and larger than mitigation-route spread.
- `visible_with_route_systematics`: shot-noise visibility is good, but route spread is a sizable part of the signal.
- `statistically_visible_but_mitigation_limited`: shot noise is not the bottleneck; mitigation-route spread is.
- `hidden_or_marginal`: the selected metric is not clearly above shot noise.
