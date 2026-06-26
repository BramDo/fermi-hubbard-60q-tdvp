# Fire Opal 60q vs 120q hardware diagnostics

This is a hardware/noise stress-test comparison. It is not a TDVP accuracy
comparison and not a quantum-advantage claim.

All runs use Fire Opal QASM execution on `ibm_kingston`.

| diagnostic | 60q steps=8 | 60q steps=16 | 120q steps=8 |
|---|---:|---:|---:|
| evolution time `t` | 1.6 | 3.2 | 1.6 |
| native 2q depth | 42 | 82 | 42 |
| native 2q gates | 1241 | 2425 | 2501 |
| final echo return probability | 0.0009765625 | 0.0 | 0.0 |
| readout `p01` mean | 0.0001098633 | 0.0 | 0.0000264486 |
| readout `p01` max | 0.0065917969 | 0.0 | 0.0031738281 |
| readout `p10` mean | 0.0009487743 | 0.0017079350 | 0.0024186216 |
| readout `p10` max | 0.0332274615 | 0.0245158127 | 0.1077468631 |
| symmetry discard | 92.0% | 94.9% | 97.3% |
| readout-corrected total charge | 29.7285703454 | 29.6851108252 | 58.9569480966 |
| readout-corrected total spin | 0.0415531239 | 0.0338238589 | 0.8467901512 |
| raw total charge | 29.7033691406 | 29.6335449219 | 58.8063964844 |
| raw total spin | 0.0612792969 | 0.0456542969 | 0.9143066406 |

Readout hotspots in the 120q run:

| cbit | logical qubit | site | spin | `p10` | flag |
|---:|---:|---:|---|---:|---|
| 12 | 12 | 6 | down | 0.1077468631 | high_p10 |
| 19 | 19 | 9 | down | 0.0714675396 | high_p10 |

Interpretation:

- The 120q run completed and produced analyzable counts.
- Depth stayed the same as 60q/8, while two-qubit gate count roughly doubled.
- Readout `p01` remains low, but `p10` has two clear hotspots.
- Particle-sector leakage is worse: discard rises from 92.0% at 60q/8 to
  97.3% at 120q/8, so sector postselection is diagnostic-only.
- Total charge is near the expected scale of 60 particles, but biased low by
  about 1.04 particles.
- Total spin bias is much larger at 120q (`0.847`) than in the 60q runs.
- Exact echo return is zero and should not be used as a headline metric.

Next useful step:

For another 120q run, avoid or work around the two high-`p10` readout lines if
Fire Opal exposes enough layout control. Otherwise treat the current 120q run
as evidence that the circuit can execute at 120 qubits, but that readout
hotspots and particle-sector leakage are now the dominant diagnostics.
