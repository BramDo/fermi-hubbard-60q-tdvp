"""Time-dependent Hartree-Fock baseline for the 1D Fermi-Hubbard runs.

This is a fast qualitative classical baseline for the 60-site / 120-mode
Hubbard material view. It evolves a Slater determinant under the mean-field
decoupling

    U n_up n_down -> U (n_up <n_down> + <n_up> n_down - <n_up><n_down>).

It is not a replacement for TDVP/MPS because it discards many-body
entanglement and connected correlations.
"""

from __future__ import annotations

import argparse
import csv
import math
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import matplotlib.pyplot as plt
import numpy as np


DEFAULT_RUNS = [
    (4, 0.8, Path("results_fire_opal/fire_opal_120q_steps4_sparse_site46_kingston_20260626")),
    (8, 1.6, Path("results_fire_opal/fire_opal_120q_steps8_kingston_20260623")),
    (16, 3.2, Path("results_fire_opal/fire_opal_120q_steps16_kingston_20260623")),
    (30, 6.0, Path("results_fire_opal/fire_opal_120q_steps30_kingston_20260623")),
]


@dataclass(frozen=True)
class Snapshot:
    steps: int
    time: float
    up: np.ndarray
    down: np.ndarray

    @property
    def charge(self) -> np.ndarray:
        return self.up + self.down

    @property
    def spin(self) -> np.ndarray:
        return self.up - self.down


def hopping_matrix(sites: int, hopping: float) -> np.ndarray:
    h = np.zeros((sites, sites), dtype=np.complex128)
    for site in range(sites - 1):
        h[site, site + 1] = -hopping
        h[site + 1, site] = -hopping
    return h


def initial_orbitals(sites: int) -> tuple[np.ndarray, np.ndarray]:
    up_sites = [site for site in range(sites) if site % 2 == 0]
    down_sites = [site for site in range(sites) if site % 2 == 1]
    up = np.eye(sites, dtype=np.complex128)[:, up_sites]
    down = np.eye(sites, dtype=np.complex128)[:, down_sites]
    return up, down


def densities(up_orbitals: np.ndarray, down_orbitals: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    n_up = np.sum(np.abs(up_orbitals) ** 2, axis=1).real
    n_down = np.sum(np.abs(down_orbitals) ** 2, axis=1).real
    return n_up, n_down


def rhs(
    up_orbitals: np.ndarray,
    down_orbitals: np.ndarray,
    base_hamiltonian: np.ndarray,
    u_onsite: float,
) -> tuple[np.ndarray, np.ndarray]:
    n_up, n_down = densities(up_orbitals, down_orbitals)
    h_up = base_hamiltonian + np.diag(u_onsite * n_down)
    h_down = base_hamiltonian + np.diag(u_onsite * n_up)
    return -1j * h_up @ up_orbitals, -1j * h_down @ down_orbitals


def orthonormalize(orbitals: np.ndarray) -> np.ndarray:
    q, r = np.linalg.qr(orbitals)
    phases = np.sign(np.diag(r).real)
    phases[phases == 0] = 1.0
    return q * phases


def rk4_step(
    up: np.ndarray,
    down: np.ndarray,
    dt: float,
    base_hamiltonian: np.ndarray,
    u_onsite: float,
) -> tuple[np.ndarray, np.ndarray]:
    k1u, k1d = rhs(up, down, base_hamiltonian, u_onsite)
    k2u, k2d = rhs(up + 0.5 * dt * k1u, down + 0.5 * dt * k1d, base_hamiltonian, u_onsite)
    k3u, k3d = rhs(up + 0.5 * dt * k2u, down + 0.5 * dt * k2d, base_hamiltonian, u_onsite)
    k4u, k4d = rhs(up + dt * k3u, down + dt * k3d, base_hamiltonian, u_onsite)
    up_next = up + (dt / 6.0) * (k1u + 2.0 * k2u + 2.0 * k3u + k4u)
    down_next = down + (dt / 6.0) * (k1d + 2.0 * k2d + 2.0 * k3d + k4d)
    return orthonormalize(up_next), orthonormalize(down_next)


def apply_hermitian_step(hamiltonian: np.ndarray, orbitals: np.ndarray, dt: float) -> np.ndarray:
    eigvals, eigvecs = np.linalg.eigh(hamiltonian)
    evolved = eigvecs @ (np.exp(-1j * eigvals * dt)[:, None] * (eigvecs.conj().T @ orbitals))
    return evolved


def unitary_mean_field_step(
    up: np.ndarray,
    down: np.ndarray,
    dt: float,
    base_hamiltonian: np.ndarray,
    u_onsite: float,
) -> tuple[np.ndarray, np.ndarray]:
    n_up, n_down = densities(up, down)
    h_up = base_hamiltonian + np.diag(u_onsite * n_down)
    h_down = base_hamiltonian + np.diag(u_onsite * n_up)
    return apply_hermitian_step(h_up, up, dt), apply_hermitian_step(h_down, down, dt)


def evolve_tdhf(
    sites: int,
    target_times: Iterable[tuple[int, float]],
    dt_internal: float,
    hopping: float,
    u_onsite: float,
) -> tuple[list[Snapshot], dict[str, float]]:
    targets = sorted((steps, float(t)) for steps, t in target_times)
    max_time = targets[-1][1]
    base_hamiltonian = hopping_matrix(sites, hopping)
    up, down = initial_orbitals(sites)
    snapshots: list[Snapshot] = []

    start = time.perf_counter()
    current_time = 0.0
    target_index = 0
    step_count = 0
    while current_time < max_time - 1e-12:
        next_target_time = targets[target_index][1]
        step = min(dt_internal, max_time - current_time, next_target_time - current_time)
        if step > 1e-14:
            up, down = unitary_mean_field_step(up, down, step, base_hamiltonian, u_onsite)
            current_time += step
            step_count += 1
        if abs(current_time - next_target_time) < 1e-10:
            n_up, n_down = densities(up, down)
            snapshots.append(Snapshot(targets[target_index][0], next_target_time, n_up.copy(), n_down.copy()))
            target_index += 1
            if target_index >= len(targets):
                break

    elapsed = time.perf_counter() - start
    final_n_up, final_n_down = densities(up, down)
    diagnostics = {
        "elapsed_s": elapsed,
        "internal_steps": float(step_count),
        "max_particle_number_error": max(
            abs(float(np.sum(final_n_up)) - sites / 2),
            abs(float(np.sum(final_n_down)) - sites / 2),
        ),
        "min_occupation": min(float(np.min(final_n_up)), float(np.min(final_n_down))),
        "max_occupation": max(float(np.max(final_n_up)), float(np.max(final_n_down))),
    }
    return snapshots, diagnostics


def load_hardware_snapshot(steps: int, time_value: float, run_dir: Path, sites: int) -> Snapshot:
    path = run_dir / "ibm_staged_local_observables.csv"
    by_site = {site: {} for site in range(sites)}
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            site = int(row["site"])
            if site < sites:
                by_site[site][row["spin"]] = float(row["main_occupation_raw"])
    up = np.array([by_site[site]["up"] for site in range(sites)], dtype=float)
    down = np.array([by_site[site]["down"] for site in range(sites)], dtype=float)
    return Snapshot(steps, time_value, up, down)


def rmse(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.sqrt(np.mean((np.asarray(a, dtype=float) - np.asarray(b, dtype=float)) ** 2)))


def write_profiles(path: Path, label: str, snapshots: list[Snapshot]) -> None:
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "source",
                "steps",
                "time",
                "repo_site_0based",
                "paper_site_1based",
                "up",
                "down",
                "charge",
                "spin",
            ],
        )
        writer.writeheader()
        for snapshot in snapshots:
            for site in range(len(snapshot.up)):
                writer.writerow(
                    {
                        "source": label,
                        "steps": snapshot.steps,
                        "time": snapshot.time,
                        "repo_site_0based": site,
                        "paper_site_1based": site + 1,
                        "up": snapshot.up[site],
                        "down": snapshot.down[site],
                        "charge": snapshot.charge[site],
                        "spin": snapshot.spin[site],
                    }
                )


def write_metrics(path: Path, hardware: list[Snapshot], tdhf: list[Snapshot]) -> list[dict[str, float]]:
    rows = []
    for hw, mf in zip(hardware, tdhf):
        rows.append(
            {
                "steps": hw.steps,
                "time": hw.time,
                "up_rmse": rmse(hw.up, mf.up),
                "down_rmse": rmse(hw.down, mf.down),
                "charge_rmse": rmse(hw.charge, mf.charge),
                "spin_rmse": rmse(hw.spin, mf.spin),
                "paper_site46_up_hardware": float(hw.up[45]),
                "paper_site46_up_tdhf": float(mf.up[45]),
                "repo_site46_up_hardware": float(hw.up[46]),
                "repo_site46_up_tdhf": float(mf.up[46]),
                "total_charge_hardware": float(np.sum(hw.charge)),
                "total_charge_tdhf": float(np.sum(mf.charge)),
                "total_spin_hardware": float(np.sum(hw.spin)),
                "total_spin_tdhf": float(np.sum(mf.spin)),
            }
        )
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return rows


def plot_comparison(out_path: Path, hardware: list[Snapshot], tdhf: list[Snapshot]) -> None:
    sites = np.arange(1, len(hardware[0].up) + 1)
    hw_charge = np.array([s.charge for s in hardware])
    mf_charge = np.array([s.charge for s in tdhf])
    hw_spin = np.array([s.spin for s in hardware])
    mf_spin = np.array([s.spin for s in tdhf])
    times = [s.time for s in hardware]

    fig, axes = plt.subplots(3, 2, figsize=(13.5, 10.2), dpi=165, constrained_layout=True)
    fig.patch.set_facecolor("white")

    charge_vmin, charge_vmax = 0.85, 1.15
    spin_lim = max(0.35, float(np.max(np.abs([hw_spin, mf_spin]))))

    panels = [
        (axes[0, 0], hw_charge, "hardware charge raw", "viridis", charge_vmin, charge_vmax),
        (axes[0, 1], mf_charge, "TDHF charge", "viridis", charge_vmin, charge_vmax),
        (axes[1, 0], hw_spin, "hardware spin raw", "coolwarm", -spin_lim, spin_lim),
        (axes[1, 1], mf_spin, "TDHF spin", "coolwarm", -spin_lim, spin_lim),
    ]
    for ax, data, title, cmap, vmin, vmax in panels:
        im = ax.imshow(data, aspect="auto", cmap=cmap, vmin=vmin, vmax=vmax, extent=[0.5, 60.5, len(times) - 0.5, -0.5])
        ax.axvline(46, color="black" if cmap == "coolwarm" else "white", ls=":", lw=1.3)
        ax.set_title(title)
        ax.set_xlabel("paper-style site label (1-60)")
        ax.set_ylabel("Trotter steps / model time")
        ax.set_yticks(range(len(times)), [f"{s.steps} / t={s.time:g}" for s in hardware])
        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.02)

    ax = axes[2, 0]
    ax.imshow(hw_charge - mf_charge, aspect="auto", cmap="PiYG", vmin=-0.2, vmax=0.2, extent=[0.5, 60.5, len(times) - 0.5, -0.5])
    ax.axvline(46, color="black", ls=":", lw=1.3)
    ax.set_title("charge difference: hardware - TDHF")
    ax.set_xlabel("paper-style site label (1-60)")
    ax.set_ylabel("Trotter steps / model time")
    ax.set_yticks(range(len(times)), [f"{s.steps} / t={s.time:g}" for s in hardware])

    ax = axes[2, 1]
    site_index = 45
    ax.plot(times, [s.up[site_index] for s in hardware], "o-", color="#5b2a86", lw=2, label="hardware raw")
    ax.plot(times, [s.up[site_index] for s in tdhf], "s--", color="#c43c39", lw=2, label="TDHF")
    ax.axhline(0.5, color="#737780", ls="--", lw=1)
    ax.set_title("paper site 46 spin-up occupation")
    ax.set_xlabel("model time t")
    ax.set_ylabel("n_up")
    ax.set_ylim(0.0, 1.02)
    ax.grid(True, color="#d9dde3", alpha=0.7)
    ax.legend()

    fig.suptitle("TDHF / mean-field classical baseline vs sparse 120q hardware", fontsize=14)
    fig.text(
        0.01,
        0.01,
        "TDHF is a fast qualitative baseline. It keeps only a self-consistent one-body field and drops many-body entanglement/correlations.",
        fontsize=8.5,
        color="#4f535a",
    )
    fig.savefig(out_path, bbox_inches="tight", pad_inches=0.2)


def write_summary(
    path: Path,
    diagnostics: dict[str, float],
    metric_rows: list[dict[str, float]],
    args: argparse.Namespace,
) -> None:
    with path.open("w", encoding="ascii") as f:
        f.write("# TDHF / Mean-Field Hubbard Baseline\n\n")
        f.write("This is a fast classical sanity baseline for the 60-site Fermi-Hubbard material view.\n\n")
        f.write("Mean-field equation:\n\n")
        f.write("```text\n")
        f.write("i d psi_i_up / dt   = -t_h(psi_{i+1,up} + psi_{i-1,up}) + U <n_i_down> psi_i_up\n")
        f.write("i d psi_i_down / dt = -t_h(psi_{i+1,down} + psi_{i-1,down}) + U <n_i_up> psi_i_down\n")
        f.write("```\n\n")
        f.write("## Parameters\n\n")
        f.write(f"- sites: {args.sites}\n")
        f.write(f"- hopping t_h: {args.hopping}\n")
        f.write(f"- onsite U: {args.u_onsite}\n")
        f.write(f"- internal integration dt: {args.dt_internal}\n")
        f.write("- initial state: Neel Slater determinant, up on even repo sites and down on odd repo sites\n\n")
        f.write("## Diagnostics\n\n")
        f.write(f"- elapsed wall time: {diagnostics['elapsed_s']:.6f} s\n")
        f.write(f"- internal unitary mean-field steps: {int(diagnostics['internal_steps'])}\n")
        f.write(f"- max particle-number error at final time: {diagnostics['max_particle_number_error']:.3e}\n")
        f.write(f"- final occupation range: [{diagnostics['min_occupation']:.6f}, {diagnostics['max_occupation']:.6f}]\n\n")
        f.write("## Hardware Raw vs TDHF RMSE\n\n")
        f.write("| steps | time | up RMSE | charge RMSE | spin RMSE | paper site 46 up hw | paper site 46 up TDHF |\n")
        f.write("|---:|---:|---:|---:|---:|---:|---:|\n")
        for row in metric_rows:
            f.write(
                f"| {int(row['steps'])} | {row['time']:.1f} | {row['up_rmse']:.6f} | "
                f"{row['charge_rmse']:.6f} | {row['spin_rmse']:.6f} | "
                f"{row['paper_site46_up_hardware']:.6f} | {row['paper_site46_up_tdhf']:.6f} |\n"
            )
        f.write("\n## Interpretation\n\n")
        f.write(
            "TDHF is useful as a quick qualitative material model, but it is not a controlled replacement "
            "for TDVP/MPS in this interacting many-body regime. Agreement in broad relaxation toward "
            "half filling is a sanity check; disagreement in spin/charge detail is expected because "
            "mean-field drops connected correlations and entanglement.\n"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--outdir", type=Path, default=Path("results_recomputed/tdhf_mean_field_120q_sparse_20260626"))
    parser.add_argument("--sites", type=int, default=60)
    parser.add_argument("--hopping", type=float, default=1.0)
    parser.add_argument("--u-onsite", type=float, default=-2.0)
    parser.add_argument("--dt-internal", type=float, default=0.02)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    tdhf, diagnostics = evolve_tdhf(
        sites=args.sites,
        target_times=[(steps, time_value) for steps, time_value, _ in DEFAULT_RUNS],
        dt_internal=args.dt_internal,
        hopping=args.hopping,
        u_onsite=args.u_onsite,
    )
    hardware = [load_hardware_snapshot(steps, time_value, run_dir, args.sites) for steps, time_value, run_dir in DEFAULT_RUNS]

    write_profiles(args.outdir / "tdhf_profiles.csv", "tdhf_mean_field", tdhf)
    write_profiles(args.outdir / "hardware_raw_profiles.csv", "hardware_raw", hardware)
    metric_rows = write_metrics(args.outdir / "hardware_vs_tdhf_metrics.csv", hardware, tdhf)
    plot_comparison(args.outdir / "tdhf_vs_hardware_material_view.png", hardware, tdhf)
    write_summary(args.outdir / "tdhf_mean_field_summary.md", diagnostics, metric_rows, args)

    print(args.outdir / "tdhf_mean_field_summary.md")
    print(args.outdir / "hardware_vs_tdhf_metrics.csv")
    print(args.outdir / "tdhf_vs_hardware_material_view.png")


if __name__ == "__main__":
    main()
