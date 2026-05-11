# ITensorMPS TDVP chi32 comparison - 60q/8

Reference: `results_itensormps_tdvp_q60_steps8_chi32/itensormps_tdvp_observables.json`.

TDVP: maxdim=32, observed maxlinkdim=32, cutoff=1e-10, tdvp dt=0.2, elapsed=571.847 s.

This is still a low-chi TDVP reference, not paper-grade chi4096.

| comparison | score | occ RMSE | charge RMSE | spin RMSE | double RMSE | total charge err |
|---|---:|---:|---:|---:|---:|---:|
| ITensorMPS TDVP chi16 vs chi32 | 0.00946 | 0.01307 | 0.00000 | 0.02614 | 0.01754 | -0.00000 |
| quimb staged-circuit MPS chi128 vs ITensorMPS TDVP chi32 | 0.00953 | 0.01178 | 0.00117 | 0.02353 | 0.02071 | -0.00000 |
| hardware:readout_corrected vs ITensorMPS TDVP chi32 | 0.02069 | 0.02076 | 0.01471 | 0.03883 | 0.04357 | -0.16589 |
| hardware:raw vs ITensorMPS TDVP chi32 | 0.02229 | 0.02210 | 0.01837 | 0.04021 | 0.04381 | -0.26807 |
| hardware:symmetry_raw vs ITensorMPS TDVP chi32 | 0.03233 | 0.03841 | 0.04095 | 0.06500 | 0.04964 | -0.00000 |
| hardware:symmetry_readout_corrected vs ITensorMPS TDVP chi32 | 0.03284 | 0.03789 | 0.04045 | 0.06407 | 0.05001 | 0.10650 |

CSV: `results_ibm_staged/itensormps_tdvp_chi32_compare_60q8_20260511.csv`
