# Layout-Matched Readout Status

Context: `120q / steps=8 / ibm_kingston / Fire Opal main layout`.

Goal: replace only the readout calibration group with IBM Runtime readout
counts measured on the same physical layout that Fire Opal used for the main
circuit.

Status:

- dry-run/transpile check: done
- submitted IBM Runtime readout job: `d8t8aqdbh0os73ep8cq0`
- latest status: retrieved and summarized
- output directory: `results_fire_opal/fire_opal_120q_steps8_kingston_20260623_layout_matched_readout`

Dry-run evidence:

- qubits: `120`
- shots per calibration state: `4096`
- main-layout first 12 physical qubits: `[141, 142, 143, 136, 123, 122, 121, 116, 101, 102, 103, 104]`
- transpiled readout depths: `[1, 2]`

Comparison:

See `layout_matched_readout_comparison.md`.

Headline: layout-matched readout improves total charge from `58.9569480966` to
`59.7806251277`, but total spin is slightly worse, from `0.8467901512` to
`0.8598462458`.
