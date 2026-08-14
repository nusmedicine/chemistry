"""Generate the bonding diagrams for chapter 2.

Run with: .venv/Scripts/python.exe scripts/figures/ch02_bonding_diagrams.py
Outputs committed to content/part1-foundations/figures/:
  ionic-transfer.svg   sodium's electron moves to chlorine; both end as ions
  nacl-lattice.svg     alternating ions in a salt crystal
  covalent-sharing.svg dot-and-cross overlap for single, double, triple bonds
"""

import math
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Circle, FancyArrowPatch

OUT = Path(__file__).resolve().parents[2] / "content" / "part1-foundations" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

INK = "#0f172a"
FAINT = "#94a3b8"
MUTED = "#475569"
BLUE = "#2563eb"
AMBER = "#f59e0b"

SHELL_R = [0.42, 0.68, 0.94, 1.20]


def draw_atom(ax, cx, cy, shells, symbol, label=None, charge=None,
              amber_electron=None):
    """Shell diagram. amber_electron = (shell_index, slot_index) drawn amber."""
    ax.add_patch(Circle((cx, cy), 0.26, facecolor="#e2e8f0", edgecolor=FAINT,
                        linewidth=0.9, zorder=3))
    ax.text(cx, cy, symbol, ha="center", va="center", fontsize=11,
            fontweight="bold", color=INK, zorder=4)
    for s, n in enumerate(shells):
        r = SHELL_R[s]
        ax.add_patch(Circle((cx, cy), r, facecolor="none", edgecolor=FAINT,
                            linewidth=0.8, zorder=1))
        for i in range(n):
            a = 2 * math.pi * i / n + math.pi / 2
            colour = AMBER if amber_electron == (s, i) else BLUE
            ax.add_patch(Circle((cx + r * math.cos(a), cy + r * math.sin(a)),
                                0.045, facecolor=colour, edgecolor="none",
                                zorder=2))
    if charge:
        rmax = SHELL_R[len(shells) - 1]
        ax.text(cx + rmax + 0.08, cy + rmax, charge, fontsize=12,
                fontweight="bold", color=AMBER if "+" in charge else BLUE)
    if label:
        ax.text(cx, cy - SHELL_R[len(shells) - 1] - 0.28, label, ha="center",
                va="top", fontsize=9, color=MUTED)


# ---------------------------------------------------------------- ionic transfer
fig, ax = plt.subplots(figsize=(8.6, 3.0))

draw_atom(ax, 1.4, 1.6, [2, 8, 1], "Na", "sodium  2, 8, 1",
          amber_electron=(2, 0))
draw_atom(ax, 4.4, 1.6, [2, 8, 7], "Cl", "chlorine  2, 8, 7")

# curved arrow: Na's outer electron to Cl's outer shell gap
ax.add_patch(FancyArrowPatch((1.4, 1.6 + SHELL_R[2] + 0.06),
                             (4.4, 1.6 + SHELL_R[2] + 0.06),
                             connectionstyle="arc3,rad=-0.35",
                             arrowstyle="-|>", mutation_scale=14,
                             linewidth=1.6, color=AMBER, zorder=5))

ax.text(6.05, 1.6, "→", fontsize=20, ha="center", va="center", color=MUTED)

draw_atom(ax, 7.4, 1.6, [2, 8], "Na", "2, 8 — full", charge="+")
draw_atom(ax, 10.0, 1.6, [2, 8, 8], "Cl", "2, 8, 8 — full", charge="−",
          amber_electron=(2, 0))

ax.set_xlim(0, 11.4)
ax.set_ylim(-0.4, 3.3)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig(OUT / "ionic-transfer.svg", bbox_inches="tight")
plt.close(fig)
print("wrote ionic-transfer.svg")

# ---------------------------------------------------------------- NaCl lattice
fig, ax = plt.subplots(figsize=(6.4, 4.2))

R_NA = 0.28
R_CL = 0.46
SPACING = 1.05
for row in range(4):
    for col in range(5):
        x, y = col * SPACING, row * SPACING
        if (row + col) % 2 == 0:
            ax.add_patch(Circle((x, y), R_CL, facecolor="#bfdbfe",
                                edgecolor=BLUE, linewidth=1.0))
            ax.text(x, y, "Cl⁻", ha="center", va="center", fontsize=9,
                    color="#1e40af", fontweight="bold")
        else:
            ax.add_patch(Circle((x, y), R_NA, facecolor="#fde68a",
                                edgecolor=AMBER, linewidth=1.0))
            ax.text(x, y, "Na⁺", ha="center", va="center", fontsize=8,
                    color="#92400e", fontweight="bold")

ax.text(2.1, -1.0,
        "one layer of the lattice — the stack repeats in every direction",
        ha="center", fontsize=9, color=MUTED)

ax.set_xlim(-0.7, 4.9)
ax.set_ylim(-1.35, 3.85)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig(OUT / "nacl-lattice.svg", bbox_inches="tight")
plt.close(fig)
print("wrote nacl-lattice.svg")

# ------------------------------------------------------------ covalent sharing
fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.0))

PANELS = [
    ("H", "H", 1, 0, "H–H — one shared pair\n(single bond)"),
    ("O", "O", 2, 4, "O=O — two shared pairs\n(double bond)"),
    ("N", "N", 3, 2, "N≡N — three shared pairs\n(triple bond)"),
]

for ax, (a_sym, b_sym, pairs, lone, title) in zip(axes, PANELS):
    ax.add_patch(Circle((-0.52, 0), 0.82, facecolor="none", edgecolor=FAINT,
                        linewidth=1.1))
    ax.add_patch(Circle((0.52, 0), 0.82, facecolor="none", edgecolor=FAINT,
                        linewidth=1.1))
    ax.text(-0.85, 0, a_sym, ha="center", va="center", fontsize=13,
            fontweight="bold", color=INK)
    ax.text(0.85, 0, b_sym, ha="center", va="center", fontsize=13,
            fontweight="bold", color=INK)

    # shared pairs stacked in the overlap: left atom's electron as a dot,
    # right atom's as a cross
    for p in range(pairs):
        y = (p - (pairs - 1) / 2) * 0.34
        ax.plot(-0.07, y, "o", markersize=5, color=BLUE)
        ax.plot(0.07, y, "x", markersize=5.5, color=AMBER, markeredgewidth=1.8)

    # non-bonding electrons on the outer arcs, in pairs
    n_lone_pairs = lone // 2
    for lp in range(n_lone_pairs):
        base = math.pi - (lp - (n_lone_pairs - 1) / 2) * 0.85
        for side, sym_x, colour, marker in ((-0.52, -1, BLUE, "o"),
                                            (0.52, 1, AMBER, "x")):
            a = base if sym_x < 0 else math.pi - base
            x = side + 0.62 * math.cos(a)
            for dy in (-0.08, 0.08):
                y = 0.62 * math.sin(a) + dy
                if marker == "o":
                    ax.plot(x, y, "o", markersize=5, color=colour)
                else:
                    ax.plot(x, y, "x", markersize=5.5, color=colour,
                            markeredgewidth=1.8)

    ax.text(0, -1.32, title, ha="center", va="top", fontsize=9.5, color=MUTED)
    ax.set_xlim(-1.75, 1.75)
    ax.set_ylim(-2.05, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

fig.tight_layout()
fig.savefig(OUT / "covalent-sharing.svg", bbox_inches="tight")
plt.close(fig)
print("wrote covalent-sharing.svg")
