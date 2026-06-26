# Fire Opal 120q Steps=30 Partial Submit

Context: `120q / steps=30 / ibm_kingston / Fire Opal`.

This hardware submission is partially started.

## Submitted

| group | action_id | status |
|---|---:|---|
| main | 2330700 | SUCCESS |
| readout | 2330730 | SUCCESS |
| echo | 2330731 | FAILURE |

## Blocker

The Fire Opal submit stopped while submitting `readout` because the Q-CTRL API
daily call limit was reached:

Initial blocker:

`You have exceeded the maximum number of API calls per day.`

After the daily limit reset, readout and echo were submitted. Readout succeeded.
Echo failed because it exceeded the Fire Opal multiqubit-gate limit:

`Number of multiqubit gates 36,002 exceeds the maximum allowed 20,000.`

The main/readout partial result was retrieved and summarized. Full final-echo
comparison is unavailable for this exact `steps=30` echo circuit.

## Resume Route

The runner was made resume-safe after this partial submit. It now preserves
existing submitted groups in `fire_opal_submitted_jobs.json` and skips groups
that already have a submitted action.

The resume command used after the Q-CTRL daily limit reset was:

```bash
wsl -e /home/bram/.venvs/qiskit/bin/python fire_opal_fermi_hubbard_runner.py \
  --outdir results_fire_opal \
  --run-name fire_opal_120q_steps30_kingston_20260623 \
  --backend ibm_kingston \
  --qubits 120 \
  --steps 30 \
  --shots 4096 \
  --readout-cal-shots 4096 \
  --echo-policy final \
  --qctrl-notebook /mnt/c/Users/Lenna/SynologyDrive/stackexchange/get-started-with-fire-opal-on-ibm-quantum.ipynb \
  --submit \
  --only-group readout,echo
```

Main/readout were retrieved with partial retrieval and summarized. See:

- `ibm_staged_summary.md`
- `fire_opal_120q_steps30_partial_vs_prior.md`

## Dry-Run Sanity

- main QASM parse: ok
- readout QASM parse: ok
- echo QASM parse: ok
- exported main depth: `601`
- exported echo depth: `1201`
- exported main two-qubit count: `17880`
- exported echo two-qubit count: `35760`
