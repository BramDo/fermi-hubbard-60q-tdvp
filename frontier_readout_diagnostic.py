#!/usr/bin/env python3
"""Frontier-style readout diagnostics for staged IBM Fermi-Hubbard runs.

This is a diagnostic-only postprocessor. It builds the factorized detector-side
readout line model available in this repository:

    detector_i = measured_bit_i XOR target_bit_i

with per-cbit asymmetric readout probabilities p(1|0)=p01_i and p(0|1)=p10_i.
That model is the width-one readout case of a frontier factor graph. It does not
turn the Fermi-Hubbard samples into a full QEC detector error model, and it does
not correct the main physics observables.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any, Mapping

import numpy as np

from advantage_scale_fermi_hubbard_model import bit_from_qiskit_bitstring, qiskit_counts_key_from_logical_bits
from summarize_ibm_staged_results import (
    clean_bitstring,
    config_from_stage_plan,
    initial_bits_from_mapping,
    load_submitted_jobs,
    mode_by_classical_bit,
    normalize_counts,
    readout_params,
    repo_relative_path,
    robust_high_threshold,
    semantic_mapping_from_plan,
)

EPS = 1e-15


def clamp_probability(value: float) -> float:
    return float(min(max(float(value), EPS), 1.0 - EPS))


def binomial_stderr(probability: float, shots: int) -> float:
    if shots <= 0:
        return 0.0
    p = min(max(float(probability), 0.0), 1.0)
    return float(math.sqrt(p * (1.0 - p) / shots))


def binomial_z(observed: float, expected: float, shots: int) -> float:
    sigma = binomial_stderr(expected, shots)
    if sigma <= 0.0:
        sigma = 0.5 / max(1, shots)
    return float((float(observed) - float(expected)) / sigma)


def frontier_dependency_status() -> dict[str, Any]:
    """Record whether the external frontier package is importable.

    The diagnostic below does not require the package because the readout model
    is fully factorized. This status is still useful when deciding whether the
    next step can use the upstream DEM decoder directly.
    """

    try:
        from frontier import FrontierModel, decode_frontier
        from frontier.progressive import (
            FactorTransition,
            OutcomeTransition,
            build_frontier_layout,
            columns_from_factor_transitions,
        )

        factor = FactorTransition(
            factor_id=0,
            outcomes=(
                OutcomeTransition(probability=0.95, detector_mask=0, logical_mask=0),
                OutcomeTransition(probability=0.05, detector_mask=1, logical_mask=1),
            ),
            label="readout-smoke",
        )
        columns = tuple(columns_from_factor_transitions((factor,)))
        model = FrontierModel(
            columns=columns,
            layout=build_frontier_layout(list(columns), num_detectors=1),
            num_detectors=1,
            num_observables=1,
        )
        result = decode_frontier(model, 0, K=8, Delta=100.0)
        return {
            "available": True,
            "smoke_status": result.status,
            "smoke_engine": result.engine,
            "note": "External frontier package import succeeded.",
        }
    except Exception as exc:
        return {
            "available": False,
            "error": str(exc),
            "note": (
                "External frontier package is not required for this factorized "
                "readout diagnostic. Use WSL/native build before true DEM decoding."
            ),
        }


def target_error_probabilities(target_bits: list[int], p01: np.ndarray, p10: np.ndarray) -> np.ndarray:
    values = np.zeros(len(target_bits), dtype=float)
    for cbit, bit in enumerate(target_bits):
        values[cbit] = float(p10[cbit] if int(bit) else p01[cbit])
    return np.clip(values, EPS, 1.0 - EPS)


def target_model_stats(
    *,
    counts: Mapping[str, int],
    target_bits: list[int],
    p01: np.ndarray,
    p10: np.ndarray,
    n_qubits: int,
) -> dict[str, Any]:
    normalized = normalize_counts(counts, n_qubits)
    shots = int(sum(normalized.values()))
    target_key = qiskit_counts_key_from_logical_bits(target_bits)
    error_probs = target_error_probabilities(target_bits, p01, p10)
    flip_counts = np.zeros(n_qubits, dtype=float)
    hamming_histogram: dict[str, int] = {}
    weighted_hamming = 0.0
    weighted_log_evidence = 0.0

    for bitstring, value in normalized.items():
        clean = clean_bitstring(bitstring, n_qubits)
        count = int(value)
        hamming = 0
        log_evidence = 0.0
        for cbit in range(n_qubits):
            observed = bit_from_qiskit_bitstring(clean, cbit, n_qubits)
            mismatch = observed != int(target_bits[cbit])
            prob = clamp_probability(float(error_probs[cbit]))
            log_evidence += math.log(prob if mismatch else 1.0 - prob)
            if mismatch:
                hamming += 1
                flip_counts[cbit] += float(count)
        hamming_histogram[str(hamming)] = hamming_histogram.get(str(hamming), 0) + count
        weighted_hamming += float(count * hamming)
        weighted_log_evidence += float(count) * log_evidence

    observed_flip_rates = flip_counts / max(1, shots)
    expected_flip_rates = error_probs
    per_cbit = []
    for cbit in range(n_qubits):
        observed = float(observed_flip_rates[cbit])
        expected = float(expected_flip_rates[cbit])
        per_cbit.append(
            {
                "cbit": cbit,
                "target_bit": int(target_bits[cbit]),
                "observed_flip_rate": observed,
                "expected_readout_flip_rate": expected,
                "excess_flip_rate": float(observed - expected),
                "binomial_z": binomial_z(observed, expected, shots),
            }
        )

    return {
        "shots": shots,
        "target_bitstring": target_key,
        "observed_exact_count": int(normalized.get(target_key, 0)),
        "observed_exact_probability": float(normalized.get(target_key, 0) / max(1, shots)),
        "readout_model_exact_probability": float(np.prod(1.0 - error_probs)),
        "mean_observed_hamming_per_qubit": float(weighted_hamming / max(1, shots) / n_qubits),
        "mean_expected_readout_hamming_per_qubit": float(np.mean(error_probs)),
        "mean_log_evidence_per_shot": float(weighted_log_evidence / max(1, shots)),
        "negative_log_evidence_per_shot": float(-weighted_log_evidence / max(1, shots)),
        "hamming_histogram": dict(sorted(hamming_histogram.items(), key=lambda item: int(item[0]))),
        "per_cbit": per_cbit,
    }


def current_bad_qubit_rows(stage_dir: Path) -> tuple[list[dict[str, str]], list[int]]:
    path = stage_dir / "ibm_staged_bad_qubits.csv"
    if not path.exists():
        return [], []
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    suggested = []
    for row in rows:
        if str(row.get("suggest_avoid", "")).lower() == "true" and row.get("physical_qubit") not in {None, ""}:
            suggested.append(int(row["physical_qubit"]))
    return rows, sorted(dict.fromkeys(suggested))


def current_route_scores(stage_dir: Path) -> dict[str, dict[str, Any]]:
    path = stage_dir / "ibm_staged_observable_route_scores.csv"
    if not path.exists():
        return {}
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    out: dict[str, dict[str, Any]] = {}
    for row in rows:
        profile = row.get("profile")
        if not profile:
            continue
        converted: dict[str, Any] = {}
        for key, value in row.items():
            if key == "profile":
                converted[key] = value
                continue
            if value in {None, ""}:
                converted[key] = None
                continue
            try:
                converted[key] = float(value)
            except ValueError:
                converted[key] = value
        out[str(profile)] = converted
    return out


def annotate_per_cbit_rows(
    *,
    per_cbit: list[dict[str, Any]],
    cfg_qubits: int,
    mapping: Mapping[str, Any],
    layout: Mapping[str, Any],
    p01: np.ndarray,
    p10: np.ndarray,
    current_bad_rows: list[dict[str, str]],
    readout_flags_by_cbit: Mapping[int, list[str]],
) -> list[dict[str, Any]]:
    cbit_to_mode = mode_by_classical_bit(mapping)
    logical_to_physical = layout.get("logical_to_physical", [])
    current_bad_by_cbit = {
        int(row["cbit"]): row
        for row in current_bad_rows
        if row.get("cbit") not in {None, ""}
    }
    rows = []
    for item in per_cbit:
        cbit = int(item["cbit"])
        mode = cbit_to_mode.get(cbit, {})
        physical_qubit = None
        if isinstance(logical_to_physical, list) and cbit < len(logical_to_physical):
            physical_qubit = int(logical_to_physical[cbit])
        current = current_bad_by_cbit.get(cbit, {})
        rows.append(
            {
                "cbit": cbit,
                "logical_qubit": int(mode.get("logical_qubit", cbit)),
                "physical_qubit": physical_qubit,
                "site": mode.get("site"),
                "spin": mode.get("spin"),
                "target_bit": int(item["target_bit"]),
                "p01_meas1_given_0": float(p01[cbit]),
                "p10_meas0_given_1": float(p10[cbit]),
                "assignment_error_sum": float(p01[cbit] + p10[cbit]),
                "observed_echo_flip_rate": float(item["observed_flip_rate"]),
                "expected_readout_flip_rate": float(item["expected_readout_flip_rate"]),
                "excess_echo_flip_rate": float(item["excess_flip_rate"]),
                "echo_binomial_z": float(item["binomial_z"]),
                "frontier_readout_flags": ";".join(readout_flags_by_cbit.get(cbit, [])),
                "current_bad_qubit_flags": current.get("flags", ""),
                "current_suggest_avoid": str(current.get("suggest_avoid", "")).lower() == "true",
            }
        )
    return rows


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def write_markdown_report(path: Path, summary: Mapping[str, Any]) -> None:
    comparison = summary["comparison_with_current"]
    echo = summary["echo_readout_line_model"]
    readout = summary["readout_calibration"]
    top_echo = summary["top_echo_excess_rows"][:10]
    lines = [
        "# Frontier Readout Diagnostic",
        "",
        "Diagnostic-only: this uses the factorized readout detector line, not a full QEC DEM.",
        "",
        "## Current Baseline",
        "",
        f"- stage dir: `{summary['stage_dir']}`",
        f"- current best profile: `{comparison.get('current_best_profile')}`",
        f"- current readout-corrected score: {comparison.get('readout_corrected_score')}",
        f"- current readout-corrected charge RMSE: {comparison.get('readout_corrected_charge_rmse')}",
        f"- current sector+readout charge RMSE: {comparison.get('symmetry_readout_corrected_charge_rmse')}",
        f"- current bad-qubit avoid list: {comparison.get('current_suggested_avoid_physical_qubits')}",
        "",
        "## Readout Calibration",
        "",
        f"- shots all-0 / all-1: {readout.get('shots_all0')} / {readout.get('shots_all1')}",
        f"- p01 mean/max: {readout.get('p01_mean')} / {readout.get('p01_max')}",
        f"- p10 mean/max: {readout.get('p10_mean')} / {readout.get('p10_max')}",
        f"- frontier readout avoid list: {readout.get('frontier_suggested_avoid_physical_qubits')}",
        f"- overlap with current avoid list: {comparison.get('readout_avoid_overlap')}",
        "",
        "## Echo Readout Model",
        "",
        f"- echo shots: {echo.get('shots')}",
        f"- observed exact return: {echo.get('observed_exact_probability')}",
        f"- readout-only exact return prediction: {echo.get('readout_model_exact_probability')}",
        f"- observed mean Hamming per qubit: {echo.get('mean_observed_hamming_per_qubit')}",
        f"- readout-only expected Hamming per qubit: {echo.get('mean_expected_readout_hamming_per_qubit')}",
        f"- negative log evidence per shot: {echo.get('negative_log_evidence_per_shot')}",
        "",
        "## Top Echo Excess Rows",
        "",
        "| rank | cbit | physical | site | spin | obs flip | readout exp | excess | z |",
        "|---:|---:|---:|---:|---|---:|---:|---:|---:|",
    ]
    for rank, row in enumerate(top_echo, start=1):
        lines.append(
            "| "
            f"{rank} | {row['cbit']} | {row['physical_qubit']} | {row['site']} | {row['spin']} | "
            f"{row['observed_echo_flip_rate']:.6f} | {row['expected_readout_flip_rate']:.6f} | "
            f"{row['excess_echo_flip_rate']:.6f} | {row['echo_binomial_z']:.2f} |"
        )
    lines.extend(
        [
            "",
            "## Verdict",
            "",
            str(summary["verdict"]),
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def run(stage_dir: Path, *, top: int) -> dict[str, Any]:
    plan_path = stage_dir / "stage_plan.json"
    raw_path = stage_dir / "ibm_staged_raw_results.json"
    if not plan_path.exists():
        raise FileNotFoundError(f"Missing {plan_path}")
    if not raw_path.exists():
        raise FileNotFoundError(f"Missing {raw_path}")

    plan = json.loads(plan_path.read_text())
    raw_results = json.loads(raw_path.read_text())
    submitted_jobs = load_submitted_jobs(stage_dir)
    cfg = config_from_stage_plan(plan)
    mapping = semantic_mapping_from_plan(plan, cfg)
    layout = dict(plan.get("layout_selection", {}))
    p01, p10, readout_meta = readout_params(raw_results, cfg)
    if p01 is None or p10 is None or readout_meta is None:
        raise ValueError("Readout calibration pubs are required for this diagnostic")

    p01_threshold = robust_high_threshold([float(value) for value in p01], 0.05)
    p10_threshold = robust_high_threshold([float(value) for value in p10], 0.05)
    logical_to_physical = layout.get("logical_to_physical", [])
    readout_flags_by_cbit: dict[int, list[str]] = {}
    frontier_avoid_physical = []
    for cbit in range(cfg.qubits):
        flags = []
        if float(p01[cbit]) >= p01_threshold:
            flags.append("high_p01")
        if float(p10[cbit]) >= p10_threshold:
            flags.append("high_p10")
        if float(p01[cbit] + p10[cbit]) >= 0.25:
            flags.append("near_singular_readout")
        if flags:
            readout_flags_by_cbit[cbit] = flags
            if isinstance(logical_to_physical, list) and cbit < len(logical_to_physical):
                frontier_avoid_physical.append(int(logical_to_physical[cbit]))

    echo_pubs = raw_results.get("echo", {}).get("pubs", [])
    if not echo_pubs:
        raise ValueError("No echo pubs found")
    echo_counts = normalize_counts(echo_pubs[0]["counts"], cfg.qubits)
    initial_bits = initial_bits_from_mapping(mapping, cfg)
    echo_stats = target_model_stats(
        counts=echo_counts,
        target_bits=initial_bits,
        p01=p01,
        p10=p10,
        n_qubits=cfg.qubits,
    )

    current_bad_rows, current_avoid = current_bad_qubit_rows(stage_dir)
    route_scores = current_route_scores(stage_dir)
    annotated_rows = annotate_per_cbit_rows(
        per_cbit=echo_stats["per_cbit"],
        cfg_qubits=cfg.qubits,
        mapping=mapping,
        layout=layout,
        p01=p01,
        p10=p10,
        current_bad_rows=current_bad_rows,
        readout_flags_by_cbit=readout_flags_by_cbit,
    )
    annotated_rows.sort(key=lambda row: float(row["excess_echo_flip_rate"]), reverse=True)
    top_rows = annotated_rows[: int(top)]

    best_profile = None
    best_score = None
    for profile, row in route_scores.items():
        score = row.get("observable_score_vs_noiseless")
        if score is None:
            continue
        if best_score is None or float(score) < best_score:
            best_profile = profile
            best_score = float(score)

    frontier_avoid = sorted(dict.fromkeys(frontier_avoid_physical))
    summary = {
        "schema_version": 1,
        "stage_dir": repo_relative_path(stage_dir),
        "method": {
            "name": "frontier_readout_line_diagnostic",
            "detector_definition": "detector_i = measured_bit_i XOR target_bit_i",
            "probability_model": "P(detector_i=1)=p01_i for target 0, p10_i for target 1",
            "claim_boundary": (
                "Diagnostic-only readout/echo factor graph; no full QEC detector error model "
                "and no correction of main Fermi-Hubbard observables."
            ),
        },
        "frontier_dependency": frontier_dependency_status(),
        "readout_calibration": {
            **dict(readout_meta),
            "p01_threshold": p01_threshold,
            "p10_threshold": p10_threshold,
            "frontier_suggested_avoid_physical_qubits": frontier_avoid,
            "frontier_flagged_cbits": {
                str(cbit): flags for cbit, flags in sorted(readout_flags_by_cbit.items())
            },
        },
        "echo_readout_line_model": {
            key: value
            for key, value in echo_stats.items()
            if key != "per_cbit"
        },
        "top_echo_excess_rows": top_rows,
        "comparison_with_current": {
            "current_best_profile": best_profile,
            "current_best_score": best_score,
            "readout_corrected_score": route_scores.get("readout_corrected", {}).get(
                "observable_score_vs_noiseless"
            ),
            "readout_corrected_charge_rmse": route_scores.get("readout_corrected", {}).get("charge_rmse"),
            "symmetry_readout_corrected_charge_rmse": route_scores.get(
                "symmetry_readout_corrected", {}
            ).get("charge_rmse"),
            "current_suggested_avoid_physical_qubits": current_avoid,
            "frontier_suggested_avoid_physical_qubits": frontier_avoid,
            "readout_avoid_overlap": sorted(set(current_avoid).intersection(frontier_avoid)),
        },
        "verdict": (
            "The readout-line diagnostic reproduces the existing readout-calibration outlier "
            "logic, but the final echo is far outside the readout-only model. The current "
            "readout_corrected route remains the baseline physics route; this diagnostic "
            "should be used to label readout and echo hotspots, not to claim corrected dynamics."
        ),
    }

    write_csv(stage_dir / "ibm_staged_frontier_readout_diag.csv", annotated_rows)
    (stage_dir / "ibm_staged_frontier_readout_diag.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    write_markdown_report(stage_dir / "ibm_staged_frontier_readout_diag.md", summary)
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--stage-dir",
        type=Path,
        default=Path("data/hardware/baseline_dd_twirling"),
        help="Hardware stage directory with stage_plan.json and ibm_staged_raw_results.json.",
    )
    parser.add_argument("--top", type=int, default=10, help="Number of top echo excess rows in the report.")
    args = parser.parse_args()

    summary = run(args.stage_dir, top=args.top)
    comparison = summary["comparison_with_current"]
    echo = summary["echo_readout_line_model"]
    print(f"Wrote {args.stage_dir / 'ibm_staged_frontier_readout_diag.json'}")
    print(f"Wrote {args.stage_dir / 'ibm_staged_frontier_readout_diag.csv'}")
    print(f"Wrote {args.stage_dir / 'ibm_staged_frontier_readout_diag.md'}")
    print(f"current best profile: {comparison.get('current_best_profile')}")
    print(f"readout avoid overlap: {comparison.get('readout_avoid_overlap')}")
    print(
        "echo exact return observed/readout-only: "
        f"{echo.get('observed_exact_probability')} / {echo.get('readout_model_exact_probability')}"
    )
    print(
        "echo mean hamming observed/readout-only: "
        f"{echo.get('mean_observed_hamming_per_qubit')} / "
        f"{echo.get('mean_expected_readout_hamming_per_qubit')}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
