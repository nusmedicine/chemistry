"""Generate the equilibrium and energy figures for chapter 6.

Run with: .venv/Scripts/python.exe scripts/figures/ch06_equilibrium.py
Outputs committed to content/part1-foundations/figures/:
  approach-equilibrium.svg  amounts of A and B settling while exchange continues
  energy-coupling.svg       downhill, uphill, and coupled reactions as levels
"""

from pathlib import Path

import numpy as np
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

# ------------------------------------------------------- approach to equilibrium
fig, ax = plt.subplots(figsize=(6.8, 3.4))

t = np.linspace(0, 5, 300)
A = 1 / 3 + (2 / 3) * np.exp(-1.4 * t)
B = (2 / 3) * (1 - np.exp(-1.4 * t))

ax.plot(t, A, color=AMBER, linewidth=2.2, label="A")
ax.plot(t, B, color=BLUE, linewidth=2.2, label="B")
ax.axhline(2 / 3, color=FAINT, linewidth=0.9, linestyle=":")
ax.axhline(1 / 3, color=FAINT, linewidth=0.9, linestyle=":")

ax.axvspan(3.2, 5, color="#e2e8f0", alpha=0.5, zorder=0)
ax.text(4.1, 0.9, "equilibrium:\namounts steady,\nexchange continues",
        ha="center", va="center", fontsize=9, color=MUTED)

ax.text(4.85, 2 / 3 + 0.035, "2 parts B", fontsize=9, color="#1d4ed8",
        ha="right")
ax.text(4.85, 1 / 3 + 0.035, "1 part A", fontsize=9, color="#b45309",
        ha="right")

ax.set_xlabel("time", fontsize=10, color=MUTED)
ax.set_ylabel("amount", fontsize=10, color=MUTED)
ax.set_xlim(0, 5)
ax.set_ylim(0, 1.05)
ax.set_xticks([])
ax.set_yticks([])
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)
ax.spines["left"].set_color(FAINT)
ax.spines["bottom"].set_color(FAINT)
ax.legend(loc="center right", frameon=False, fontsize=10)

fig.tight_layout()
fig.savefig(OUT / "approach-equilibrium.svg", bbox_inches="tight")
plt.close(fig)
print("wrote approach-equilibrium.svg")

# ------------------------------------------------------------- energy coupling
fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.3))


def level(ax, x0, x1, y, label, colour=INK):
    ax.hlines(y, x0, x1, color=colour, linewidth=2.4)
    ax.text((x0 + x1) / 2, y + 0.09, label, ha="center", va="bottom",
            fontsize=9.5, color=colour)


def drop_arrow(ax, x, y0, y1, colour, label=None, dx=0.14):
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="-|>",
                                 mutation_scale=13, linewidth=1.6,
                                 color=colour))
    if label:
        ax.text(x + dx, (y0 + y1) / 2, label, fontsize=8.8, color=colour,
                va="center")


# downhill
ax = axes[0]
level(ax, 0.1, 0.9, 1.6, "glucose + O₂", "#b45309")
level(ax, 1.3, 2.1, 0.3, "CO₂ + water")
drop_arrow(ax, 1.1, 1.6, 0.3, BLUE, "happens\nunaided")
ax.set_title("downhill (ΔG negative)", fontsize=10, color=INK)

# uphill
ax = axes[1]
level(ax, 0.1, 0.9, 0.3, "small molecules")
level(ax, 1.3, 2.1, 1.4, "protein", "#b45309")
drop_arrow(ax, 1.1, 0.3, 1.4, "#dc2626", "does not happen\non its own")
ax.set_title("uphill (ΔG positive)", fontsize=10, color=INK)

# coupled
ax = axes[2]
level(ax, 0.05, 0.75, 0.3, "small molecules")
level(ax, 0.95, 1.65, 1.0, "protein", "#b45309")
drop_arrow(ax, 0.85, 0.3, 1.0, "#dc2626")
level(ax, 1.15, 1.85, 1.9, "ATP", BLUE)
level(ax, 2.05, 2.75, 0.55, "ADP", BLUE)
drop_arrow(ax, 1.95, 1.9, 0.55, BLUE)
ax.text(1.45, 2.35, "paired: the big drop pays for the climb",
        ha="center", fontsize=9, color=MUTED)
ax.set_title("coupled — downhill overall", fontsize=10, color=INK)

for ax in axes:
    ax.set_xlim(-0.1, 2.9)
    ax.set_ylim(-0.15, 2.6)
    ax.axis("off")

fig.tight_layout()
fig.savefig(OUT / "energy-coupling.svg", bbox_inches="tight")
plt.close(fig)
print("wrote energy-coupling.svg")
