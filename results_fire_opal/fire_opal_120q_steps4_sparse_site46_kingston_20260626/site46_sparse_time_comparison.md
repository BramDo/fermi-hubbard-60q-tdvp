# Site 46 Sparse Time Comparison

Run: `results_fire_opal/fire_opal_120q_steps4_sparse_site46_kingston_20260626`

Observable: site 46, spin up, occupation expectation value. Time is `steps * 0.2`.

| steps | time | raw occupation | readout-corrected occupation | source |
|---:|---:|---:|---:|---|
| 4 | 0.8 | 0.45068359375 | n/a | `fire_opal_120q_steps4_sparse_site46_kingston_20260626` |
| 8 | 1.6 | 0.495361328125 | 0.49576702945843576 | `fire_opal_120q_steps8_kingston_20260623` |
| 16 | 3.2 | 0.486572265625 | 0.48670557309503426 | `fire_opal_120q_steps16_kingston_20260623` |
| 30 | 6.0 | 0.50830078125 | 0.5085739877972991 | `fire_opal_120q_steps30_kingston_20260623` |

The new `steps=4` point is raw only: the run was submitted as main-only with no readout calibration and no echo. It is therefore suitable only as a rough early-time point for a Fig. 4(a)-style sketch, not as a strengthened hardware-vs-TDVP claim.

Basic quality checks from the `steps=4` summary:

- total charge raw: `59.5869140625`
- total spin raw: `1.12255859375`
- mean double occupancy raw: `0.20509440104166668`
- nominal symmetry postselection kept/discard: `123 / 0.969970703125`

Interpretation: the new point is not an obvious outlier relative to the later hardware points, but the sparse series is too coarse to reproduce the paper time trace quantitatively. It is useful for a qualitative early-time anchor only.
