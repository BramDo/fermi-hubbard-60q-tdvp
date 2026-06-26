# 60q Fermi-Hubbard Hardware/TDVP Snapshot

This repository is a compact, reproducible snapshot of the latest 60-qubit
1D Fermi-Hubbard experiment series.

It deliberately excludes the earlier 20q/40q/toy exploration runs. The focus is
one current case:

- 60 qubits / 30 sites
- 8 Trotter steps, `dt = 0.2`, total time `t = 1.6`
- IBM `ibm_kingston` hardware data
- DD/twirling mitigation ablation
- local occupation/charge/spin/double-occupancy observables
- ITensorMPS TDVP references through `chi=64`

## Main Result

Against the current ITensorMPS TDVP `chi=64` reference, the best hardware route
is the DD+twirling run with readout-corrected observables:

| comparison | occupation RMSE | charge RMSE | spin RMSE | score |
|---|---:|---:|---:|---:|
| hardware readout-corrected vs TDVP chi64 | 0.02061 | 0.01471 | 0.03850 | 0.01893 |
| TDVP chi32 vs chi64 | 0.00054 | 0.00000 | 0.00107 | 0.00210 |

The `chi64` TDVP run took `821.277 s` on the local CPU setup. The corresponding
IBM main job used about `2` quantum seconds. This is a runtime separation, not
a quantum advantage claim.

## Claim Boundary

This repository does **not** claim practical quantum advantage.

What it supports:

- A 60q hardware pipeline for a 1D Fermi-Hubbard material/spin simulation.
- Paper-style local observable comparison against ITensorMPS TDVP.
- Evidence that TDVP is already minutes-scale for this 60q/8 case.
- Evidence that occupation and spin observables are nearly stable from chi32 to chi64.

What it does not yet support:

- Paper-grade `chi=4096` TDVP validation.
- A 120q / 30-step reproduction of the Q-CTRL paper.
- A claim that exact bitstring echo return validates physical Hubbard dynamics.
- A claim that the hardware result is economically or practically advantageous.

## Repository Layout

```text
data/hardware/baseline_dd_twirling/     IBM 60q/8 DD+twirling run
data/hardware/ablation_twirling_only/   IBM 60q/8 twirling-only run
data/hardware/ablation_dd_only/         IBM 60q/8 DD-only run
data/hardware/ablation_none/            IBM 60q/8 no-DD/no-twirling run
data/reference/quimb_mps_chi128/        staged-circuit MPS reference
data/reference/itensormps_tdvp_chi32/   Hamiltonian TDVP chi32 reference
data/reference/itensormps_tdvp_chi64/   Hamiltonian TDVP chi64 reference
data/analysis/                          comparison tables and summaries
docs/                                   paper and forum drafts
scripts/                                setup and reproduction commands
```

## Setup

Python:

```bash
scripts/setup_python.sh
```

Julia:

```bash
scripts/setup_julia.sh
```

The scripts create local project environments. No pre-existing project-specific
Qiskit environment is required.

## Reproduce Saved Analysis

This uses the saved IBM counts in `data/hardware/.../ibm_staged_raw_results.json`;
it does not submit new quantum jobs.

```bash
scripts/recompute_saved_analysis.sh
```

## Recompute TDVP

The chi64 TDVP reference is already included. To recompute it:

```bash
scripts/run_tdvp_chi64.sh
```

Expect this to take around 15 minutes on the original local CPU setup.

## Submit A New IBM Run

This requires IBM Quantum credentials configured for `qiskit-ibm-runtime`.
By default the script prints a dry run. Pass `--submit` to actually submit.

```bash
scripts/run_hardware_60q_kingston.sh
scripts/run_hardware_60q_kingston.sh --submit
```

## Prepare A Fire Opal QASM Run

The Q-CTRL Fire Opal route is opt-in and separate from the saved IBM/DD/twirling
artifacts. By default it only exports parse-checked OpenQASM 2 files and a
manifest; pass `--submit` to call Fire Opal.

```bash
scripts/run_fire_opal_60q.sh
scripts/run_fire_opal_60q.sh --submit
```

On this machine the wrapper prefers `/home/bram/.venvs/qiskit/bin/python`,
which already has Fire Opal installed. For submission, the runner uses
`IBM_CLOUD_API_KEY`/`IBM_QUANTUM_CRN` if set, otherwise it reads
`~/.qiskit/qiskit-ibm.json` account `default-ibm-cloud`. Credentials are not
written to artifacts. See `docs/fire_opal_route.md`.

## Current Artifacts

- `data/analysis/itensormps_tdvp_chi64_compare_60q8_20260511.md`
- `data/analysis/mitigation_ablation_60q8_kingston_20260510.md`
- `docs/paper_draft.md`
- `docs/forum_post_draft.md`
