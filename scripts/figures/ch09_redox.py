"""Generate the redox figures for chapter 9.

Run with: .venv/Scripts/python.exe scripts/figures/ch09_redox.py
Outputs committed to content/part1-foundations/figures/:
  carbon-ladder.svg     one carbon from methane down to CO2, energy falling
  electron-shuttle.svg  NAD+/NADH cycling electrons from food to oxygen
"""

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import FancyArrowPatch

OUT = Path(__file__).resolve().parents[2] / "content" / "part1-foundations" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

INK = "#0f172a"
FAINT = "#94a3b8"
MUTED = "#475569"
BLUE = "#2563eb"
AMBER = "#f59e0b"
RED = "#dc2626"

# --------------------------------------------------------------- carbon ladder
fig, ax = plt.subplots(figsize=(7.6, 4.2))

rungs = [
    ("CH₄", "methane", 4.4),
    ("CH₃OH", "methanol", 3.5),
    ("HCHO", "formaldehyde", 2.6),
    ("HCOOH", "formic acid", 1.7),
    ("CO₂", "carbon dioxide", 0.8),
]
XW = 0.9  # rung width
for i, (formula, name, y) in enumerate(rungs):
    x0 = 0.35 + i * 1.15
    ax.hlines(y, x0, x0 + XW, color=INK, linewidth=2.4)
    ax.text(x0 + XW / 2, y + 0.13, formula, ha="center", va="bottom",
            fontsize=11, color=INK)
    ax.text(x0 + XW / 2, y - 0.16, name, ha="center", va="top",
            fontsize=8.5, color=MUTED)
    if i < len(rungs) - 1:
        nx0 = 0.35 + (i + 1) * 1.15
        ny = rungs[i + 1][2]
        ax.add_patch(FancyArrowPatch((x0 + XW + 0.04, y - 0.28),
                                     (nx0 + 0.12, ny + 0.30),
                                     arrowstyle="-|>", mutation_scale=11,
                                     linewidth=1.4, color=BLUE))

ax.text(3.2, 4.55, "each step down: lose 2 H or gain 1 O — an oxidation, releasing energy",
        fontsize=9.5, color="#1d4ed8", ha="center")

ax.annotate("fat carbons start\nabout here", xy=(1.05, 4.15), xytext=(0.5, 3.0),
            fontsize=8.8, color="#b45309", ha="center",
            arrowprops=dict(arrowstyle="-|>", color=AMBER, linewidth=1.3))
ax.annotate("carbohydrate carbons\nstart about here", xy=(2.2, 3.25),
            xytext=(1.9, 1.9), fontsize=8.8, color="#b45309", ha="center",
            arrowprops=dict(arrowstyle="-|>", color=AMBER, linewidth=1.3))
ax.text(5.4, 0.35, "fully oxidised —\nthe carbon you exhale", fontsize=8.8,
        color=MUTED, ha="center", va="top")

ax.set_xlim(0, 6.3)
ax.set_ylim(-0.4, 5.0)
ax.set_xticks([])
ax.set_yticks([])
ax.set_ylabel("energy held in the carbon's electrons", fontsize=10, color=MUTED)
for spine in ("top", "right", "bottom"):
    ax.spines[spine].set_visible(False)
ax.spines["left"].set_color(FAINT)

fig.tight_layout()
fig.savefig(OUT / "carbon-ladder.svg", bbox_inches="tight")
plt.close(fig)
print("wrote carbon-ladder.svg")

# ------------------------------------------------------------ electron shuttle
fig, ax = plt.subplots(figsize=(7.6, 3.4))

ax.text(0.9, 1.55, "food carbons\n(electron-rich)", ha="center", va="center",
        fontsize=10.5, color="#b45309")
ax.text(6.7, 1.55, "O₂ → water\n(electron-poor)", ha="center", va="center",
        fontsize=10.5, color=BLUE)

ax.text(3.8, 2.45, "NAD⁺", ha="center", va="center", fontsize=11, color=INK)
ax.text(3.8, 0.65, "NADH", ha="center", va="center", fontsize=11, color=INK)

# cycle arrows between NAD+ and NADH
ax.add_patch(FancyArrowPatch((3.25, 2.25), (3.25, 0.9), arrowstyle="-|>",
                             mutation_scale=12, linewidth=1.6, color=AMBER,
                             connectionstyle="arc3,rad=0.45"))
ax.add_patch(FancyArrowPatch((4.35, 0.9), (4.35, 2.25), arrowstyle="-|>",
                             mutation_scale=12, linewidth=1.6, color=BLUE,
                             connectionstyle="arc3,rad=0.45"))

# electrons in, electrons out
ax.add_patch(FancyArrowPatch((1.75, 1.55), (2.75, 1.55), arrowstyle="-|>",
                             mutation_scale=12, linewidth=1.6, color=AMBER))
ax.text(2.25, 1.72, "electrons", ha="center", fontsize=9, color="#b45309")
ax.add_patch(FancyArrowPatch((4.85, 1.55), (5.85, 1.55), arrowstyle="-|>",
                             mutation_scale=12, linewidth=1.6, color=BLUE))
ax.text(5.35, 1.72, "electrons", ha="center", fontsize=9, color="#1d4ed8")

ax.text(2.6, 0.28, "picking up electrons reduces NAD⁺ to NADH", fontsize=9,
        color="#b45309", ha="center")
ax.text(5.15, 2.82, "handing them on re-oxidises NADH to NAD⁺", fontsize=9,
        color="#1d4ed8", ha="center")
ax.text(5.35, 1.1, "energy captured here\nrecharges ADP to ATP", fontsize=8.8,
        color=MUTED, ha="center", va="top")

ax.set_xlim(0, 7.6)
ax.set_ylim(0, 3.1)
ax.axis("off")

fig.tight_layout()
fig.savefig(OUT / "electron-shuttle.svg", bbox_inches="tight")
plt.close(fig)
print("wrote electron-shuttle.svg")
