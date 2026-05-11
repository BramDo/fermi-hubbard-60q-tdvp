#!/usr/bin/env python3
"""MPS reference for the staged native fSWAP/CZ Fermi-Hubbard circuit.

This is a tensor-network reference for the circuit family we are actually
running on hardware. It is not a replacement for an ITensorMPS.jl TDVP
benchmark of the continuum Hamiltonian, but it gives the summarizer a large-L
classical local-observable reference when exact statevector simulation is not
available.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from dataclasses import asdict
from pathlib import Path
from typing import Any

import numpy as np
import quimb.tensor as qtn

from advantage_scale_fermi_hubbard_model import (
    AdvantageScaleConfig,
    CIRCUIT_FAMILY_NATIVE_FSWAP_CZ,
    SPIN_DOWN,
    SPIN_UP,
    adjacent_same_spin_hops,
    initial_logical_bits,
    mode_order_for_sites,
)


Z = np.asarray([[1.0, 0.0], [0.0, -1.0]], dtype=complex)
ZZ = np.kron(Z, Z)


def rz_matrix(theta: float) -> np.ndarray:
    return np.asarray(
        [[np.exp(-0.5j * theta), 0.0], [0.0, np.exp(0.5j * theta)]],
        dtype=complex,
    )


def rzz_matrix(theta: float) -> np.ndarray:
    return np.diag(
        [
            np.exp(-0.5j * theta),
            np.exp(0.5j * theta),
            np.exp(0.5j * theta),
            np.exp(-0.5j * theta),
        ]
    ).astype(complex)


def xxyy_matrix(phi: float) -> np.ndarray:
    """Matrix matching Qiskit's XXPlusYYGate(phi) on the active subspace."""
    c = math.cos(0.5 * phi)
    s = -1.0j * math.sin(0.5 * phi)
    return np.asarray(
        [
            [1.0, 0.0, 0.0, 0.0],
            [0.0, c, s, 0.0],
            [0.0, s, c, 0.0],
            [0.0, 0.0, 0.0, 1.0],
        ],
        dtype=complex,
    )


def fswap_matrix() -> np.ndarray:
    return np.asarray(
        [
            [1.0, 0.0, 0.0, 0.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 1.0, 0.0, 0.0],
            [0.0, 0.0, 0.0, -1.0],
        ],
        dtype=complex,
    )


def parse_int_list(value: str) -> list[int]:
    return [int(item.strip()) for item in value.split(",") if item.strip()]


def load_cfg(path: Path) -> AdvantageScaleConfig:
    raw = json.loads(path.read_text())
    mitigation = raw.get("mitigation", {})
    return AdvantageScaleConfig(
        sites=int(raw["sites"]),
        steps=int(raw["steps"]),
        dt=float(raw["dt"]),
        hopping=float(raw.get("hopping", 1.0)),
        interaction_u=float(raw.get("interaction_u", -2.0)),
        chemical_potential=float(raw.get("chemical_potential", 0.0)),
        shots=int(raw.get("shots", 4096)),
        twirls=int(raw.get("twirls", mitigation.get("twirl_randomizations", 1))),
        vacancy_site=raw.get("vacancy_site"),
        measured=False,
        circuit_family=str(raw.get("circuit_family", CIRCUIT_FAMILY_NATIVE_FSWAP_CZ)),
    )


def apply_two_site(
    psi: qtn.MatrixProductState,
    gate: np.ndarray,
    a: int,
    b: int,
    *,
    max_bond: int,
    cutoff: float,
) -> None:
    psi.gate_(gate, (int(a), int(b)), contract="split", max_bond=max_bond, cutoff=cutoff)


def max_bond_dimension(psi: qtn.MatrixProductState) -> int:
    return int(max(psi.bond_sizes())) if psi.num_tensors > 1 else 1


def evolve_native_fswap_mps(
    cfg: AdvantageScaleConfig,
    *,
    max_bond: int,
    cutoff: float,
) -> tuple[qtn.MatrixProductState, list[dict[str, Any]], list[dict[str, Any]]]:
    if cfg.circuit_family != CIRCUIT_FAMILY_NATIVE_FSWAP_CZ:
        raise ValueError("MPS reference currently targets circuit_family='native-fswap-cz'")

    bits = initial_logical_bits(cfg)
    psi = qtn.MPS_computational_state("".join(str(bit) for bit in bits), dtype="complex128")
    mode_order = [dict(item) for item in mode_order_for_sites(cfg.sites)]

    rz_angle = (cfg.chemical_potential - 0.5 * cfg.interaction_u) * cfg.dt
    zz_angle = 0.5 * cfg.interaction_u * cfg.dt
    hop_angle = -cfg.hopping * cfg.dt

    rz = rz_matrix(rz_angle)
    rzz = rzz_matrix(zz_angle)
    hop = xxyy_matrix(2.0 * hop_angle)
    fswap = fswap_matrix()

    diagnostics: list[dict[str, Any]] = []
    for step in range(1, cfg.steps + 1):
        for site in range(cfg.sites):
            a, b = 2 * site, 2 * site + 1
            psi.gate_(rz, a, contract=True)
            psi.gate_(rz, b, contract=True)
            apply_two_site(psi, rzz, a, b, max_bond=max_bond, cutoff=cutoff)

        for a, b in adjacent_same_spin_hops(mode_order):
            apply_two_site(psi, hop, a, b, max_bond=max_bond, cutoff=cutoff)

        for site in range(cfg.sites):
            a, b = 2 * site, 2 * site + 1
            apply_two_site(psi, fswap, a, b, max_bond=max_bond, cutoff=cutoff)
            mode_order[a], mode_order[b] = mode_order[b], mode_order[a]

        for a, b in adjacent_same_spin_hops(mode_order):
            apply_two_site(psi, hop, a, b, max_bond=max_bond, cutoff=cutoff)

        psi.normalize()
        diagnostics.append(
            {
                "step": step,
                "max_bond_observed": max_bond_dimension(psi),
            }
        )

    final_order = [
        {
            "logical_qubit": qubit,
            "site": int(mode["site"]),
            "spin": str(mode["spin"]),
        }
        for qubit, mode in enumerate(mode_order)
    ]
    return psi, final_order, diagnostics


def local_expectation(psi: qtn.MatrixProductState, operator: np.ndarray, where: int | tuple[int, int]) -> float:
    value = psi.local_expectation_canonical(operator, where, normalized=True)
    return float(np.real_if_close(value))


def reference_profile(
    cfg: AdvantageScaleConfig,
    psi: qtn.MatrixProductState,
    mode_order: list[dict[str, Any]],
    *,
    max_bond: int,
    cutoff: float,
    elapsed_seconds: float,
    step_diagnostics: list[dict[str, Any]],
    include_nearest_neighbor_correlations: bool,
) -> dict[str, Any]:
    z_by_qubit = [local_expectation(psi, Z, qubit) for qubit in range(cfg.qubits)]
    n_by_qubit = [0.5 * (1.0 - value) for value in z_by_qubit]

    qubit_by_site_spin: dict[tuple[int, str], int] = {}
    for qubit, mode in enumerate(mode_order):
        qubit_by_site_spin[(int(mode["site"]), str(mode["spin"]))] = qubit

    site_rows = []
    for site in range(cfg.sites):
        up_q = qubit_by_site_spin[(site, SPIN_UP)]
        down_q = qubit_by_site_spin[(site, SPIN_DOWN)]
        n_up = float(n_by_qubit[up_q])
        n_down = float(n_by_qubit[down_q])
        zz = local_expectation(psi, ZZ, (up_q, down_q))
        double = 0.25 * (1.0 - z_by_qubit[up_q] - z_by_qubit[down_q] + zz)
        site_rows.append(
            {
                "site": site,
                "n_up": n_up,
                "n_down": n_down,
                "charge": float(n_up + n_down),
                "spin": float(n_up - n_down),
                "double_occupancy": float(double),
            }
        )

    nn_charge = []
    nn_spin = []
    if include_nearest_neighbor_correlations:
        for site in range(cfg.sites - 1):
            left_up = qubit_by_site_spin[(site, SPIN_UP)]
            left_down = qubit_by_site_spin[(site, SPIN_DOWN)]
            right_up = qubit_by_site_spin[(site + 1, SPIN_UP)]
            right_down = qubit_by_site_spin[(site + 1, SPIN_DOWN)]
            pairs = {
                "uu": (left_up, right_up),
                "ud": (left_up, right_down),
                "du": (left_down, right_up),
                "dd": (left_down, right_down),
            }
            occ_pair: dict[str, float] = {}
            for name, (a, b) in pairs.items():
                zz = local_expectation(psi, ZZ, (a, b))
                occ_pair[name] = 0.25 * (1.0 - z_by_qubit[a] - z_by_qubit[b] + zz)
            nn_charge.append(float(sum(occ_pair.values())))
            nn_spin.append(float(occ_pair["uu"] - occ_pair["ud"] - occ_pair["du"] + occ_pair["dd"]))

    charges = np.asarray([row["charge"] for row in site_rows], dtype=float)
    spins = np.asarray([row["spin"] for row in site_rows], dtype=float)
    doubles = np.asarray([row["double_occupancy"] for row in site_rows], dtype=float)
    parity = np.asarray([1.0 if site % 2 == 0 else -1.0 for site in range(cfg.sites)], dtype=float)
    return {
        "reference_kind": "quimb_mps_native_fswap_cz_circuit",
        "reference_source": "mps_reference_fermi_hubbard.py",
        "claim_boundary": (
            "Tensor-network simulation of the staged native-fswap-cz circuit. "
            "This is a large-L classical reference for local observables, not an "
            "ITensorMPS TDVP chi=4096 Hamiltonian benchmark."
        ),
        "config": asdict(cfg),
        "mps": {
            "library": "quimb",
            "max_bond_requested": int(max_bond),
            "max_bond_observed": max_bond_dimension(psi),
            "cutoff": float(cutoff),
            "elapsed_seconds": float(elapsed_seconds),
            "step_diagnostics": step_diagnostics,
        },
        "site_rows": site_rows,
        "nearest_neighbor_charge_correlation": nn_charge if include_nearest_neighbor_correlations else None,
        "nearest_neighbor_spin_correlation": nn_spin if include_nearest_neighbor_correlations else None,
        "global": {
            "total_charge": float(np.sum(charges)),
            "total_spin": float(np.sum(spins)),
            "mean_double_occupancy": float(np.mean(doubles)),
            "vacancy_charge": None if cfg.vacancy_site is None else float(charges[int(cfg.vacancy_site)]),
            "staggered_charge": float(np.mean(parity * (charges - np.mean(charges)))),
            "staggered_spin": float(np.mean(parity * spins)),
            "mean_nn_charge_correlation": None if not nn_charge else float(np.mean(nn_charge)),
            "mean_nn_spin_correlation": None if not nn_spin else float(np.mean(nn_spin)),
        },
    }


def write_profile(profile: dict[str, Any], outdir: Path, *, suffix: str) -> tuple[Path, Path]:
    outdir.mkdir(parents=True, exist_ok=True)
    json_path = outdir / f"mps_reference_observables{suffix}.json"
    csv_path = outdir / f"mps_reference_observables{suffix}.csv"
    json_path.write_text(json.dumps(profile, indent=2, sort_keys=True) + "\n")
    with csv_path.open("w", newline="") as handle:
        fields = ["site", "n_up", "n_down", "charge", "spin", "double_occupancy"]
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(profile["site_rows"])
    return json_path, csv_path


def occupation_rmse(a: dict[str, Any], b: dict[str, Any]) -> float:
    a_occ = []
    b_occ = []
    for row_a, row_b in zip(a["site_rows"], b["site_rows"], strict=True):
        a_occ.extend([float(row_a["n_up"]), float(row_a["n_down"])])
        b_occ.extend([float(row_b["n_up"]), float(row_b["n_down"])])
    return float(np.sqrt(np.mean((np.asarray(a_occ) - np.asarray(b_occ)) ** 2)))


def write_summary(
    profiles: list[dict[str, Any]],
    paths: list[tuple[Path, Path]],
    outdir: Path,
) -> Path:
    md_path = outdir / "mps_reference_summary.md"
    lines = [
        "# MPS Reference Summary",
        "",
        "This is a quimb MPS reference for the staged `native-fswap-cz` circuit.",
        "It is a practical local-observable reference for the hardware run, not an ITensorMPS TDVP chi=4096 baseline.",
        "",
        "| max bond | observed max bond | cutoff | elapsed s | occupation RMSE vs previous | JSON |",
        "|---:|---:|---:|---:|---:|---|",
    ]
    previous: dict[str, Any] | None = None
    for profile, (json_path, _csv_path) in zip(profiles, paths, strict=True):
        mps = profile["mps"]
        delta = None if previous is None else occupation_rmse(profile, previous)
        lines.append(
            f"| {mps['max_bond_requested']} | {mps['max_bond_observed']} | {mps['cutoff']} | "
            f"{mps['elapsed_seconds']:.3f} | {delta} | `{json_path}` |"
        )
        previous = profile
    md_path.write_text("\n".join(lines) + "\n")
    return md_path


def run(args: argparse.Namespace) -> tuple[Path, Path, Path]:
    cfg = load_cfg(args.config)
    max_bonds = parse_int_list(args.max_bonds)
    profiles = []
    paths = []
    for max_bond in max_bonds:
        started = time.perf_counter()
        psi, mode_order, diagnostics = evolve_native_fswap_mps(cfg, max_bond=max_bond, cutoff=args.cutoff)
        elapsed = time.perf_counter() - started
        profile = reference_profile(
            cfg,
            psi,
            mode_order,
            max_bond=max_bond,
            cutoff=args.cutoff,
            elapsed_seconds=elapsed,
            step_diagnostics=diagnostics,
            include_nearest_neighbor_correlations=not args.skip_nearest_neighbor_correlations,
        )
        suffix = "" if max_bond == max_bonds[-1] else f"_chi{max_bond}"
        paths.append(write_profile(profile, args.outdir, suffix=suffix))
        profiles.append(profile)
    summary = write_summary(profiles, paths, args.outdir)
    return paths[-1][0], paths[-1][1], summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--outdir", type=Path, required=True)
    parser.add_argument("--max-bonds", default="64,128")
    parser.add_argument("--cutoff", type=float, default=1e-10)
    parser.add_argument(
        "--skip-nearest-neighbor-correlations",
        action="store_true",
        help="Only compute the paper-style spin-orbital occupations plus onsite double occupancy.",
    )
    return parser.parse_args()


def main() -> None:
    json_path, csv_path, summary = run(parse_args())
    print(f"Wrote {json_path}")
    print(f"Wrote {csv_path}")
    print(f"Wrote {summary}")


if __name__ == "__main__":
    main()
