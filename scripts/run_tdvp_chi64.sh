#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
JULIA_BIN="${JULIA_BIN:-julia}"

exec "$JULIA_BIN" --project="$ROOT_DIR/julia" "$ROOT_DIR/itensormps_tdvp_reference.jl" \
  --config "$ROOT_DIR/data/hardware/baseline_dd_twirling/advantage_scale_config.json" \
  --outdir "$ROOT_DIR/results_recomputed/itensormps_tdvp_chi64" \
  --maxdims 64 \
  --tdvp-time-step 0.2 \
  --skip-nearest-neighbor-correlations
