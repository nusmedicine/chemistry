"""Generate the atom-bookkeeping figure for chapter 4 (chemical reactions).

Run with: .venv/Scripts/python.exe scripts/figures/ch04_reaction_audit.py
Output is committed to content/part1-foundations/figures/reaction-audit.svg
"""

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Circle

OUT = Path(__file__).resolve().parents[2] / "content" / "part1-foundations" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

INK = "#0f172a"
MUTED = "#475569"
FAINT = "#94a3b8"

COLORS = {"C": "#334155", "H": "#ffffff", "O": "#dc2626"}
TEXTC = {"C": "white", "H": "#475569", "O": "white"}
R = {"C": 0.30, "H": 0.20, "O": 0.28}


def atom(ax, x, y, sym):
    ax.add_patch(Circle((x, y), R[sym], facecolor=COLORS[sym],
                        edgecolor=FAINT, linewidth=0.9, zorder=3))
    ax.text(x, y, sym, ha="center", va="center", fontsize=8,
            fontweight="bold", color=TEXTC[sym], zorder=4)


def bond(ax, x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color=FAINT, linewidth=1.4, zorder=1)


def methane(ax, cx, cy):
    for dx, dy in ((0, 0.62), (0, -0.62), (0.62, 0), (-0.62, 0)):
        bond(ax, cx, cy, cx + dx, cy + dy)
        atom(ax, cx + dx, cy + dy, "H")
    atom(ax, cx, cy, "C")


def o2(ax, cx, cy):
    bond(ax, cx - 0.34, cy, cx + 0.34, cy)
    atom(ax, cx - 0.34, cy, "O")
    atom(ax, cx + 0.34, cy, "O")


def co2(ax, cx, cy):
    bond(ax, cx - 0.68, cy, cx + 0.68, cy)
    atom(ax, cx - 0.68, cy, "O")
    atom(ax, cx + 0.68, cy, "O")
    atom(ax, cx, cy, "C")


def water(ax, cx, cy):
    for dx, dy in ((-0.5, -0.35), (0.5, -0.35)):
        bond(ax, cx, cy, cx + dx, cy + dy)
        atom(ax, cx + dx, cy + dy, "H")
    atom(ax, cx, cy, "O")


fig, ax = plt.subplots(figsize=(8.8, 3.4))

# left side: CH4 + 2 O2
methane(ax, 1.0, 1.7)
ax.text(2.0, 1.7, "+", fontsize=14, ha="center", va="center", color=MUTED)
o2(ax, 2.9, 2.15)
o2(ax, 2.9, 1.25)

ax.text(4.15, 1.7, "→", fontsize=18, ha="center", va="center", color=MUTED)

# right side: CO2 + 2 H2O
co2(ax, 5.5, 1.7)
ax.text(6.6, 1.7, "+", fontsize=14, ha="center", va="center", color=MUTED)
water(ax, 7.5, 2.2)
water(ax, 7.5, 1.15)

# labels under each species
ax.text(1.0, 0.62, "CH₄", ha="center", fontsize=10, color=INK)
ax.text(2.9, 0.62, "2 O₂", ha="center", fontsize=10, color=INK)
ax.text(5.5, 0.62, "CO₂", ha="center", fontsize=10, color=INK)
ax.text(7.5, 0.42, "2 H₂O", ha="center", fontsize=10, color=INK)

# the audit
ax.text(1.95, -0.15, "1 C · 4 H · 4 O", ha="center", fontsize=10.5,
        color=MUTED, fontweight="bold")
ax.text(6.5, -0.15, "1 C · 4 H · 4 O", ha="center", fontsize=10.5,
        color=MUTED, fontweight="bold")
ax.text(4.15, -0.15, "=", ha="center", fontsize=12, color=MUTED)

ax.set_xlim(0, 8.6)
ax.set_ylim(-0.55, 3.0)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig(OUT / "reaction-audit.svg", bbox_inches="tight")
print("wrote", OUT / "reaction-audit.svg")
