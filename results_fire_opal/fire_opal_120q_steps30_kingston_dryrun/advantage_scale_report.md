# Advantage-Scale 1D Fermi-Hubbard Scaffold

This is a paper-scale configuration file and resource report, not a local advantage claim.

## Configuration

- sites L: 60
- qubits: 120
- Trotter steps: 30
- dt: 0.2
- total simulated time: 6
- U/th: -2
- shots per circuit: 4096
- circuit family: native-fswap-cz
- active Pauli twirls: 0
- vacancy site: None

## Mitigation / Suppression Stack

- layout selection: False
- dynamical decoupling: False (XY4, alap)
- Pauli gate twirling: False (10 randomizations)
- zero-noise extrapolation: False ([1, 3], linear, global)
- readout correction: True (4096 shots per all-0/all-1 calibration)
- decay recovery: True (confidence 0.5)
- symmetry post-selection: False (available, not used for headline by default)
- mitigation manifest: `mitigation_manifest.json`

## Paper Native Resource Estimate

- two-qubit depth: 152
- two-qubit gates: 9057
- paper QPU main-circuit time: 2m46s
- paper QPU time with readout/decay characterization: 4m25s
- readout calibration circuits: 2
- decay echo circuits: 16
- total readout calibration shots: 8192

## Framing

For the Q-CTRL widest run, the paper reports TDVP chi=4096 agreement near 1 percent RMSE up to about t=5.2, then divergence where correctness is explicitly indeterminate. This scaffold keeps that boundary explicit.

A real practical-advantage experiment would still need hardware execution, runtime error suppression, and a TDVP or equivalent classical baseline.
