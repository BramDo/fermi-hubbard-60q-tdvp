# Fire Opal 120q Steps=30 Feasibility

Context: `120q / steps=30 / ibm_kingston / Fire Opal`.

This is a dry-run only. No hardware job was submitted.

## Resource Check

| metric | 120q/16 | 120q/30 dry-run |
|---|---:|---:|
| sites | 60 | 60 |
| qubits | 120 | 120 |
| total time | 3.2 | 6.0 |
| native two-qubit depth | 82 | 152 |
| native two-qubit gates | 4885 | 9057 |
| exported main depth | 321 | 601 |
| exported main two-qubit count | 9536 | 17880 |
| exported echo depth | 641 | 1201 |
| exported echo two-qubit count | 19072 | 35760 |
| main QASM size | 492675 chars | 919213 chars |
| echo QASM size | 985622 chars | 1842842 chars |
| main QASM parse | ok | ok |
| echo QASM parse | ok | ok |

## Interpretation

`120q / steps=30` is technically submit-ready from the repo side: the QASM files
export and parse correctly, and the Fire Opal plan is complete.

This is the paper-scale step count for the 60-site / 120-qubit route, but it
should be treated as a stress test. Based on 120q/16, the expected risk is:

- final echo return probably remains saturated at `0`
- symmetry-sector survival likely worsens beyond the 120q/16 discard rate
- readout/layout mismatch may still need a separate layout-matched diagnostic

The reason to run it is not that it should be cleaner than 16 steps. The reason
is that it directly tests whether the paper-scale circuit remains usable enough
to report charge/spin diagnostics on this setup.
