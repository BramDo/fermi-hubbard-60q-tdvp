# Fire Opal steps=8 vs steps=16 hardware diagnostics

This is not a TDVP accuracy comparison. The steps=16 run has no matching
steps=16 TDVP reference in this repo yet, so RMSE/score values are intentionally
not reported for steps=16.

Both runs use:

- 60 qubits / 30 sites
- `ibm_kingston`
- Fire Opal QASM execution
- 4096 shots per main circuit
- readout calibration circuits
- final echo circuit

| diagnostic | steps=8 | steps=16 | comment |
|---|---:|---:|---|
| evolution time `t` | 1.6 | 3.2 | doubled |
| native 2q depth | 42 | 82 | about 1.95x |
| native 2q gates | 1241 | 2425 | about 1.95x |
| exported main depth | 161 | 321 | about 2.0x |
| exported echo depth | 321 | 641 | about 2.0x |
| final echo return probability | 0.0009765625 | 0.0 | exact echo is effectively gone at both depths |
| readout `p01` mean | 0.0001098633 | 0.0 | no issue |
| readout `p01` max | 0.0065917969 | 0.0 | no issue |
| readout `p10` mean | 0.0009487743 | 0.0017079350 | slightly worse |
| readout `p10` max | 0.0332274615 | 0.0245158127 | better max outlier |
| symmetry discard | 92.0% | 94.9% | worse with depth, diagnostic-only |
| readout-corrected total charge | 29.7285703454 | 29.6851108252 | slightly farther from 30 |
| readout-corrected total spin | 0.0415531239 | 0.0338238589 | slightly closer to 0 |
| readout-corrected mean double occupancy | 0.2000971349 | 0.2072694670 | shifted upward |
| readout-corrected staggered charge | 0.0027605261 | 0.0043465550 | shifted upward |
| readout-corrected staggered spin | -0.0225789568 | -0.0175980752 | closer to 0 |

Interpretation:

- The 16-step run completed and produced analyzable counts.
- Readout calibration is still good; no readout/step-0 outliers were flagged.
- The deeper circuit increases particle-sector leakage: discard rises from
  about 92.0% to 94.9%, so sector-filtered observables remain diagnostic-only.
- Exact echo return is not useful as a headline metric at either depth.
- Total charge degrades modestly, while total spin bias improves modestly.

Next step for a real accuracy statement:

Generate a steps=16 TDVP reference, then rerun the summarizer with
`--reference-observables` for the matching steps=16 reference. Until then,
steps=16 should be described as a successful deeper Fire Opal hardware run and
hardware-stability diagnostic, not as an RMSE improvement or physical-accuracy
claim.
