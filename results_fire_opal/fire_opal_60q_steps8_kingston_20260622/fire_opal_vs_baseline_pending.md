# Fire Opal vs no-Fire baseline

Status: Fire Opal hardware actions are submitted but not finished yet.

Fire Opal run:

- backend: `ibm_kingston`
- main action: `2330654`
- readout action: `2330655`
- echo action: `2330656`
- status at latest poll: `PENDING` for all three actions

No-Fire baseline from this repo:

- path: `data/hardware/baseline_dd_twirling`
- backend: `ibm_kingston`
- profile: `readout_corrected`
- observable score vs noiseless: `0.018934904302692204`
- occupation RMSE: `0.02060551141501405`
- charge RMSE: `0.014712497098133846`
- spin RMSE: `0.038495335195767554`
- double-occupancy RMSE: `0.03356556573168516`

When the Fire Opal actions reach `SUCCESS`, retrieve and compare with:

```bash
/home/bram/.venvs/qiskit/bin/python retrieve_fire_opal_results.py \
  --run-dir results_fire_opal/fire_opal_60q_steps8_kingston_20260622 \
  --qctrl-notebook /mnt/c/Users/Lenna/SynologyDrive/stackexchange/get-started-with-fire-opal-on-ibm-quantum.ipynb

/home/bram/.venvs/qiskit/bin/python summarize_ibm_staged_results.py \
  --run-dir results_fire_opal/fire_opal_60q_steps8_kingston_20260622 \
  --reference-observables data/reference/itensormps_tdvp_chi64/itensormps_tdvp_observables.json
```
