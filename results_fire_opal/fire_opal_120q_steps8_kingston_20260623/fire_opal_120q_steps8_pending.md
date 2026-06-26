# Fire Opal 120q steps=8 hardware run

Status: submitted, pending.

- backend: `ibm_kingston`
- main action: `2330694`
- readout action: `2330695`
- echo action: `2330696`
- run directory: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623`

Circuit checks:

- main QASM parse: `true`
- readout QASM parse: `true`
- echo QASM parse: `true`
- main exported depth: `161`
- echo exported depth: `321`
- native two-qubit depth: `42`
- native two-qubit gates: `2501`

Retrieve when ready:

```bash
/home/bram/.venvs/qiskit/bin/python retrieve_fire_opal_results.py \
  --run-dir results_fire_opal/fire_opal_120q_steps8_kingston_20260623 \
  --qctrl-notebook /mnt/c/Users/Lenna/SynologyDrive/stackexchange/get-started-with-fire-opal-on-ibm-quantum.ipynb
```

Until a matching 120q reference exists, interpret this as a hardware/noise
stress test: readout calibration, total charge/spin, sector leakage, local
charge profile, and echo diagnostics.
