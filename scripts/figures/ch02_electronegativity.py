"""Generate the electronegativity bar chart for chapter 2.

Run with: .venv/Scripts/python.exe scripts/figures/ch02_electronegativity.py
Output is committed to content/part1-foundations/figures/electronegativity.svg
"""

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

OUT = Path(__file__).resolve().parents[2] / "content" / "part1-foundations" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

# Pauling electronegativities for the body's shortlist, sorted ascending.
DATA = [
    ("K", 0.82, "#f59e0b"),
    ("Na", 0.93, "#f59e0b"),
    ("Ca", 1.00, "#f59e0b"),
    ("Mg", 1.31, "#f59e0b"),
    ("P", 2.19, "#2563eb"),
    ("H", 2.20, "#2563eb"),
    ("C", 2.55, "#2563eb"),
    ("S", 2.58, "#2563eb"),
    ("N", 3.04, "#2563eb"),
    ("Cl", 3.16, "#2563eb"),
    ("O", 3.44, "#2563eb"),
]

fig, ax = plt.subplots(figsize=(7.4, 3.2))
names = [d[0] for d in DATA]
values = [d[1] for d in DATA]
colors = [d[2] for d in DATA]

bars = ax.bar(names, values, color=colors, width=0.65)
for bar, v in zip(bars, values):
    ax.text(bar.get_x() + bar.get_width() / 2, v + 0.06, f"{v:.2f}",
            ha="center", fontsize=8.5, color="#475569")

ax.set_ylabel("electronegativity (pull on shared electrons)", fontsize=9.5, color="#334155")
ax.set_ylim(0, 3.9)
ax.tick_params(axis="x", labelsize=11, colors="#0f172a")
ax.tick_params(axis="y", labelsize=9, colors="#64748b")
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)
ax.spines["left"].set_color("#94a3b8")
ax.spines["bottom"].set_color("#94a3b8")

# annotate the two tiers
ax.text(1.0, 3.55, "metals: weak pull,\ngive electrons up", fontsize=9,
        color="#b45309", ha="center")
ax.text(8.9, 3.72, "O and N: the strong pullers", fontsize=9, color="#1d4ed8",
        ha="center")

fig.tight_layout()
fig.savefig(OUT / "electronegativity.svg", bbox_inches="tight")
print("wrote", OUT / "electronegativity.svg")
