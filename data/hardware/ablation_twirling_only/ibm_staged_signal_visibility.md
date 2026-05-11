# Signal Visibility Diagnostic

This diagnostic asks whether local observable structure is visible above shot noise.
It does not validate the Fermi-Hubbard dynamics by itself; it separates statistical visibility from mitigation-route systematics.

| metric | raw | readout corrected | ZNE readout | readout SNR | route spread | verdict |
|---|---:|---:|---:|---:|---:|---|
| charge_peak_abs_from_1 | 0.041260 | 0.040923 | None | 5.46 | 0.000336 | visible |
| charge_rms_from_1 | 0.017675 | 0.018959 | None | 9.64 | 0.001285 | visible |
| mean_double_occupancy | 0.217660 | 0.215359 | None | None | 0.002301 | hidden_or_marginal |
| nn_spin_corr_rms | 0.047873 | 0.051040 | None | None | 0.003168 | hidden_or_marginal |
| spin_peak_abs | 0.199951 | 0.199560 | None | 19.97 | 0.000391 | visible |
| spin_rms | 0.059702 | 0.059614 | None | 30.09 | 0.000088 | visible |
| staggered_spin_abs | 0.015698 | 0.020089 | None | 9.16 | 0.004391 | visible |
| total_charge_error_per_site | 0.009823 | 0.011089 | None | 7.04 | 0.001267 | visible |
| total_spin_abs_per_site | 0.001473 | 0.004304 | None | 2.80 | 0.002831 | visible_with_route_systematics |

Interpretation:

- `visible`: the signal is above shot noise and larger than mitigation-route spread.
- `visible_with_route_systematics`: shot-noise visibility is good, but route spread is a sizable part of the signal.
- `statistically_visible_but_mitigation_limited`: shot noise is not the bottleneck; mitigation-route spread is.
- `hidden_or_marginal`: the selected metric is not clearly above shot noise.
