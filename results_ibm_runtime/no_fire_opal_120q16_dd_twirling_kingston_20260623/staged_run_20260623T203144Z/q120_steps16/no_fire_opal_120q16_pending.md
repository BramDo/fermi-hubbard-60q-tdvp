# No-Fire-Opal 120q/16 IBM Runtime Pending

Context: `120q / steps=16 / ibm_kingston / IBM Runtime`, without Fire Opal.

Mitigation/correction stack:

- layout selection: enabled
- dynamical decoupling: `XY4`, `alap`
- Pauli twirling: enabled, `8` randomizations
- readout correction: enabled
- decay/echo diagnostic: enabled, final echo only

Submitted Runtime jobs:

| group | job_id | latest status |
|---|---|---|
| main | d8teqjkbp3hs7384evqg | DONE |
| readout | d8teql4bp3hs7384evtg | DONE |
| echo | d8teqplbh0os73eph2k0 | DONE |

Transpiled circuit diagnostics:

| group | depth | two-qubit count | two-qubit depth |
|---|---:|---:|---:|
| main | 4333 | 22859 | 1729 |
| echo | 8283 | 39325 | 3314 |

Interpretation before results:

This is the right non-Fire-Opal A/B test against Fire Opal `120q/16`, but the
transpiled IBM Runtime circuits are much deeper than the Fire Opal QASM route.
Expect more noise. The useful comparison is whether DD/twirling/readout/decay
can recover global charge/spin despite that depth.

Summary and comparison completed. See:

- `ibm_staged_summary.md`
- `no_fire_opal_120q16_vs_fire_opal.md`
