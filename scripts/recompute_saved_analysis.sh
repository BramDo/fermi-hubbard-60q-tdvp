#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REF="$ROOT_DIR/data/reference/itensormps_tdvp_chi64/itensormps_tdvp_observables.json"

for RUN in \
  "$ROOT_DIR/data/hardware/baseline_dd_twirling" \
  "$ROOT_DIR/data/hardware/ablation_twirling_only" \
  "$ROOT_DIR/data/hardware/ablation_dd_only" \
  "$ROOT_DIR/data/hardware/ablation_none"; do
  "$ROOT_DIR/scripts/python.sh" "$ROOT_DIR/summarize_ibm_staged_results.py" \
    --run-dir "$RUN" \
    --reference-observables "$REF"
  "$ROOT_DIR/scripts/python.sh" "$ROOT_DIR/signal_visibility_diagnostic.py" \
    --run-dir "$RUN"
done

"$ROOT_DIR/scripts/python.sh" "$ROOT_DIR/compare_observables.py" \
  --hardware-summary "$ROOT_DIR/data/hardware/baseline_dd_twirling/ibm_staged_summary.json" \
  --tdvp-reference "$REF" \
  --quimb-reference "$ROOT_DIR/data/reference/quimb_mps_chi128/mps_reference_observables.json" \
  --out-prefix "$ROOT_DIR/results_recomputed/itensormps_tdvp_chi64_compare_60q8"
