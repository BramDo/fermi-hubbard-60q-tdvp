# Fire Opal 120q steps=8 dry-run

Status: dry-run complete. No hardware job was submitted.

Configuration:

- backend target: `ibm_kingston`
- qubits: `120`
- sites: `60`
- Trotter steps: `8`
- evolution time: `t = 1.6`
- shots per main circuit: `4096`

QASM checks:

| group | role | parse ok | QASM chars | exported depth |
|---|---|---:|---:|---:|
| main | main | true | 248939 | 161 |
| readout | readout_all0 | true | 4063 | 1 |
| readout | readout_all1 | true | 6353 | 2 |
| echo | echo | true | 495782 | 321 |

Resource estimate:

- native two-qubit depth: `42`
- native two-qubit gates: `2501`
- readout calibration circuits: `2`
- echo circuits: `5`

Comparison to previous dry/hardware routes:

| route | qubits | steps | native 2q depth | native 2q gates | main exported depth |
|---|---:|---:|---:|---:|---:|
| 60q steps=8 | 60 | 8 | 42 | 1241 | 161 |
| 60q steps=16 | 60 | 16 | 82 | 2425 | 321 |
| 120q steps=8 | 120 | 8 | 42 | 2501 | 161 |

Interpretation:

Going from 60q to 120q at the same step count doubles the number of native
two-qubit gates but does not increase the native two-qubit depth in this
resource model. That is exactly the point of the 1D snake/fSWAP construction:
width increases gate count, while depth is controlled by the number of Trotter
steps.

Next step, if submitted to hardware, should be treated as a noise/readout/sector
stress test first. Without a matching 120q reference, the useful diagnostics are
readout calibration, total charge/spin, sector leakage, local charge profile,
and echo diagnostics, not TDVP accuracy.
