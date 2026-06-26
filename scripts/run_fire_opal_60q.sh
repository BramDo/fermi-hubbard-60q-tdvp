#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WSL_QISKIT_PYTHON="${WSL_QISKIT_PYTHON:-/home/bram/.venvs/qiskit/bin/python}"
QCTRL_NOTEBOOK="${QCTRL_NOTEBOOK:-/mnt/c/Users/Lenna/SynologyDrive/stackexchange/get-started-with-fire-opal-on-ibm-quantum.ipynb}"

SUBMIT_FLAG=""
WAIT_FLAG=""
ONLY_GROUP=""
BACKEND="${FIRE_OPAL_BACKEND:-ibm_fez}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --submit)
      SUBMIT_FLAG="--submit"
      shift
      ;;
    --wait)
      WAIT_FLAG="--wait"
      shift
      ;;
    --only-group)
      ONLY_GROUP="--only-group ${2:?missing value for --only-group}"
      shift 2
      ;;
    --backend)
      BACKEND="${2:?missing value for --backend}"
      shift 2
      ;;
    *)
      echo "Unknown argument: $1" >&2
      exit 2
      ;;
  esac
done

runner_args=(
  --qubits 60
  --steps 8
  --backend "$BACKEND"
  --circuit-family native-fswap-cz
  --echo-policy final
  --qctrl-notebook "$QCTRL_NOTEBOOK"
  --outdir "$ROOT_DIR/results_fire_opal"
  --run-name fire_opal_60q_steps8
)
if [[ -n "$SUBMIT_FLAG" ]]; then
  runner_args+=("$SUBMIT_FLAG")
fi
if [[ -n "$WAIT_FLAG" ]]; then
  runner_args+=("$WAIT_FLAG")
fi
if [[ -n "$ONLY_GROUP" ]]; then
  runner_args+=(--only-group "${ONLY_GROUP#--only-group }")
fi

has_fire_opal() {
  "$1" -c 'import importlib.util, sys; sys.exit(0 if importlib.util.find_spec("fireopal") else 1)' >/dev/null 2>&1
}

to_wsl_path() {
  local path="$1"
  case "$path" in
    /mnt/*)
      printf "%s" "$path"
      ;;
    /[a-zA-Z]/*)
      local drive rest
      drive="$(printf "%s" "${path:1:1}" | tr 'A-Z' 'a-z')"
      rest="${path:3}"
      printf "/mnt/%s/%s" "$drive" "$rest"
      ;;
    [a-zA-Z]:*)
      local drive rest
      drive="$(printf "%s" "${path:0:1}" | tr 'A-Z' 'a-z')"
      rest="${path:2}"
      rest="${rest//\\//}"
      printf "/mnt/%s%s" "$drive" "$rest"
      ;;
    *)
      printf "%s" "$path"
      ;;
  esac
}

shell_quote() {
  printf "%q" "$1"
}

if [[ -n "${FIRE_OPAL_PYTHON:-}" ]]; then
  exec "$FIRE_OPAL_PYTHON" "$ROOT_DIR/fire_opal_fermi_hubbard_runner.py" "${runner_args[@]}"
fi

if [[ -x "$WSL_QISKIT_PYTHON" ]] && has_fire_opal "$WSL_QISKIT_PYTHON"; then
  exec "$WSL_QISKIT_PYTHON" "$ROOT_DIR/fire_opal_fermi_hubbard_runner.py" "${runner_args[@]}"
fi

if command -v wsl.exe >/dev/null 2>&1 && wsl.exe bash -lc "test -x '$WSL_QISKIT_PYTHON' && '$WSL_QISKIT_PYTHON' -c 'import fireopal'"; then
  WSL_ROOT="$(to_wsl_path "$ROOT_DIR")"
  wsl_runner_args=(
    "$WSL_ROOT/fire_opal_fermi_hubbard_runner.py"
    --qubits 60
    --steps 8
    --backend "$BACKEND"
    --circuit-family native-fswap-cz
    --echo-policy final
    --qctrl-notebook "$QCTRL_NOTEBOOK"
    --outdir "$WSL_ROOT/results_fire_opal"
    --run-name fire_opal_60q_steps8
  )
  if [[ -n "$SUBMIT_FLAG" ]]; then
    wsl_runner_args+=("$SUBMIT_FLAG")
  fi
  if [[ -n "$WAIT_FLAG" ]]; then
    wsl_runner_args+=("$WAIT_FLAG")
  fi
  if [[ -n "$ONLY_GROUP" ]]; then
    wsl_runner_args+=(--only-group "${ONLY_GROUP#--only-group }")
  fi
  wsl_command="cd $(shell_quote "$WSL_ROOT") && exec $(shell_quote "$WSL_QISKIT_PYTHON")"
  for arg in "${wsl_runner_args[@]}"; do
    wsl_command+=" $(shell_quote "$arg")"
  done
  exec wsl.exe bash -lc "$wsl_command"
fi

exec "$ROOT_DIR/scripts/python.sh" "$ROOT_DIR/fire_opal_fermi_hubbard_runner.py" "${runner_args[@]}"
