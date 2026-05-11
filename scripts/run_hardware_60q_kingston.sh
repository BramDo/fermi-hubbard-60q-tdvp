#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SUBMIT_FLAG=""
if [[ "${1:-}" == "--submit" ]]; then
  SUBMIT_FLAG="--submit"
fi

"$ROOT_DIR/scripts/python.sh" "$ROOT_DIR/ibm_staged_fermi_hubbard_runner.py" \
  --stage-qubits 60 --max-qubits 60 \
  --steps-by-qubits 60:8 \
  --backend ibm_kingston \
  --inspect-backend \
  --circuit-family native-fswap-cz \
  --echo-policy final \
  --avoid-qubits 51,80,81,127,147 \
  --compile-layout-candidates 6 \
  --transpiler-seeds 11,37,73,101 \
  $SUBMIT_FLAG \
  --outdir "$ROOT_DIR/results_new_hardware"
