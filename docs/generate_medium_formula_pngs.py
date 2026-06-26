from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


OUT = Path(__file__).with_name("medium_formula_pngs")
OUT.mkdir(exist_ok=True)


FORMULAS = [
    (
        "01_hamiltonian.png",
        [
            r"$H=-t_h\sum_{i,\sigma}\left(c^\dagger_{i,\sigma}c_{i+1,\sigma}+c^\dagger_{i+1,\sigma}c_{i,\sigma}\right)$",
            r"$\quad + U\sum_i n_{i,\uparrow}n_{i,\downarrow}-\mu\sum_{i,\sigma}n_{i,\sigma}$",
        ],
        30,
    ),
    (
        "02_pair_interleaved_jw_ordering.png",
        [
            r"$\{c_{0,\downarrow},c_{0,\uparrow},c_{1,\uparrow},c_{1,\downarrow},c_{2,\downarrow},c_{2,\uparrow},c_{3,\uparrow},c_{3,\downarrow},\ldots\}$",
            r"$\rightarrow\ q_0,q_1,\ldots,q_{2L-1}$",
        ],
        30,
    ),
    (
        "03_fswap_identity.png",
        [r"$\mathrm{fSWAP}=\mathrm{SWAP}\cdot\mathrm{CZ}$"],
        34,
    ),
    (
        "04_fswap_matrix.png",
        [
            r"$\mathrm{fSWAP}=$",
            "[ 1  0  0   0 ]",
            "[ 0  0  1   0 ]",
            "[ 0  1  0   0 ]",
            "[ 0  0  0  -1 ]",
        ],
        34,
    ),
    (
        "05_resource_scaling.png",
        [
            r"$D_{2Q}=5\,n_{\mathrm{step}}+2$",
            r"$N_{2Q}=(5L-2)n_{\mathrm{step}}+2(L-1)-1$",
        ],
        34,
    ),
    (
        "06_resource_example_l30_steps8.png",
        [
            r"$D_{2Q}=5\cdot 8+2=42$",
            r"$N_{2Q}=(5\cdot 30-2)\cdot 8+2(30-1)-1=1241$",
        ],
        34,
    ),
]


def render_formula(filename: str, lines: list[str], fontsize: int) -> None:
    fig = plt.figure(figsize=(12, max(1.4, 0.75 * len(lines))), dpi=220)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()

    top = 0.5 + 0.18 * (len(lines) - 1)
    for idx, line in enumerate(lines):
        ax.text(
            0.5,
            top - idx * 0.36,
            line,
            ha="center",
            va="center",
            fontsize=fontsize if line.startswith("$") else int(fontsize * 0.78),
            family=None if line.startswith("$") else "monospace",
            color="#111111",
        )

    path = OUT / filename
    fig.savefig(path, bbox_inches="tight", pad_inches=0.22, facecolor="white")
    plt.close(fig)


def main() -> None:
    for filename, lines, fontsize in FORMULAS:
        render_formula(filename, lines, fontsize)

    # A quick visual index for choosing upload order in Medium.
    fig = plt.figure(figsize=(10, 12), dpi=180)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    y = 0.96
    ax.text(0.5, y, "Formula PNG index for Medium", ha="center", va="top", fontsize=24, weight="bold")
    y -= 0.08
    for filename, lines, _ in FORMULAS:
        ax.text(0.06, y, filename, ha="left", va="top", fontsize=11, family="monospace", color="#555555")
        y -= 0.045
        for line in lines:
            ax.text(0.5, y, line, ha="center", va="top", fontsize=18, color="#111111")
            y -= 0.075
        y -= 0.035
    fig.savefig(OUT / "00_formula_index.png", bbox_inches="tight", pad_inches=0.25, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
