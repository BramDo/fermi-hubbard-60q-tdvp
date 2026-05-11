#!/usr/bin/env python3
"""Compare hardware and tensor-network observable profiles."""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any


def display_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(Path.cwd().resolve()).as_posix()
    except Exception:
        return path.as_posix()


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def values(profile: dict[str, Any], field: str) -> list[float]:
    return [float(row[field]) for row in profile["site_rows"]]


def rmse(left: list[float], right: list[float]) -> float:
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(left, right, strict=True)) / len(left))


def metrics(profile: dict[str, Any], reference: dict[str, Any]) -> dict[str, float]:
    sites = len(reference["site_rows"])
    occupation_rmse = rmse(
        values(profile, "n_up") + values(profile, "n_down"),
        values(reference, "n_up") + values(reference, "n_down"),
    )
    charge_rmse = rmse(values(profile, "charge"), values(reference, "charge"))
    spin_rmse = rmse(values(profile, "spin"), values(reference, "spin"))
    double_rmse = rmse(values(profile, "double_occupancy"), values(reference, "double_occupancy"))
    total_charge_error = float(profile["global"]["total_charge"]) - float(reference["global"]["total_charge"])
    total_spin_error = float(profile["global"]["total_spin"]) - float(reference["global"]["total_spin"])
    score = sum(
        [
            occupation_rmse,
            charge_rmse,
            spin_rmse,
            double_rmse,
            abs(total_charge_error) / sites,
            abs(total_spin_error) / sites,
        ]
    ) / 6.0
    return {
        "score": score,
        "occupation_rmse": occupation_rmse,
        "charge_rmse": charge_rmse,
        "spin_rmse": spin_rmse,
        "double_rmse": double_rmse,
        "total_charge_error": total_charge_error,
        "total_spin_error": total_spin_error,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--hardware-summary", type=Path, required=True)
    parser.add_argument("--tdvp-reference", type=Path, required=True)
    parser.add_argument("--quimb-reference", type=Path)
    parser.add_argument("--out-prefix", type=Path, required=True)
    args = parser.parse_args()

    hardware_summary = load_json(args.hardware_summary)
    tdvp_reference = load_json(args.tdvp_reference)

    rows: list[dict[str, Any]] = []
    if args.quimb_reference is not None:
        rows.append(
            {
                "comparison": "quimb staged-circuit MPS vs ITensorMPS TDVP",
                **metrics(load_json(args.quimb_reference), tdvp_reference),
            }
        )

    for name, profile in hardware_summary["observable_suite"]["profiles"].items():
        if profile:
            rows.append({"comparison": f"hardware:{name} vs ITensorMPS TDVP", **metrics(profile, tdvp_reference)})

    csv_path = args.out_prefix.with_suffix(".csv")
    md_path = args.out_prefix.with_suffix(".md")
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "comparison",
        "score",
        "occupation_rmse",
        "charge_rmse",
        "spin_rmse",
        "double_rmse",
        "total_charge_error",
        "total_spin_error",
    ]
    with csv_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    lines = [
        "# Observable Comparison",
        "",
        f"Reference: `{display_path(args.tdvp_reference)}`",
        "",
        "| comparison | score | occupation RMSE | charge RMSE | spin RMSE | double RMSE | total charge err |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in sorted(rows, key=lambda item: float(item["score"])):
        lines.append(
            f"| {row['comparison']} | {row['score']:.5f} | {row['occupation_rmse']:.5f} | "
            f"{row['charge_rmse']:.5f} | {row['spin_rmse']:.5f} | {row['double_rmse']:.5f} | "
            f"{row['total_charge_error']:.5f} |"
        )
    lines += ["", f"CSV: `{display_path(csv_path)}`"]
    md_path.write_text("\n".join(lines) + "\n")
    print(md_path)
    print(csv_path)


if __name__ == "__main__":
    main()
