# ITensorMPS TDVP chi64 comparison - 60q/8

Reference: `results_itensormps_tdvp_q60_steps8_chi64/itensormps_tdvp_observables.json`.

TDVP: maxdim=64, observed maxlinkdim=64, cutoff=1e-10, tdvp dt=0.2, elapsed=821.277 s.
Prior IBM main job `d80f1i7mrars73d983e0` used about 2 quantum seconds; chi64 TDVP elapsed / QPU seconds = 410.6x.

This is a stronger low-chi reference than chi32, but still not paper-grade chi4096. The chi32->chi64 line is the current convergence warning.

| comparison | score | occ RMSE | charge RMSE | spin RMSE | double RMSE | total charge err |
|---|---:|---:|---:|---:|---:|---:|
| ITensorMPS TDVP chi32 vs chi64 | 0.00210 | 0.00054 | 0.00000 | 0.00107 | 0.01098 | 0.00000 |
| quimb staged-circuit MPS chi128 vs ITensorMPS TDVP chi64 | 0.00757 | 0.01146 | 0.00117 | 0.02288 | 0.00992 | -0.00000 |
| ITensorMPS TDVP chi16 vs chi64 | 0.01149 | 0.01348 | 0.00000 | 0.02697 | 0.02849 | -0.00000 |
| hardware:readout_corrected vs ITensorMPS TDVP chi64 | 0.01893 | 0.02061 | 0.01471 | 0.03850 | 0.03357 | -0.16589 |
| hardware:raw vs ITensorMPS TDVP chi64 | 0.02055 | 0.02191 | 0.01837 | 0.03979 | 0.03396 | -0.26807 |
| hardware:symmetry_raw vs ITensorMPS TDVP chi64 | 0.03074 | 0.03834 | 0.04095 | 0.06484 | 0.04033 | -0.00000 |
| hardware:symmetry_readout_corrected vs ITensorMPS TDVP chi64 | 0.03126 | 0.03784 | 0.04045 | 0.06396 | 0.04070 | 0.10650 |

CSV: `results_ibm_staged/itensormps_tdvp_chi64_compare_60q8_20260511.csv`
