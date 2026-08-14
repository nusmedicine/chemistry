"""Generate the blood-concentration log-scale figure for chapter 4.

Run with: .venv/Scripts/python.exe scripts/figures/ch04_blood_scale.py
Output is committed to content/part1-foundations/figures/blood-scale.svg
"""

import math
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

OUT = Path(__file__).resolve().parents[2] / "content" / "part1-foundations" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

# (label, concentration in mol/L, above the line?)
POINTS = [
    ("H⁺\n40 nmol/L", 40e-9, True),
    ("iron\n18 µmol/L", 18e-6, False),
    ("calcium\n2.4 mmol/L", 2.4e-3, True),
    ("glucose\n5 mmol/L", 5e-3, False),
    ("sodium\n140 mmol/L", 0.14, True),
]

TICKS = [
    (1e-9, "1 nmol/L"),
    (1e-6, "1 µmol/L"),
    (1e-3, "1 mmol/L"),
    (1, "1 mol/L"),
]

fig, ax = plt.subplots(figsize=(8.4, 2.6))

lo, hi = math.log10(3e-10), math.log10(3)
ax.hlines(0, lo, hi, color="#94a3b8", linewidth=2, zorder=1)

for value, label in TICKS:
    x = math.log10(value)
    ax.vlines(x, -0.07, 0.07, color="#94a3b8", linewidth=1.2)
    ax.text(x, -0.24, label, ha="center", va="top", fontsize=8.5,
            color="#475569")

for label, value, above in POINTS:
    x = math.log10(value)
    ax.plot([x], [0], marker="o", markersize=6, color="#1d4ed8", zorder=3)
    y = 0.34 if above else -0.62
    va = "bottom" if above else "top"
    ax.annotate(label, xy=(x, 0.05 if above else -0.05), xytext=(x, y),
                ha="center", va=va, fontsize=8.8, color="#0f172a",
                arrowprops={"arrowstyle": "-", "color": "#94a3b8",
                            "linewidth": 0.8})

ax.set_xlim(lo - 0.3, hi + 0.3)
ax.set_ylim(-1.25, 1.15)
ax.axis("off")
fig.tight_layout()
fig.savefig(OUT / "blood-scale.svg", bbox_inches="tight")
print("wrote", OUT / "blood-scale.svg")
