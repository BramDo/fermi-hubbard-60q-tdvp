#!/usr/bin/env python3
"""Estimate whether local Fermi-Hubbard signals rise above shot noise.

This is intentionally separate from the IBM summarizer. The summarizer reports
observable profiles; this diagnostic asks whether the observed local structure is
statistically visible and whether mitigation-route spread dominates the signal.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any, Mapping

import numpy as np

from summarize_ibm_staged_results import (
    config_from_stage_plan,
    linear_zne_observable_profile,
    load_raw_results,
    load_submitted_jobs,
    main_counts_by_zne_factor,
    mode_by_classical_bit,
    observable_profile_from_counts,
    postselect_counts_by_mapping,
    readout_params,
    semantic_mapping_from_plan,
)


FAST_BOOTSTRAP_METRICS = {
    "charge_peak_abs_from_1",
    "charge_rms_from_1",
    "spin_peak_abs",
    "spin_rms",
    "staggered_spin_abs",
    "total_charge_error_per_site",
    "total_spin_abs_per_site",
}


def metric_values(profile: Mapping[str, Any], sites: int) -> dict[str, float]:
    rows = profile["site_rows"]
    charge = np.asarray([float(row["charge"]) for row in rows], dtype=float)
    spin = np.asarray([float(row["spin"]) for row in rows], dtype=float)
    double = np.asarray([float(row["double_occupancy"]) for row in rows], dtype=float)
    nn_spin = np.asarray(profile.get("nearest_neighbor_spin_correlation") or [], dtype=float)
    global_values = profile.get("global", {})
    return {
        "charge_peak_abs_from_1": float(np.max(np.abs(charge - 1.0))),
        "charge_rms_from_1": float(np.sqrt(np.mean((charge - 1.0) ** 2))),
        "spin_peak_abs": float(np.max(np.abs(spin))),
        "spin_rms": float(np.sqrt(np.mean(spin**2))),
        "staggered_spin_abs": float(abs(global_values.get("staggered_spin", np.nan))),
        "mean_double_occupancy": float(np.mean(double)),
        "nn_spin_corr_rms": float(np.sqrt(np.mean(nn_spin**2))) if len(nn_spin) else np.nan,
        "total_charge_error_per_site": float(abs(global_values.get("total_charge", np.nan) - sites) / sites),
        "total_spin_abs_per_site": float(abs(global_values.get("total_spin", np.nan)) / sites),
    }


def site_spin_indices(cbit_to_mode: Mapping[int, Mapping[str, Any]], sites: int) -> tuple[np.ndarray, np.ndarray]:
    up = np.zeros(sites, dtype=int)
    down = np.zeros(sites, dtype=int)
    for cbit, mode in cbit_to_mode.items():
        site = int(mode["site"])
        if mode["spin"] == "up":
            up[site] = int(cbit)
        elif mode["spin"] == "down":
            down[site] = int(cbit)
    return up, down


def count_matrix(counts: Mapping[str, int], n_qubits: int) -> tuple[list[str], np.ndarray, np.ndarray]:
    keys = list(counts)
    weights = np.asarray([int(counts[key]) for key in keys], dtype=float)
    bits = np.zeros((len(keys), n_qubits), dtype=np.float64)
    for row, key in enumerate(keys):
        clean = str(key).replace(" ", "").zfill(n_qubits)
        # Qiskit string display is MSB-left; cbit/qubit 0 is rightmost.
        bits[row, :] = [1.0 if char == "1" else 0.0 for char in reversed(clean)]
    return keys, weights, bits


def cheap_charge_spin_metrics(
    weights: np.ndarray,
    bits: np.ndarray,
    up: np.ndarray,
    down: np.ndarray,
    *,
    p01: np.ndarray | None,
    p10: np.ndarray | None,
) -> dict[str, float]:
    total = float(np.sum(weights))
    if total <= 0:
        return {metric: np.nan for metric in FAST_BOOTSTRAP_METRICS}
    bit_means = np.average(bits, axis=0, weights=weights)
    z_obs = 1.0 - 2.0 * bit_means
    if p01 is not None and p10 is not None:
        denom = np.clip(1.0 - p01 - p10, 1e-9, None)
        z = np.clip((z_obs - (p10 - p01)) / denom, -1.0, 1.0)
    else:
        z = z_obs
    occ = 0.5 * (1.0 - z)
    n_up = occ[up]
    n_down = occ[down]
    charge = n_up + n_down
    spin = n_up - n_down
    parity = np.asarray([1.0 if site % 2 == 0 else -1.0 for site in range(len(up))], dtype=float)
    return {
        "charge_peak_abs_from_1": float(np.max(np.abs(charge - 1.0))),
        "charge_rms_from_1": float(np.sqrt(np.mean((charge - 1.0) ** 2))),
        "spin_peak_abs": float(np.max(np.abs(spin))),
        "spin_rms": float(np.sqrt(np.mean(spin**2))),
        "staggered_spin_abs": float(abs(np.mean(parity * spin))),
        "total_charge_error_per_site": float(abs(np.sum(charge) - len(up)) / len(up)),
        "total_spin_abs_per_site": float(abs(np.sum(spin)) / len(up)),
    }


def sample_weights(weights: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    total = int(np.sum(weights))
    probabilities = weights / np.sum(weights)
    return rng.multinomial(total, probabilities).astype(float)


def sample_counts(counts: Mapping[str, int], rng: np.random.Generator) -> dict[str, int]:
    keys = list(counts)
    values = np.asarray([int(counts[key]) for key in keys], dtype=float)
    total = int(np.sum(values))
    if total <= 0:
        return {}
    probabilities = values / np.sum(values)
    sampled = rng.multinomial(total, probabilities)
    return {key: int(value) for key, value in zip(keys, sampled) if int(value) > 0}


def bootstrap_metric_std(
    *,
    counts: Mapping[str, int],
    cfg: Any,
    cbit_to_mode: Mapping[int, Mapping[str, Any]],
    p01: np.ndarray | None,
    p10: np.ndarray | None,
    readout_corrected: bool,
    bootstrap: int,
    seed: int,
) -> dict[str, float]:
    rng = np.random.default_rng(seed)
    _keys, weights, bits = count_matrix(counts, cfg.qubits)
    up, down = site_spin_indices(cbit_to_mode, cfg.sites)
    metric_samples: dict[str, list[float]] = {}
    for _ in range(bootstrap):
        sampled_weights = sample_weights(weights, rng)
        metrics = cheap_charge_spin_metrics(
            sampled_weights,
            bits,
            up,
            down,
            p01=p01 if readout_corrected else None,
            p10=p10 if readout_corrected else None,
        )
        for key, value in metrics.items():
            if np.isfinite(value):
                metric_samples.setdefault(key, []).append(float(value))
    return {
        key: float(np.std(values, ddof=1)) if len(values) > 1 else np.nan
        for key, values in metric_samples.items()
    }


def route_spread(metric_by_profile: Mapping[str, Mapping[str, float]], metric: str) -> float | None:
    values = [
        float(metrics[metric])
        for profile, metrics in metric_by_profile.items()
        if "symmetry" not in profile and metric in metrics and np.isfinite(metrics[metric])
    ]
    if len(values) < 2:
        return None
    return float(max(values) - min(values))


def verdict(signal: float, shot_se: float | None, spread: float | None) -> str:
    snr = None if shot_se is None or not np.isfinite(shot_se) or shot_se <= 0 else signal / shot_se
    if snr is None or snr < 2.0:
        return "hidden_or_marginal"
    if spread is not None and spread > signal:
        return "statistically_visible_but_mitigation_limited"
    if spread is not None and spread > 0.5 * signal:
        return "visible_with_route_systematics"
    return "visible"


def write_outputs(
    stage_dir: Path,
    profile_metrics: Mapping[str, Mapping[str, float]],
    bootstrap_std: Mapping[str, Mapping[str, float]],
) -> tuple[Path, Path]:
    metrics = sorted({key for values in profile_metrics.values() for key in values})
    csv_path = stage_dir / "ibm_staged_signal_visibility.csv"
    with csv_path.open("w", newline="") as handle:
        fieldnames = [
            "metric",
            "profile",
            "value",
            "bootstrap_std",
            "shot_snr",
            "non_symmetry_route_spread",
            "verdict",
        ]
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for metric in metrics:
            spread = route_spread(profile_metrics, metric)
            for profile, values in profile_metrics.items():
                value = values.get(metric)
                if value is None or not np.isfinite(value):
                    continue
                std = bootstrap_std.get(profile, {}).get(metric)
                snr = None if std is None or not np.isfinite(std) or std <= 0 else float(value / std)
                writer.writerow(
                    {
                        "metric": metric,
                        "profile": profile,
                        "value": value,
                        "bootstrap_std": std,
                        "shot_snr": snr,
                        "non_symmetry_route_spread": spread,
                        "verdict": verdict(float(value), std, spread),
                    }
                )

    md_path = stage_dir / "ibm_staged_signal_visibility.md"
    preferred = ["raw", "readout_corrected", "zne_readout_corrected"]
    lines = [
        "# Signal Visibility Diagnostic",
        "",
        "This diagnostic asks whether local observable structure is visible above shot noise.",
        "It does not validate the Fermi-Hubbard dynamics by itself; it separates statistical visibility from mitigation-route systematics.",
        "",
        "| metric | raw | readout corrected | ZNE readout | readout SNR | route spread | verdict |",
        "|---|---:|---:|---:|---:|---:|---|",
    ]
    for metric in metrics:
        spread = route_spread(profile_metrics, metric)
        readout_value = profile_metrics.get("readout_corrected", {}).get(metric)
        readout_std = bootstrap_std.get("readout_corrected", {}).get(metric)
        readout_snr = None if readout_std is None or not np.isfinite(readout_std) or readout_std <= 0 or readout_value is None else float(readout_value / readout_std)
        row_verdict = verdict(float(readout_value or 0.0), readout_std, spread)
        values = []
        for profile in preferred:
            value = profile_metrics.get(profile, {}).get(metric)
            values.append("None" if value is None or not np.isfinite(value) else f"{value:.6f}")
        lines.append(
            f"| {metric} | {values[0]} | {values[1]} | {values[2]} | "
            f"{'None' if readout_snr is None else f'{readout_snr:.2f}'} | "
            f"{'None' if spread is None else f'{spread:.6f}'} | {row_verdict} |"
        )
    lines.extend(
        [
            "",
            "Interpretation:",
            "",
            "- `visible`: the signal is above shot noise and larger than mitigation-route spread.",
            "- `visible_with_route_systematics`: shot-noise visibility is good, but route spread is a sizable part of the signal.",
            "- `statistically_visible_but_mitigation_limited`: shot noise is not the bottleneck; mitigation-route spread is.",
            "- `hidden_or_marginal`: the selected metric is not clearly above shot noise.",
        ]
    )
    md_path.write_text("\n".join(lines) + "\n")
    return csv_path, md_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--bootstrap", type=int, default=200)
    parser.add_argument("--seed", type=int, default=1234)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    stage_dir = args.run_dir
    plan = json.loads((stage_dir / "stage_plan.json").read_text())
    cfg = config_from_stage_plan(plan)
    mapping = semantic_mapping_from_plan(plan, cfg)
    cbit_to_mode = mode_by_classical_bit(mapping)
    raw_results = load_raw_results(stage_dir, cfg.qubits, None, False)
    submitted_jobs = load_submitted_jobs(stage_dir)
    counts_by_factor = main_counts_by_zne_factor(raw_results, submitted_jobs, cfg)
    counts = counts_by_factor.get(1, next(iter(counts_by_factor.values())))
    p01, p10, _readout_meta = readout_params(raw_results, cfg)

    profiles: dict[str, dict[str, Any] | None] = {
        "raw": observable_profile_from_counts(counts, cfg, cbit_to_mode),
        "readout_corrected": None
        if p01 is None or p10 is None
        else observable_profile_from_counts(counts, cfg, cbit_to_mode, p01, p10, readout_corrected=True),
    }
    zne_by_factor = {
        factor: observable_profile_from_counts(
            factor_counts,
            cfg,
            cbit_to_mode,
            p01,
            p10,
            readout_corrected=p01 is not None and p10 is not None,
        )
        for factor, factor_counts in counts_by_factor.items()
    }
    profiles["zne_readout_corrected"] = linear_zne_observable_profile(zne_by_factor, cfg)

    sym_counts, _sym_meta = postselect_counts_by_mapping(counts, cfg, cbit_to_mode)
    profiles["symmetry_raw"] = None if not sym_counts else observable_profile_from_counts(sym_counts, cfg, cbit_to_mode)

    profile_metrics = {
        name: metric_values(profile, cfg.sites)
        for name, profile in profiles.items()
        if profile is not None
    }
    bootstrap_std: dict[str, dict[str, float]] = {
        "raw": bootstrap_metric_std(
            counts=counts,
            cfg=cfg,
            cbit_to_mode=cbit_to_mode,
            p01=None,
            p10=None,
            readout_corrected=False,
            bootstrap=args.bootstrap,
            seed=args.seed,
        )
    }
    if p01 is not None and p10 is not None:
        bootstrap_std["readout_corrected"] = bootstrap_metric_std(
            counts=counts,
            cfg=cfg,
            cbit_to_mode=cbit_to_mode,
            p01=p01,
            p10=p10,
            readout_corrected=True,
            bootstrap=args.bootstrap,
            seed=args.seed + 1,
        )
    csv_path, md_path = write_outputs(stage_dir, profile_metrics, bootstrap_std)
    print(f"Wrote {csv_path}")
    print(f"Wrote {md_path}")


if __name__ == "__main__":
    main()
