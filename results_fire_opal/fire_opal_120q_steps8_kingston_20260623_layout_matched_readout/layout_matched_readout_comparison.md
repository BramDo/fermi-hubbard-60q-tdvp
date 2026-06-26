# Layout-Matched Readout Comparison

Context: `120q / steps=8 / ibm_kingston`.

This compares the original Fire Opal readout-corrected analysis with a
diagnostic rerun where only the readout calibration counts were replaced by IBM
Runtime all-0/all-1 calibration circuits forced onto the Fire Opal main physical
layout.

## Result

| metric | original Fire Opal readout | layout-matched readout | direction |
|---|---:|---:|---|
| p01 mean | 0.0000264486 | 0.0100219727 | worse |
| p01 max | 0.0031738281 | 0.25 | worse |
| p10 mean | 0.0024186216 | 0.0242309570 | worse |
| p10 max | 0.1077468631 | 0.4904785156 | worse |
| readout-corrected total charge | 58.9569480966 | 59.7806251277 | better |
| total charge error vs 60 | -1.0430519034 | -0.2193748723 | better |
| readout-corrected total spin | 0.8467901512 | 0.8598462458 | slightly worse |

## Interpretation

The earlier Fire Opal readout-calibration action was not layout-matched to the
main circuit, so its small readout-error means were optimistic for the actual
main physical qubits.

The layout-matched calibration shows that the main layout has substantially
larger readout risk. Applying those calibration counts pulls total charge much
closer to the expected half-filled value of `60`, but it does not fix the total
spin bias. The total spin remains around `0.86`, so the 120q spin issue is not
just a simple layout-mismatched readout-calibration artifact.

## Artifacts

- `layout_matched_readout_raw_results.json`
- `combined_layout_matched_readout_raw_results.json`
- `ibm_staged_raw_results.json`
- `ibm_staged_summary.json`
- `ibm_staged_summary.md`
