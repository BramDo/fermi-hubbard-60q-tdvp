# Fire Opal 120q/30 Partial vs Prior Runs

Context: `120q / ibm_kingston / Fire Opal`.

This is a partial `steps=30` result: main and readout completed, but the final
echo circuit failed at Fire Opal validation/runtime because the echo circuit
exceeded the current multiqubit-gate limit.

Failure detail for echo action `2330731`:

`Number of multiqubit gates 36,002 exceeds the maximum allowed 20,000.`

So the `steps=30` full final-echo diagnostic is not available through this exact
Fire Opal QASM route. The main/readout observables are still usable.

## Headline

The `120q/30` main/readout result is strong as a global-observable diagnostic:
charge is closer to half filling than 8/16, and total spin is nearly zero after
readout correction.

| metric | Fire Opal 120q/8 | Fire Opal 120q/16 | no-Fire IBM Runtime 120q/16 | Fire Opal 120q/30 partial |
|---|---:|---:|---:|---:|
| final echo return | 0.0 | 0.0 | 0.0 | unavailable |
| p01 mean | 0.0000264486 | 0.0001098633 | 0.0084859212 | 0.0011599512 |
| p01 max | 0.0031738281 | 0.0102539062 | 0.0627441406 | 0.1135531136 |
| p10 mean | 0.0024186216 | 0.0034876290 | 0.0140421549 | 0.0042707494 |
| p10 max | 0.1077468631 | 0.2582854013 | 0.1091308594 | 0.3569701853 |
| readout-corrected total charge | 58.9569480966 | 59.1174510248 | 60.7778395429 | 59.5071313367 |
| charge error vs 60 | -1.0430519034 | -0.8825489752 | +0.7778395429 | -0.4928686633 |
| readout-corrected total spin | 0.8467901512 | 0.1658024698 | 0.2488048087 | -0.0323365377 |
| symmetry discard | 97.314453125% | 98.4375% | 99.1943359375% | 98.92578125% |
| kept symmetry-sector shots | 110 / 4096 | 64 / 4096 | 33 / 4096 | 44 / 4096 |

## Interpretation

This is not a full paper-style `nstep=30` run because the final echo failed.
But the main/readout observable result is still meaningful as a hardware
stress-test.

Compared with the earlier Fire Opal runs:

- charge improves from errors around `-1.04` and `-0.88` to `-0.49`
- total spin improves from `0.8468` and `0.1658` to about `-0.0323`
- symmetry survival is worse than 8 steps and slightly worse than 16 steps, but
  still better than the no-Fire IBM Runtime 120q/16 run

The practical conclusion is that the main `120q/30` circuit did not collapse.
It produced a plausible global charge and a very small total spin bias with
4096 shots. The missing piece is a feasible decay/echo diagnostic below the
Fire Opal multiqubit-gate limit, for example a shorter echo depth or a separate
reduced diagnostic circuit.
