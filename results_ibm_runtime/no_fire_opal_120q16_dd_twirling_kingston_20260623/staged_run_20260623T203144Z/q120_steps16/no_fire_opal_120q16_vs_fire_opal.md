# No-Fire-Opal 120q/16 vs Fire Opal 120q/16

Context: `120q / steps=16 / ibm_kingston`.

The no-Fire-Opal run used IBM Runtime directly with:

- layout selection
- dynamical decoupling `XY4`
- Pauli twirling with `8` randomizations
- readout correction
- final echo/decay diagnostic

## Headline

The no-Fire-Opal route is usable but noisier. It gives a reasonable total charge
and better spin than Fire Opal `120q/8`, but it is worse than Fire Opal
`120q/16` on spin and sector survival.

| metric | Fire Opal 120q/8 | Fire Opal 120q/16 | no-Fire IBM Runtime 120q/16 |
|---|---:|---:|---:|
| final echo return | 0.0 | 0.0 | 0.0 |
| p01 mean | 0.0000264486 | 0.0001098633 | 0.0084859212 |
| p01 max | 0.0031738281 | 0.0102539062 | 0.0627441406 |
| p10 mean | 0.0024186216 | 0.0034876290 | 0.0140421549 |
| p10 max | 0.1077468631 | 0.2582854013 | 0.1091308594 |
| readout-corrected total charge | 58.9569480966 | 59.1174510248 | 60.7778395429 |
| charge error vs 60 | -1.0430519034 | -0.8825489752 | +0.7778395429 |
| readout-corrected total spin | 0.8467901512 | 0.1658024698 | 0.2488048087 |
| symmetry discard | 97.314453125% | 98.4375% | 99.1943359375% |
| kept symmetry-sector shots | 110 / 4096 | 64 / 4096 | 33 / 4096 |

## Interpretation

The no-Fire route does not collapse, despite much deeper transpiled circuits:

- main transpiled depth: `4333`
- echo transpiled depth: `8283`

However, the readout calibration and sector survival are worse than Fire Opal.
The no-Fire total charge is close in absolute error to Fire Opal 120q/16, but
it overshoots above half filling. Total spin remains fairly good at `0.2488`,
but Fire Opal 120q/16 is still better at `0.1658`.

This supports the practical conclusion: Qiskit Runtime DD/twirling/readout
correction helps, but Fire Opal's route still appears to reduce the effective
damage for this circuit family, especially given the lower circuit depth.
