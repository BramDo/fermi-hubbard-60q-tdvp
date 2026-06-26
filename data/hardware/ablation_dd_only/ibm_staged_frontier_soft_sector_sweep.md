# Frontier Soft-Sector Sweep

Optional diagnostic only. Existing raw/readout results are not modified by this artifact.

- stage dir: `data/hardware/ablation_dd_only`
- baseline raw score: 0.03449208034496764
- baseline readout-corrected score: 0.03494450034442131
- baseline readout-corrected charge RMSE: 0.05568125818833502
- best soft-sector row: `frontier_soft_sector_readout_corrected` at lambda 0.2

| lambda | profile | score | charge RMSE | spin RMSE | total charge err | hard-sector mass | ESS frac |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | frontier_soft_sector_raw | 0.03449208034496764 | 0.054362393375731316 | 0.04237769801507015 | -1.5209960937500036 | 0.025146 | 1.000000 |
| 0 | frontier_soft_sector_readout_corrected | 0.03494450034442131 | 0.05568125818833502 | 0.041936929349498 | -1.5673751859988307 | 0.025146 | 1.000000 |
| 0.02 | frontier_soft_sector_raw | 0.0318314156246455 | 0.04663376775288201 | 0.042646174335922514 | -1.2652008609819703 | 0.030786 | 0.966593 |
| 0.02 | frontier_soft_sector_readout_corrected | 0.03393750212737052 | 0.052862565298976386 | 0.041855382478795396 | -1.4760669236771307 | 0.030786 | 0.966593 |
| 0.1 | frontier_soft_sector_readout_corrected | 0.02683477839533648 | 0.03058243040584556 | 0.044090722430357596 | -0.6859781228400585 | 0.053384 | 0.720564 |
| 0.1 | frontier_soft_sector_raw | 0.027557035248879477 | 0.03285334490956215 | 0.044400308664736994 | -0.7563961623249149 | 0.053384 | 0.720564 |
| 0.2 | frontier_soft_sector_readout_corrected | 0.026186259959964552 | 0.027137101599456124 | 0.04722745870313134 | -0.4338342312060526 | 0.081660 | 0.522435 |
| 0.2 | frontier_soft_sector_raw | 0.026491349587466132 | 0.028091206047989852 | 0.046601662538494674 | -0.506868551811138 | 0.081660 | 0.522435 |
| 0.5 | frontier_soft_sector_readout_corrected | 0.02715991502304285 | 0.02735314065262894 | 0.05184180923578724 | -0.2771696681263798 | 0.167293 | 0.283154 |
| 0.5 | frontier_soft_sector_raw | 0.027385000006750215 | 0.028486219542882607 | 0.051739771325133944 | -0.25595454791552186 | 0.167293 | 0.283154 |

Verdict rule: a lower score is only a diagnostic improvement. Do not use this as headline physics without hold-out validation.
