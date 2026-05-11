#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
JULIA_BIN="${JULIA_BIN:-julia}"

"$JULIA_BIN" --project="$ROOT_DIR/julia" -e 'using Pkg; Pkg.instantiate(); Pkg.precompile()'
