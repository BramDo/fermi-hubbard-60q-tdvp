# Claim Boundaries

This repository is a 60q/8 experimental snapshot, not a full reproduction of
arXiv:2605.04025.

Allowed wording:

- "60-qubit 1D Fermi-Hubbard hardware run."
- "Local material/spin observables compared with ITensorMPS TDVP."
- "TDVP chi64 took 821.277 s for this 60q/8 case on the local CPU setup."
- "The best hardware profile is readout-corrected DD+twirling."
- "Occupation and spin observables are near-stable from chi32 to chi64."

Avoid:

- "Quantum advantage."
- "Practical quantum advantage."
- "Paper-grade validation."
- "Reproduced Q-CTRL."
- "Correct physical dynamics proven by echo return."
- "TDVP chi4096 baseline."

Current strongest quantitative statement:

```text
For 60q/8, the readout-corrected DD+twirling hardware route has occupation
RMSE 0.02061, charge RMSE 0.01471, and spin RMSE 0.03850 against an
ITensorMPS TDVP chi64 Hamiltonian reference. The chi64 TDVP run took
821.277 s, while the IBM main job used about 2 quantum seconds.
```
