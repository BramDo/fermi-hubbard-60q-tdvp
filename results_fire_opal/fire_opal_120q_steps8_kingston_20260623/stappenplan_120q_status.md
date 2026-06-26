# Stappenplan 120q status

Context: `120q / steps=8 / ibm_kingston / Fire Opal`.

This is a hardware/noise investigation, not a TDVP accuracy claim.

## 1. Analyseer 120q/8 per site

Done.

Artifacts:

- `ibm_staged_site_spin_bias.csv`
- `fire_opal_main_layout_readout_risk.csv`
- `ibm_staged_summary.md`
- `fire_opal_60q_vs_120q_hardware.md`

Headline diagnostics:

- total charge: `58.9569480966`, expected about `60`
- total charge error: `-1.0430519034`
- total spin: `0.8467901512`, expected about `0`
- total spin per site: `0.0141131692`
- mean absolute site spin: `0.0490247389`
- symmetry discard: `97.3%`

Largest readout-corrected site spin imbalances:

| site | spin | charge | note |
|---:|---:|---:|---|
| 1 | +0.3739129009 | 1.0240363179 | largest positive spin bias |
| 58 | -0.2381775985 | 0.9981505265 | largest negative spin bias |
| 12 | +0.2344193892 | 0.7226118608 | also has high main-layout readout risk |
| 5 | +0.1679875608 | 1.0483586546 | positive bias |
| 19 | +0.1468086076 | 0.9636604942 | positive bias |

The spin bias is not only a two-qubit readout-hotspot problem. It is spread
over the chain, with a few large local contributors.

## 2. Check readout hotspots and layout control

Done.

Important finding: the current Fire Opal QASM route does not use the same layout
for the main circuit and the readout calibration circuits.

The two readout-calibration hotspots previously flagged were:

| cbit | site | spin | readout-calibration `p10` |
|---:|---:|---|---:|
| 12 | 6 | down | 0.1077468631 |
| 19 | 9 | down | 0.0714675396 |

But those are from the readout-calibration layout, not the main circuit layout.
For the main circuit, the same logical qubits map to:

| logical qubit | main physical qubit | main `measure` | main `measure_2` |
|---:|---:|---:|---:|
| 12 | 105 | 0.0047607422 | 0.0061035156 |
| 19 | 148 | 0.0035400391 | 0.0012207031 |

So directly avoiding logical/cbit `12` and `19` would not address the main
circuit readout risk.

Worst main-layout readout-risk qubits are instead:

| logical qubit | physical qubit | site | spin | max readout metric |
|---:|---:|---:|---|---:|
| 24 | 153 | 12 | down | 0.2917480469 |
| 6 | 121 | 3 | up | 0.2841796875 |
| 16 | 127 | 8 | down | 0.2290039062 |
| 66 | 85 | 33 | up | 0.2045898438 |
| 32 | 113 | 16 | down | 0.1594238281 |

Fire Opal `execute` exposes only `run_options` for IBM `session_id` and
`job_tags`; this local API does not expose an `avoid_qubits` or fixed-layout
parameter.

## 3. Rerun 120q/8 with better layout/readout

Do not rerun the identical `ibm_kingston` path yet.

The current issue is not just "avoid cbit 12 and 19"; it is that our local
readout-calibration circuits are layout-mismatched relative to the main Fire
Opal circuit. A better 120q/8 run should use one of these routes:

1. Ask Fire Opal/Q-CTRL for a way to constrain or reuse the main layout for
   readout calibration circuits.
2. Add a repo-side analysis path that uses Fire Opal's returned main-circuit
   layout and metadata for readout-risk diagnostics instead of treating the
   separate readout calibration as layout-matched.
3. Try another supported Fire Opal backend, such as `ibm_fez` or
   `ibm_marrakesh`, as a fresh hardware/noise stress test.

Until one of these is chosen, rerunning the same 120q/8 Kingston job would
likely reproduce the same layout-mismatch limitation.

Update 2026-06-23: route 2 is now being executed as an explicit diagnostic.
`layout_matched_readout_calibration.py` extracted the Fire Opal main layout and
submitted a separate IBM Runtime readout calibration on that exact physical
layout.

Artifacts:

- `../fire_opal_120q_steps8_kingston_20260623_layout_matched_readout/layout_matched_readout_plan.json`
- `../fire_opal_120q_steps8_kingston_20260623_layout_matched_readout/layout_matched_readout_submitted_jobs.json`
- IBM Runtime readout job: `d8t8aqdbh0os73ep8cq0`

Current status: `QUEUED`. Once retrieved, the layout-matched readout counts will
be combined with the existing Fire Opal main/echo raw results in the separate
layout-matched output directory, not in this original run directory.

## 4. Only then consider 120q/16

Defer.

Expected 120q/16 resources:

- native two-qubit depth: about `82`
- native two-qubit gates: about `4885`

Given the current 120q/8 diagnostics:

- symmetry discard is already `97.3%`
- total spin bias is already `0.8468`
- exact echo return is already `0`

120q/16 would probably be a stress test showing further degradation, not a
more informative physics run. The next useful action is to fix or bypass the
readout/layout issue first.
