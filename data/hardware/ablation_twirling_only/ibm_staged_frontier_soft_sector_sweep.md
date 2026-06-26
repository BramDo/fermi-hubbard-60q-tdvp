# Frontier Soft-Sector Sweep

Optional diagnostic only. Existing raw/readout results are not modified by this artifact.

- stage dir: `data/hardware/ablation_twirling_only`
- baseline raw score: 0.01990548541193957
- baseline readout-corrected score: 0.020287552427320252
- baseline readout-corrected charge RMSE: 0.01895929967101353
- best soft-sector row: `frontier_soft_sector_raw` at lambda 0.1

| lambda | profile | score | charge RMSE | spin RMSE | total charge err | hard-sector mass | ESS frac |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | frontier_soft_sector_raw | 0.01990548541193957 | 0.017674668419320645 | 0.035072055080575 | -0.29467773437500355 | 0.038574 | 1.000000 |
| 0 | frontier_soft_sector_readout_corrected | 0.020287552427320252 | 0.01895929967101353 | 0.03431733307479966 | -0.33268024878026026 | 0.038574 | 1.000000 |
| 0.02 | frontier_soft_sector_raw | 0.01951572540623864 | 0.016818814686545485 | 0.03474216606701084 | -0.24958059264012533 | 0.045049 | 0.978180 |
| 0.02 | frontier_soft_sector_readout_corrected | 0.02038384647810218 | 0.018861852987888866 | 0.03453947082170876 | -0.33064064135105653 | 0.045049 | 0.978180 |
| 0.1 | frontier_soft_sector_raw | 0.01895039255417456 | 0.016442612179290814 | 0.03436533588648341 | -0.15373310188536493 | 0.070441 | 0.789443 |
| 0.1 | frontier_soft_sector_readout_corrected | 0.019521517093092335 | 0.01808065866430159 | 0.034312121994696146 | -0.15357606368698384 | 0.070441 | 0.789443 |
| 0.2 | frontier_soft_sector_raw | 0.01925605064229231 | 0.01820178970464866 | 0.03498892308802154 | -0.11200363460624985 | 0.101550 | 0.609603 |
| 0.2 | frontier_soft_sector_readout_corrected | 0.0197242309795429 | 0.019694288065303094 | 0.03511120221437489 | -0.13377302505633182 | 0.101550 | 0.609603 |
| 0.5 | frontier_soft_sector_raw | 0.02109060624727642 | 0.023950286245358547 | 0.03762793265471615 | -0.07251687678548535 | 0.193584 | 0.357564 |
| 0.5 | frontier_soft_sector_readout_corrected | 0.021894142891733845 | 0.026322504420124244 | 0.038055895782313574 | -0.09080497331215298 | 0.193584 | 0.357564 |

Verdict rule: a lower score is only a diagnostic improvement. Do not use this as headline physics without hold-out validation.
