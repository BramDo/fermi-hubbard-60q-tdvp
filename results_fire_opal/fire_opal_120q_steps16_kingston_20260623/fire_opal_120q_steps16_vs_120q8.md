# Fire Opal 120q Steps=16 vs Steps=8

Context: `120q / ibm_kingston / Fire Opal`.

This is a hardware/noise comparison, not a TDVP physical-accuracy claim.

## Headline

`120q / steps=16` is not a collapse. It has worse symmetry survival than
`steps=8`, but the total spin bias is much smaller.

| metric | 120q/8 original readout | 120q/8 layout-matched readout | 120q/16 original readout | interpretation |
|---|---:|---:|---:|---|
| final echo return | 0.0 | 0.0 | 0.0 | saturated diagnostic |
| p01 mean | 0.0000264486 | 0.0100219727 | 0.0001098633 | worse than 8 original, much better than 8 layout-matched |
| p01 max | 0.0031738281 | 0.25 | 0.0102539062 | worse than 8 original |
| p10 mean | 0.0024186216 | 0.0242309570 | 0.0034876290 | slightly worse than 8 original |
| p10 max | 0.1077468631 | 0.4904785156 | 0.2582854013 | worse hotspot than 8 original |
| readout-corrected total charge | 58.9569480966 | 59.7806251277 | 59.1174510248 | better than 8 original, worse than 8 layout-matched |
| charge error vs 60 | -1.0430519034 | -0.2193748723 | -0.8825489752 | acceptable but not as good as layout-matched 8 |
| raw total spin | 0.9143066406 | 0.9143066406 | 0.3937988281 | 16 is much better raw |
| readout-corrected total spin | 0.8467901512 | 0.8598462458 | 0.1658024698 | 16 is much better |
| symmetry discard | 97.314453125% | 97.314453125% | 98.4375% | 16 has less sector survival |
| kept symmetry-sector shots | 110 / 4096 | 110 / 4096 | 64 / 4096 | 16 is noisier by sector check |

## Interpretation

The deeper `steps=16` circuit degrades sector survival, as expected:
symmetry discard rises from about `97.3%` to `98.4%`. The final echo return is
still zero, so the echo diagnostic is saturated for both 120q runs.

The surprising part is total spin: `steps=16` gives a much smaller total spin
bias (`0.1658`) than `steps=8` (`0.8468`). That is encouraging as a hardware
diagnostic, but it should not be over-interpreted as a better physical
simulation without a matching reference/validation route. Charge is also
reasonable at `59.1175` versus expected half-filled total charge `60`.

Next useful diagnostic, if needed: repeat the layout-matched readout calibration
for this `120q/16` main layout, because the Fire Opal readout group may again
use a different physical layout from the main circuit.
