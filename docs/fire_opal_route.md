# Fire Opal QASM route

This is an opt-in execution path for the 60q/8 Fermi-Hubbard circuit. It does
not change the saved IBM Runtime/DD/twirling artifacts and does not use the
Frontier diagnostic route.

The runner exports OpenQASM 2 circuits, then optionally submits those QASM
strings through Q-CTRL Fire Opal:

- `main`: the staged 60q Fermi-Hubbard circuit.
- `readout`: all-0 and all-1 calibration circuits for the existing local
  readout correction path.
- `echo`: the final echo circuit used by the existing decay-recovery path.

By default the QASM export uses a qelib-compatible `u1/u2/u3/cx/measure` basis.
That avoids leaving custom Qiskit gates such as `xx_plus_yy`, `rzz`, or `swap`
in the submitted QASM.

## Credentials

For submission, credentials are read at runtime in this order:

1. `IBM_CLOUD_API_KEY` and `IBM_QUANTUM_CRN` environment variables.
2. `~/.qiskit/qiskit-ibm.json`, default account `default-ibm-cloud`.

The token and CRN are not written to repo artifacts. If `QCTRL_API_KEY` is set,
the runner also calls `fireopal.authenticate_qctrl_account`; otherwise Fire
Opal can use its normal authentication flow. On this machine the wrapper also
passes the local Fire Opal notebook through `--qctrl-notebook`; the runner reads
the Q-CTRL API key from that notebook in memory and does not write it to
artifacts.

## Setup

On this machine the wrapper prefers the known WSL Qiskit environment:

```bash
/home/bram/.venvs/qiskit/bin/python
```

That environment already contains Fire Opal, Qiskit, and
`qiskit-ibm-runtime`. If that environment is unavailable, the Fire Opal
dependency set can be installed separately from the base repo environment:

```bash
python -m pip install -r requirements-fire-opal.txt
```

The dry-run export below does not require Fire Opal to be installed; it only
needs the base Qiskit environment.

## Dry run and QASM export

```bash
scripts/run_fire_opal_60q.sh
```

Expected outputs:

- `results_fire_opal/fire_opal_60q_steps8/stage_plan.json`
- `results_fire_opal/fire_opal_60q_steps8/fire_opal_plan.json`
- `results_fire_opal/fire_opal_60q_steps8/fire_opal_qasm_manifest.json`
- `results_fire_opal/fire_opal_60q_steps8/qasm/*.qasm`

## Submit

Submit all groups:

```bash
scripts/run_fire_opal_60q.sh --submit
```

Submit only the main circuit as a smoke test:

```bash
scripts/run_fire_opal_60q.sh --submit --only-group main
```

Wait for results and convert the Fire Opal payload into the existing raw-result
shape:

```bash
scripts/run_fire_opal_60q.sh --submit --wait
python summarize_ibm_staged_results.py \
  --run-dir results_fire_opal/fire_opal_60q_steps8 \
  --reference-observables data/reference/itensormps_tdvp_chi64/itensormps_tdvp_observables.json
```

The comparison should still be read with the same claim boundary as the saved
IBM run: small exact-system validation comes first, and the 60q hardware route
is an execution/mitigation comparison rather than a standalone proof of the
Fermi-Hubbard physics.

## References

- Q-CTRL Fire Opal IBM Quantum getting-started notebook:
  <https://docs.q-ctrl.com/fire-opal/discover/start-using/get-started-with-fire-opal-on-ibm-quantum>
- IBM Quantum guide for Q-CTRL Fire Opal Performance Management:
  <https://quantum.cloud.ibm.com/docs/en/guides/q-ctrl-performance-management>
