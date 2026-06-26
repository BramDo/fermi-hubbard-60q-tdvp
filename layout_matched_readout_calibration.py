#!/usr/bin/env python3
"""Run readout calibration on the Fire Opal main physical layout.

Fire Opal may choose different physical layouts for the main and readout
calibration action groups. This helper runs the all-0/all-1 readout
calibration circuits through IBM Runtime with initial_layout fixed to the
Fire Opal main layout, then can combine those readout counts with the existing
Fire Opal main/echo counts for a separate downstream summary.
"""

from __future__ import annotations

import argparse
import json
import shutil
import time
from pathlib import Path
from typing import Any, Mapping

from advantage_scale_fermi_hubbard_model import build_readout_calibration_circuits
from ibm_staged_fermi_hubbard_runner import (
    backend_name,
    build_runtime_service,
    summarize_circuit,
    transpile_with_selection,
)
from summarize_ibm_staged_results import counts_from_pub_result, iter_pub_results


RUN_CONTEXT_FILES = (
    "advantage_scale_config.json",
    "mitigation_manifest.json",
    "stage_plan.json",
)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def default_output_dir(run_dir: Path) -> Path:
    return run_dir.with_name(run_dir.name + "_layout_matched_readout")


def load_stage_config(run_dir: Path) -> dict[str, Any]:
    config_path = run_dir / "advantage_scale_config.json"
    if config_path.exists():
        return read_json(config_path)
    plan_path = run_dir / "stage_plan.json"
    plan = read_json(plan_path)
    return dict(plan["config"])


def extract_main_layout(run_dir: Path) -> list[int]:
    payload_path = run_dir / "fire_opal_result_payloads.json"
    payloads = read_json(payload_path)
    main_payload = payloads.get("main")
    if not isinstance(main_payload, Mapping):
        raise ValueError(f"Missing main payload in {payload_path}")
    metadata = main_payload.get("execution_metadata")
    if not isinstance(metadata, Mapping):
        raise ValueError("Main Fire Opal payload has no execution_metadata")
    circuit_metadata = metadata.get("circuit_metadata")
    if not isinstance(circuit_metadata, list) or not circuit_metadata:
        raise ValueError("Main Fire Opal payload has no circuit_metadata list")
    layout = circuit_metadata[0].get("layout")
    if not isinstance(layout, list) or not all(isinstance(item, int) for item in layout):
        raise ValueError("Main Fire Opal circuit metadata has no integer layout list")
    return [int(item) for item in layout]


def backend_readout_errors(backend: Any, layout: list[int]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    props = None
    try:
        props = backend.properties()
    except Exception:
        return rows
    for logical, physical in enumerate(layout):
        readout_error = None
        try:
            readout_error = props.readout_error(int(physical))
        except Exception:
            pass
        rows.append(
            {
                "logical_qubit": int(logical),
                "physical_qubit": int(physical),
                "backend_readout_error": None if readout_error is None else float(readout_error),
            }
        )
    return rows


def copy_run_context(run_dir: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for name in RUN_CONTEXT_FILES:
        src = run_dir / name
        if src.exists():
            shutil.copy2(src, output_dir / name)


def build_and_transpile_readout(
    *,
    backend: Any,
    n_qubits: int,
    layout: list[int],
    optimization_level: int,
    seed_transpiler: int | None,
) -> tuple[list[Any], list[Any]]:
    circuits = build_readout_calibration_circuits(n_qubits)
    transpiled = transpile_with_selection(
        backend=backend,
        circuits=circuits,
        optimization_level=optimization_level,
        initial_layout=layout,
        seed_transpiler=seed_transpiler,
    )
    return circuits, transpiled


def write_plan_artifacts(
    *,
    run_dir: Path,
    output_dir: Path,
    backend: Any,
    layout: list[int],
    n_qubits: int,
    shots: int,
    optimization_level: int,
    seed_transpiler: int | None,
    transpiled: list[Any],
) -> dict[str, Any]:
    copy_run_context(run_dir, output_dir)
    readout_rows = backend_readout_errors(backend, layout)
    plan = {
        "created_at_unix": time.time(),
        "source_run_dir": str(run_dir),
        "backend": backend_name(backend),
        "n_qubits": int(n_qubits),
        "shots": int(shots),
        "optimization_level": int(optimization_level),
        "seed_transpiler": seed_transpiler,
        "source_layout": "fire_opal_result_payloads.main.execution_metadata.circuit_metadata[0].layout",
        "requested_logical_to_physical": layout,
        "requested_layout_unique": len(set(layout)) == len(layout),
        "circuit_metadata": [
            {
                "calibration_state": "all_zero",
                "layout_match_source": "fire_opal_main",
            },
            {
                "calibration_state": "all_one",
                "layout_match_source": "fire_opal_main",
            },
        ],
        "transpiled_summaries": [summarize_circuit(circuit) for circuit in transpiled],
        "backend_readout_errors_on_requested_layout": readout_rows,
        "warning": (
            "This is an IBM Runtime calibration on the Fire Opal main layout; "
            "it is a diagnostic replacement for the separate Fire Opal readout action, "
            "not a native Fire Opal layout constraint."
        ),
    }
    write_json(output_dir / "layout_matched_readout_plan.json", plan)
    return plan


def submitted_jobs_record(
    *,
    job_id: str,
    backend: Any,
    shots: int,
    plan: Mapping[str, Any],
) -> dict[str, Any]:
    return {
        "readout": {
            "submitted": True,
            "job_id": str(job_id),
            "backend": backend_name(backend),
            "shots": int(shots),
            "circuit_count": 2,
            "layout_selection": {
                "enabled": True,
                "source": "fire_opal_main_layout",
                "logical_to_physical": list(plan["requested_logical_to_physical"]),
            },
            "circuit_metadata": list(plan["circuit_metadata"]),
            "transpiled_summaries": list(plan["transpiled_summaries"]),
        }
    }


def submit_readout(
    *,
    backend: Any,
    transpiled: list[Any],
    shots: int,
    plan: Mapping[str, Any],
    output_dir: Path,
) -> str:
    from qiskit_ibm_runtime import SamplerV2

    sampler = SamplerV2(mode=backend)
    job = sampler.run(transpiled, shots=shots)
    job_id = str(job.job_id())
    submitted = submitted_jobs_record(job_id=job_id, backend=backend, shots=shots, plan=plan)
    write_json(output_dir / "layout_matched_readout_submitted_jobs.json", submitted)
    write_json(output_dir / "submitted_jobs.json", submitted)
    return job_id


def job_status_name(job: Any) -> str:
    try:
        return str(job.status()).split(".")[-1]
    except Exception as exc:
        return f"unknown:{exc}"


def retrieve_readout(
    *,
    service: Any,
    output_dir: Path,
    n_qubits: int,
    wait: bool,
) -> dict[str, Any]:
    submitted_path = output_dir / "layout_matched_readout_submitted_jobs.json"
    submitted = read_json(submitted_path)
    job_id = str(submitted["readout"]["job_id"])
    job = service.job(job_id)
    status = job_status_name(job)
    status_payload = {
        "checked_at_unix": time.time(),
        "job_id": job_id,
        "status": status,
    }
    write_json(output_dir / "layout_matched_readout_status.json", status_payload)
    if status not in {"DONE", "SUCCESS", "COMPLETED"} and not wait:
        raise RuntimeError(f"Layout-matched readout job {job_id} is not ready: {status}")

    result = job.result()
    pubs = []
    for index, pub_result in enumerate(iter_pub_results(result)):
        counts = counts_from_pub_result(pub_result, n_qubits)
        pubs.append(
            {
                "index": int(index),
                "shots": int(sum(counts.values())),
                "unique_bitstrings": int(len(counts)),
                "counts": counts,
            }
        )
    raw_readout = {
        "readout": {
            "job_id": job_id,
            "backend": submitted["readout"].get("backend"),
            "status": job_status_name(job),
            "pubs": pubs,
        }
    }
    write_json(output_dir / "layout_matched_readout_raw_results.json", raw_readout)
    return raw_readout


def combine_raw_results(run_dir: Path, output_dir: Path, raw_readout: Mapping[str, Any]) -> dict[str, Any]:
    source_raw_path = run_dir / "ibm_staged_raw_results.json"
    if not source_raw_path.exists():
        raise FileNotFoundError(f"Missing source raw results: {source_raw_path}")
    combined = read_json(source_raw_path)
    combined["readout"] = raw_readout["readout"]
    write_json(output_dir / "ibm_staged_raw_results.json", combined)
    write_json(output_dir / "combined_layout_matched_readout_raw_results.json", combined)
    return combined


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--backend", default=None)
    parser.add_argument("--shots", type=int, default=None)
    parser.add_argument("--optimization-level", type=int, default=1)
    parser.add_argument("--seed-transpiler", type=int, default=None)
    parser.add_argument("--submit", action="store_true")
    parser.add_argument("--retrieve", action="store_true")
    parser.add_argument("--wait", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    run_dir = args.run_dir
    output_dir = args.output_dir or default_output_dir(run_dir)
    cfg = load_stage_config(run_dir)
    n_qubits = int(cfg["sites"]) * 2
    shots = int(args.shots or cfg.get("mitigation", {}).get("readout_calibration_shots_per_state") or cfg.get("shots") or 4096)
    layout = extract_main_layout(run_dir)
    if len(layout) != n_qubits:
        raise ValueError(f"Main layout has {len(layout)} qubits, expected {n_qubits}")
    if len(set(layout)) != len(layout):
        raise ValueError("Main layout contains duplicate physical qubits")

    service = build_runtime_service()
    backend = service.backend(args.backend or read_json(run_dir / "fire_opal_plan.json").get("backend"))
    _circuits, transpiled = build_and_transpile_readout(
        backend=backend,
        n_qubits=n_qubits,
        layout=layout,
        optimization_level=args.optimization_level,
        seed_transpiler=args.seed_transpiler,
    )
    plan = write_plan_artifacts(
        run_dir=run_dir,
        output_dir=output_dir,
        backend=backend,
        layout=layout,
        n_qubits=n_qubits,
        shots=shots,
        optimization_level=args.optimization_level,
        seed_transpiler=args.seed_transpiler,
        transpiled=transpiled,
    )

    print(f"Output dir: {output_dir}", flush=True)
    print(f"Backend: {backend_name(backend)}", flush=True)
    print(f"Qubits: {n_qubits}; shots: {shots}", flush=True)
    print(f"Main-layout first 12: {layout[:12]}", flush=True)
    print(f"Transpiled readout depths: {[summary['depth'] for summary in plan['transpiled_summaries']]}", flush=True)

    if args.submit:
        job_id = submit_readout(
            backend=backend,
            transpiled=transpiled,
            shots=shots,
            plan=plan,
            output_dir=output_dir,
        )
        print(f"Submitted layout-matched readout job: {job_id}", flush=True)

    if args.retrieve:
        raw_readout = retrieve_readout(
            service=service,
            output_dir=output_dir,
            n_qubits=n_qubits,
            wait=args.wait,
        )
        combine_raw_results(run_dir, output_dir, raw_readout)
        print(f"Wrote combined raw results: {output_dir / 'ibm_staged_raw_results.json'}", flush=True)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
