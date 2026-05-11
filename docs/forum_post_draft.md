# Forum Post Draft

Title idea:

```text
60-qubit Fermi-Hubbard snapshot: IBM hardware observables vs ITensorMPS TDVP
```

Post:

```text
I have been working on a compact reproduction-style 1D Fermi-Hubbard experiment
inspired by the recent Q-CTRL practical quantum advantage discussion, but with
much more conservative claims.

Current setup:

- 60 qubits / 30 sites
- 8 Trotter steps, dt = 0.2, total time t = 1.6
- IBM ibm_kingston hardware
- local observables: n_up, n_down, charge, spin, double occupancy
- mitigation routes: DD, twirling, readout correction, symmetry diagnostics
- classical reference: ITensorMPS TDVP through chi64

The best hardware route so far is DD + twirling + readout-corrected local
observables. Against the ITensorMPS TDVP chi64 reference:

- occupation RMSE: 0.02061
- charge RMSE: 0.01471
- spin RMSE: 0.03850

The chi64 TDVP reference took 821.277 seconds on the local CPU setup. The IBM
main job reports about 2 quantum seconds. I am not calling this quantum
advantage: chi64 is not chi4096, the run is 60q/8 rather than 120q/30, and
end-to-end timing/cost needs to be treated carefully.

What I think is useful here is the workflow:

1. do not use exact bitstring echo return as the headline metric;
2. compare local material observables directly;
3. keep symmetry postselection diagnostic-only when discard rates are high;
4. run a TDVP chi ladder and state convergence limits explicitly.

The next step is chi128 and a TDVP time-step check. Feedback welcome,
especially on whether the observable set and TDVP convergence checks are
sufficient for a small reproducibility note.
```
