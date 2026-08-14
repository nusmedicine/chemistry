"""Generate the biologically relevant elements periodic-table figure for chapter 1.

Run with: .venv/Scripts/python.exe scripts/figures/ch01_bio_elements.py
Output is committed to content/part1-foundations/figures/bio-elements.svg
"""

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Rectangle

OUT = Path(__file__).resolve().parents[2] / "content" / "part1-foundations" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

# (symbol, period, group) for main-group elements of periods 1-4 (s+p blocks).
ELEMENTS = [
    ("H", 1, 1), ("He", 1, 18),
    ("Li", 2, 1), ("Be", 2, 2), ("B", 2, 13), ("C", 2, 14), ("N", 2, 15),
    ("O", 2, 16), ("F", 2, 17), ("Ne", 2, 18),
    ("Na", 3, 1), ("Mg", 3, 2), ("Al", 3, 13), ("Si", 3, 14), ("P", 3, 15),
    ("S", 3, 16), ("Cl", 3, 17), ("Ar", 3, 18),
    ("K", 4, 1), ("Ca", 4, 2),
]

CHNOPS = {"C", "H", "N", "O", "P", "S"}
IONS = {"Na", "K", "Ca", "Mg", "Cl"}

COL = {
    "chnops": "#2563eb",
    "ions": "#f59e0b",
    "other": "#e2e8f0",
}

fig, ax = plt.subplots(figsize=(8.2, 3.4))

for sym, period, group in ELEMENTS:
    x, y = group, -period
    if sym in CHNOPS:
        fc, tc = COL["chnops"], "white"
    elif sym in IONS:
        fc, tc = COL["ions"], "#1c1917"
    else:
        fc, tc = COL["other"], "#64748b"
    ax.add_patch(Rectangle((x, y), 0.92, 0.92, facecolor=fc, edgecolor="white"))
    ax.text(x + 0.46, y + 0.46, sym, ha="center", va="center", fontsize=11,
            color=tc, fontweight="bold")

# trace elements note
ax.text(4.5, -2.2, "also needed in traces:", fontsize=9, color="#475569")
for i, sym in enumerate(["Fe", "Zn", "Cu", "I", "Se"]):
    x = 4.5 + i * 1.05
    ax.add_patch(Rectangle((x, -3.4), 0.92, 0.92, facecolor="#94a3b8",
                           edgecolor="white"))
    ax.text(x + 0.46, -2.94, sym, ha="center", va="center", fontsize=10,
            color="white", fontweight="bold")

# legend
legend_items = [
    (COL["chnops"], "the big six (CHNOPS)"),
    (COL["ions"], "dissolved ions (electrolytes)"),
    ("#94a3b8", "trace elements"),
]
for i, (c, label) in enumerate(legend_items):
    y = -5.0 - i * 0.75
    ax.add_patch(Rectangle((1, y), 0.55, 0.55, facecolor=c, edgecolor="white"))
    ax.text(1.75, y + 0.28, label, fontsize=9.5, va="center", color="#334155")

ax.set_xlim(0.5, 19.5)
ax.set_ylim(-7.4, -0.2)
ax.set_aspect("equal")
ax.axis("off")

fig.tight_layout()
fig.savefig(OUT / "bio-elements.svg", bbox_inches="tight")
print("wrote", OUT / "bio-elements.svg")
