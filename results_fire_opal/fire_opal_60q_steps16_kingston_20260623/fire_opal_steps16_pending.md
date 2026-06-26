# Fire Opal 60q steps=16 hardware run

Status: submitted, pending.

- backend: `ibm_kingston`
- main action: `2330689`
- readout action: `2330690`
- echo action: `2330691`
- run directory: `results_fire_opal/fire_opal_60q_steps16_kingston_20260623`

Circuit checks:

- main QASM parse: `true`
- readout QASM parse: `true`
- echo QASM parse: `true`
- main exported depth: `321`
- echo exported depth: `641`

Retrieve when ready:

```bash
/home/bram/.venvs/qiskit/bin/python retrieve_fire_opal_results.py \
  --run-dir results_fire_opal/fire_opal_60q_steps16_kingston_20260623 \
  --qctrl-notebook /mnt/c/Users/Lenna/SynologyDrive/stackexchange/get-started-with-fire-opal-on-ibm-quantum.ipynb
```

Without a steps=16 TDVP reference, compare first as a hardware/stability
diagnostic against the steps=8 Fire Opal run: readout calibration, total charge,
total spin, sector discard rate, final echo return, and raw/readout-corrected
observable summaries.
