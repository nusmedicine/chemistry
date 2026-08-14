"""Generate the body-composition-by-atom-count figure for chapter 1.

Run with: .venv/Scripts/python.exe scripts/figures/ch01_body_atoms.py
Output is committed to content/part1-foundations/figures/body-atoms.svg
"""

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

OUT = Path(__file__).resolve().parents[2] / "content" / "part1-foundations" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

# Approximate atom-count percentages in the human body.
data = [
    ("hydrogen", 62.0, "#2563eb"),
    ("oxygen", 24.0, "#2563eb"),
    ("carbon", 12.0, "#2563eb"),
    ("nitrogen", 1.1, "#2563eb"),
    ("everything else", 0.9, "#f59e0b"),
]

fig, ax = plt.subplots(figsize=(7.2, 2.6))
names = [d[0] for d in data]
values = [d[1] for d in data]
colors = [d[2] for d in data]

bars = ax.barh(names, values, color=colors, height=0.62)
ax.invert_yaxis()
for bar, v in zip(bars, values):
    ax.text(
        bar.get_width() + 0.8,
        bar.get_y() + bar.get_height() / 2,
        f"{v:g}",
        va="center",
        fontsize=9,
        color="#475569",
    )

ax.set_xlim(0, 70)
ax.set_xlabel("of every 100 atoms in the body", fontsize=10, color="#334155")
ax.tick_params(axis="y", labelsize=10, colors="#0f172a")
ax.tick_params(axis="x", labelsize=9, colors="#64748b")
for spine in ("top", "right", "left"):
    ax.spines[spine].set_visible(False)
ax.spines["bottom"].set_color("#94a3b8")

fig.tight_layout()
fig.savefig(OUT / "body-atoms.svg", bbox_inches="tight")
print("wrote", OUT / "body-atoms.svg")
