# ITensorMPS TDVP Reference Summary

Hamiltonian TDVP reference for the 1D Fermi-Hubbard model using `Electron` sites.
This is closer to the paper-style classical route than the staged-circuit quimb reference, but it is paper-grade only after convergence is demonstrated.

| maxdim | observed maxlinkdim | cutoff | tdvp dt | elapsed s | occupation RMSE vs previous | JSON |
|---:|---:|---:|---:|---:|---:|---|
| 64 | 64 | 1.000e-10 | 0.20000000000000001 | 821.277 |  | `results_itensormps_tdvp_q60_steps8_chi64/itensormps_tdvp_observables.json` |
