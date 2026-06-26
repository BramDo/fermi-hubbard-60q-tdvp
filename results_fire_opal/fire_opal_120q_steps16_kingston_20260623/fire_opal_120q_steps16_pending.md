# Fire Opal 120q Steps=16 Pending

Context: `120q / steps=16 / ibm_kingston / Fire Opal`.

Submitted action IDs:

| group | action_id | latest status |
|---|---:|---|
| main | 2330697 | SUCCESS |
| readout | 2330698 | SUCCESS |
| echo | 2330699 | SUCCESS |

Dry-run and resource checks passed before submit:

- sites: `60`
- qubits: `120`
- steps: `16`
- shots per main/readout/echo circuit: `4096`
- native two-qubit depth: `82`
- native two-qubit gates: `4885`
- exported main QASM parse: `ok`
- exported echo QASM parse: `ok`
- exported main depth: `321`
- exported echo depth: `641`
- exported main two-qubit count: `9536`
- exported echo two-qubit count: `19072`

All actions are now successful. Retrieved Fire Opal payloads, wrote
`ibm_staged_raw_results.json`, ran `summarize_ibm_staged_results.py`, and
compared against the 120q/8 run in
`fire_opal_120q_steps16_vs_120q8.md`.
