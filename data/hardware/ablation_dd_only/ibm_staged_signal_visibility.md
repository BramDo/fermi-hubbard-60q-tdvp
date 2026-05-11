# Signal Visibility Diagnostic

This diagnostic asks whether local observable structure is visible above shot noise.
It does not validate the Fermi-Hubbard dynamics by itself; it separates statistical visibility from mitigation-route systematics.

| metric | raw | readout corrected | ZNE readout | readout SNR | route spread | verdict |
|---|---:|---:|---:|---:|---:|---|
| charge_peak_abs_from_1 | 0.105713 | 0.103434 | None | 10.31 | 0.002279 | visible |
| charge_rms_from_1 | 0.054362 | 0.055681 | None | 32.31 | 0.001319 | visible |
| mean_double_occupancy | 0.203809 | 0.201863 | None | None | 0.001946 | hidden_or_marginal |
| nn_spin_corr_rms | 0.036115 | 0.038244 | None | None | 0.002129 | hidden_or_marginal |
| spin_peak_abs | 0.187500 | 0.188602 | None | 16.44 | 0.001102 | visible |
| spin_rms | 0.057465 | 0.057009 | None | 29.99 | 0.000456 | visible |
| staggered_spin_abs | 0.009733 | 0.012520 | None | 5.50 | 0.002787 | visible |
| total_charge_error_per_site | 0.050700 | 0.052246 | None | 30.44 | 0.001546 | visible |
| total_spin_abs_per_site | 0.001400 | 0.003174 | None | 1.82 | 0.001775 | hidden_or_marginal |

Interpretation:

- `visible`: the signal is above shot noise and larger than mitigation-route spread.
- `visible_with_route_systematics`: shot-noise visibility is good, but route spread is a sizable part of the signal.
- `statistically_visible_but_mitigation_limited`: shot noise is not the bottleneck; mitigation-route spread is.
- `hidden_or_marginal`: the selected metric is not clearly above shot noise.
