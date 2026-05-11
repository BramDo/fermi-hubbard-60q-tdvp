# Draft Paper Note

## Working Title

60-qubit Fermi-Hubbard local-observable experiment with ITensorMPS TDVP comparison

## Abstract Draft

We report a 60-qubit experimental snapshot of a one-dimensional Fermi-Hubbard
simulation on IBM superconducting hardware. The experiment targets 30 lattice
sites, 8 Trotter steps, and total evolution time `t = 1.6` in hopping units.
We analyze local material observables including spin-orbital occupations,
charge density, spin density, and onsite double occupancy. Hardware results
are compared with an ITensorMPS TDVP Hamiltonian reference up to bond dimension
`chi = 64`. The best hardware route uses dynamical decoupling, Pauli twirling,
and readout correction, reaching occupation RMSE 0.02061, charge RMSE 0.01471,
and spin RMSE 0.03850 against the chi64 TDVP reference. The chi64 TDVP run
took 821.277 seconds on the local CPU setup. We present this as a reproducible
engineering and validation snapshot, not as a quantum advantage claim.

## Current Evidence

- System: 60 qubits / 30 sites, 1D Fermi-Hubbard.
- Hardware backend: `ibm_kingston`.
- Evolution: 8 Trotter steps, `dt = 0.2`, total time `t = 1.6`.
- Mitigation: layout selection avoiding `[51,80,81,127,147]`, DD, twirling, readout correction.
- Best route: DD+twirling with readout-corrected observables.
- Classical reference: ITensorMPS TDVP chi64.

## Key Numbers

| quantity | value |
|---|---:|
| TDVP chi64 elapsed time | 821.277 s |
| IBM main job quantum seconds | about 2 s |
| hardware occupation RMSE vs chi64 | 0.02061 |
| hardware charge RMSE vs chi64 | 0.01471 |
| hardware spin RMSE vs chi64 | 0.03850 |
| TDVP chi32 -> chi64 occupation RMSE | 0.00054 |
| TDVP chi32 -> chi64 spin RMSE | 0.00107 |
| TDVP chi32 -> chi64 double occupancy RMSE | 0.01098 |

## Methods Draft

The quantum circuit uses the repository's `native-fswap-cz` 1D Fermi-Hubbard
construction. Hardware runs were submitted to IBM Runtime SamplerV2. Local
observables are reconstructed from saved bitstring counts, with independent
per-qubit readout correction calibrated from all-zero/all-one circuits.
Symmetry postselection is retained as a diagnostic but excluded from headline
claims when discard rates are high.

The classical reference uses ITensorMPS.jl with `Electron` sites and a
Hamiltonian OpSum containing onsite interaction and nearest-neighbor hopping
for up and down spins. TDVP is run with `nsite = 2`, cutoff `1e-10`, and
maximum bond dimension `chi = 64`.

## Limitations

- The TDVP reference is chi64, not the paper-grade chi4096 baseline.
- Double occupancy is less converged than occupations and spin from chi32 to chi64.
- This is a 60q/8 run, not a 120q/30-step or 62q/90-step paper-scale run.
- Runtime comparison uses saved local timings and IBM quantum seconds; it is
  not a full end-to-end cost comparison.

## Next Work

1. Run TDVP chi128 for the same 60q/8 config.
2. Add a smaller time-step TDVP check, for example `tdvp-time-step = 0.1`.
3. Re-run the best hardware route with higher shots if the classical reference stabilizes.
4. Prepare a concise forum post framed as a reproducibility/engineering snapshot.
