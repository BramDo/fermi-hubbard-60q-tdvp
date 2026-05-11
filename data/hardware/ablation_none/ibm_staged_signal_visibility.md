# Signal Visibility Diagnostic

This diagnostic asks whether local observable structure is visible above shot noise.
It does not validate the Fermi-Hubbard dynamics by itself; it separates statistical visibility from mitigation-route systematics.

| metric | raw | readout corrected | ZNE readout | readout SNR | route spread | verdict |
|---|---:|---:|---:|---:|---:|---|
| charge_peak_abs_from_1 | 0.095703 | 0.124438 | None | 11.41 | 0.028735 | visible |
| charge_rms_from_1 | 0.060835 | 0.064285 | None | 36.85 | 0.003450 | visible |
| mean_double_occupancy | 0.198242 | 0.195824 | None | None | 0.002418 | hidden_or_marginal |
| nn_spin_corr_rms | 0.040708 | 0.042879 | None | None | 0.002171 | hidden_or_marginal |
| spin_peak_abs | 0.207764 | 0.208777 | None | 17.72 | 0.001013 | visible |
| spin_rms | 0.062993 | 0.062541 | None | 32.20 | 0.000452 | visible |
| staggered_spin_abs | 0.003874 | 0.006883 | None | 3.06 | 0.003010 | visible |
| total_charge_error_per_site | 0.058496 | 0.061070 | None | 36.52 | 0.002574 | visible |
| total_spin_abs_per_site | 0.002962 | 0.006016 | None | 3.60 | 0.003054 | visible_with_route_systematics |

Interpretation:

- `visible`: the signal is above shot noise and larger than mitigation-route spread.
- `visible_with_route_systematics`: shot-noise visibility is good, but route spread is a sizable part of the signal.
- `statistically_visible_but_mitigation_limited`: shot noise is not the bottleneck; mitigation-route spread is.
- `hidden_or_marginal`: the selected metric is not clearly above shot noise.
