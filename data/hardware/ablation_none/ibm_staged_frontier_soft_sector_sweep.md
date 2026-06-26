# Frontier Soft-Sector Sweep

Optional diagnostic only. Existing raw/readout results are not modified by this artifact.

- stage dir: `data/hardware/ablation_none`
- baseline raw score: 0.036618896219918394
- baseline readout-corrected score: 0.03785132261761427
- baseline readout-corrected charge RMSE: 0.06428482872200648
- best soft-sector row: `frontier_soft_sector_raw` at lambda 0.5

| lambda | profile | score | charge RMSE | spin RMSE | total charge err | hard-sector mass | ESS frac |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | frontier_soft_sector_raw | 0.036618896219918394 | 0.060834762173249145 | 0.04137172979737033 | -1.7548828125000036 | 0.031982 | 1.000000 |
| 0 | frontier_soft_sector_readout_corrected | 0.03785132261761427 | 0.06428482872200648 | 0.04007101220649961 | -1.8320880442250527 | 0.031982 | 1.000000 |
| 0.02 | frontier_soft_sector_raw | 0.033454963361100175 | 0.05192380744691884 | 0.04138398876657962 | -1.483343883803233 | 0.039135 | 0.966154 |
| 0.02 | frontier_soft_sector_readout_corrected | 0.036351923813167146 | 0.060320730989751936 | 0.03999672458156616 | -1.711512703898098 | 0.039135 | 0.966154 |
| 0.1 | frontier_soft_sector_raw | 0.027432097433734048 | 0.03452907596601535 | 0.04151592270105582 | -0.9206036872641192 | 0.067695 | 0.723211 |
| 0.1 | frontier_soft_sector_readout_corrected | 0.0275670036793193 | 0.03527237126410515 | 0.04110764159571143 | -0.8762413680345773 | 0.067695 | 0.723211 |
| 0.2 | frontier_soft_sector_raw | 0.024912358141267372 | 0.027169073217832074 | 0.04178564104835682 | -0.6208683028560138 | 0.103627 | 0.522441 |
| 0.2 | frontier_soft_sector_readout_corrected | 0.025266443655940874 | 0.028553738877647335 | 0.041349321677765456 | -0.5942904710753751 | 0.103627 | 0.522441 |
| 0.5 | frontier_soft_sector_raw | 0.02388061104131794 | 0.02429462116448478 | 0.043911202846906174 | -0.30511580806973626 | 0.210911 | 0.275021 |
| 0.5 | frontier_soft_sector_readout_corrected | 0.024583369586425388 | 0.02638862130705806 | 0.04308967312323477 | -0.35438974674445234 | 0.210911 | 0.275021 |

Verdict rule: a lower score is only a diagnostic improvement. Do not use this as headline physics without hold-out validation.
