"""Generate the pH-of-body-fluids scale figure for chapter 5.

Run with: .venv/Scripts/python.exe scripts/figures/ch05_ph_scale.py
Output is committed to content/part1-foundations/figures/ph-scale.svg
"""

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

OUT = Path(__file__).resolve().parents[2] / "content" / "part1-foundations" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

fig, ax = plt.subplots(figsize=(8.2, 2.4))

# scale line
ax.hlines(0, 0, 14, color="#94a3b8", linewidth=2, zorder=1)
for t in range(15):
    ax.vlines(t, -0.06, 0.06, color="#94a3b8", linewidth=1)
    ax.text(t, -0.22, str(t), ha="center", va="top", fontsize=8, color="#475569")

# arterial blood band
ax.axvspan(7.35, 7.45, ymin=0.28, ymax=0.72, color="#f59e0b", alpha=0.9, zorder=2)

points = [
    # (pH, label, above?)
    (1.8, "gastric acid\n(pH 1.5–2)", False),
    (6.0, "urine\n(typical)", True),
    (7.0, "pure water", False),
    (7.4, "arterial blood\n(7.35–7.45)", True),
    (8.3, "pancreatic\nsecretions", False),
]

for ph, label, above in points:
    ax.plot([ph], [0], marker="o", markersize=6, color="#1d4ed8", zorder=3)
    y = 0.42 if above else -0.52
    va = "bottom" if above else "top"
    ax.annotate(
        label,
        xy=(ph, 0.04 if above else -0.04),
        xytext=(ph, y),
        ha="center",
        va=va,
        fontsize=9,
        color="#0f172a",
        arrowprops={"arrowstyle": "-", "color": "#94a3b8", "linewidth": 0.8},
    )

ax.set_xlim(-0.4, 14.4)
ax.set_ylim(-1.05, 1.05)
ax.axis("off")
fig.tight_layout()
fig.savefig(OUT / "ph-scale.svg", bbox_inches="tight")
print("wrote", OUT / "ph-scale.svg")
