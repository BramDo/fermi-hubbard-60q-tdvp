# 120q / 60-site / 30-step Majorana benchmark summary

This note records the small, linkable benchmark used in the Quantum Computing
StackExchange discussion about practical time-to-answer for a specific
Fermi-Hubbard observable. It is intentionally narrower than the full Q-CTRL
claim: it compares one local reproduction point and one Majorana Propagation
observable against a local chi256 MPS reference.

## Task

- Model: 1D Fermi-Hubbard chain.
- Size: 60 sites, 120 fermionic modes / qubits.
- Parameters: `U=-2`, final model time `t=6`.
- Digital evolution: 30 Trotter steps.
- Hardware route: IBM/Q-CTRL Fire Opal run on `ibm_kingston`.
- Classical tensor reference: local quimb MPS with max bond `chi=256`.
- Majorana route: separate `qctrl-hubbard-majorana-laptop` Majorana
  Propagation baseline.

## Timings

| method | wall time | note |
|---|---:|---|
| Fire Opal estimated main + readout circuit time | 33.148928 s | hardware execution proxy from the local run |
| MPS chi256 reference | 9033 s | end-to-end wall time, 2:30:33 |
| Majorana Propagation cutoff 2 | 20.96 s | fast, but inaccurate for mean double occupancy |
| Majorana Propagation cutoff 4 | 1153.51 s | accurate for mean double occupancy in this test |

Speedups against the chi256 wall time:

| method | speedup vs chi256 |
|---|---:|
| Fire Opal estimated main + readout | 272.50x |
| Majorana Propagation cutoff 2 | 430.96x |
| Majorana Propagation cutoff 4 | 7.83x |

Relative to the 33.148928 s Fire Opal timing proxy:

| Majorana run | relative time |
|---|---:|
| cutoff 2 | 0.63x Fire Opal estimate |
| cutoff 4 | 34.80x Fire Opal estimate |

## Observable accuracy

The Majorana comparison here is for mean double occupancy only. It does not
replace the broader charge/spin/local-observable RMSE comparison produced by the
MPS and hardware summaries.

| method | estimate | absolute error vs chi256 mean double occupancy |
|---|---:|---:|
| MPS chi256 | 0.2090977231 | reference |
| Majorana Propagation cutoff 2 | 0.2473305908 | 0.0382328677 |
| Majorana Propagation cutoff 4 | 0.2086139231 | 0.0004838001 |
| hardware raw | 0.2286254883 | 0.0195277651 |
| hardware readout corrected | 0.2306772151 | 0.0215794919 |

## Interpretation

Majorana Propagation is a serious classical competitor for selected observables.
The aggressive cutoff-2 run is in the same time range as the hardware execution
proxy, and is even faster in this implementation, but it is visibly inaccurate
for mean double occupancy. The cutoff-4 run is accurate for this observable, but
takes about 19 minutes on the laptop implementation.

The practical point is therefore about time-to-answer, not an absolute
impossibility result. If the correct truncation cutoff is not known in advance,
the classical workflow includes a convergence/tuning step. For this local
120-qubit / 60-site / 30-step instance, the quantum hardware route gives a
usable full-instance estimate quickly, while the classical Majorana shortcut
needs validation to know which cutoff is trustworthy.

This should be stated narrowly:

> The quantum processor does not prove that no classical method can handle this
> task. But for this instance and observable, the quantum route may have a better
> practical time-to-answer than a classical approximation whose accuracy depends
> on an unknown truncation parameter.

## Caveats

- The chi256 MPS reference is not a strict convergence proof; the observed max
  bond still hits the requested cap.
- The Majorana route evaluates one selected observable in the Heisenberg
  picture, not the full local charge/spin profile.
- The local hardware run used 4096 main shots, whereas the Q-CTRL paper reports
  20000 shots per circuit for the corresponding large experiment.
- The local comparison is a poor-man's overlap with the paper-scale benchmark,
  not a full reproduction of the headline Q-CTRL quantum-advantage claim.
