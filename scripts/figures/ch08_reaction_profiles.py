"""Generate the reaction-profile figures for chapter 8.

Run with: .venv/Scripts/python.exe scripts/figures/ch08_reaction_profiles.py
Outputs committed to content/part1-foundations/figures/:
  reaction-profile.svg   energy vs progress: the activation barrier and the delta G drop
  catalysed-profile.svg  the same drop by two routes: with and without a catalyst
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

START, END = 1.0, 0.25
BUMP_X, DROP_X = 0.42, 0.58


def profile(x, peak_height):
    s = 1 / (1 + np.exp(-(x - DROP_X) / 0.055))
    base = START + (END - START) * s
    bump = peak_height * np.exp(-((x - BUMP_X) ** 2) / (2 * 0.013))
    return base + bump


def style_axes(ax):
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 2.15)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("progress of reaction", fontsize=10, color=MUTED)
    ax.set_ylabel("energy", fontsize=10, color=MUTED)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(FAINT)
    ax.spines["bottom"].set_color(FAINT)


def double_arrow(ax, x, y0, y1, colour):
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="<|-|>",
                                 mutation_scale=11, linewidth=1.5,
                                 color=colour))


x = np.linspace(0, 1, 400)

# ----------------------------------------------------------- reaction profile
fig, ax = plt.subplots(figsize=(6.4, 3.7))

y = profile(x, 0.85)
peak = y.max()

ax.plot(x, y, color=INK, linewidth=2.3)
ax.hlines(START, 0, 0.55, color=FAINT, linewidth=0.9, linestyle=":")
ax.hlines(END, 0.75, 1, color=FAINT, linewidth=0.9, linestyle=":")

double_arrow(ax, BUMP_X, START, peak, AMBER)
ax.text(BUMP_X + 0.035, (START + peak) / 2, "activation\nenergy",
        fontsize=9.5, color="#b45309", va="center")

double_arrow(ax, 0.92, START, END, BLUE)
ax.text(0.905, (START + END) / 2, "ΔG", fontsize=10.5, color=BLUE,
        va="center", ha="right")

ax.text(0.03, START + 0.09, "glucose + O₂", fontsize=9.5, color=INK)
ax.text(0.79, END - 0.14, "CO₂ + water", fontsize=9.5, color=INK)

style_axes(ax)
fig.tight_layout()
fig.savefig(OUT / "reaction-profile.svg", bbox_inches="tight")
plt.close(fig)
print("wrote reaction-profile.svg")

# ---------------------------------------------------------- catalysed profile
fig, ax = plt.subplots(figsize=(6.4, 3.7))

y_plain = profile(x, 0.85)
y_cat = profile(x, 0.26)

ax.plot(x, y_plain, color=AMBER, linewidth=2.1)
ax.plot(x, y_cat, color=BLUE, linewidth=2.3)
ax.hlines(START, 0, 0.55, color=FAINT, linewidth=0.9, linestyle=":")
ax.hlines(END, 0.75, 1, color=FAINT, linewidth=0.9, linestyle=":")

ax.text(BUMP_X, y_plain.max() + 0.07, "without catalase", fontsize=9.5,
        color="#b45309", ha="center")
ax.text(BUMP_X, y_cat.max() + 0.07, "with catalase", fontsize=9.5,
        color="#1d4ed8", ha="center")

double_arrow(ax, 0.92, START, END, MUTED)
ax.text(0.905, (START + END) / 2, "ΔG unchanged", fontsize=9.5, color=MUTED,
        va="center", ha="right")

ax.text(0.03, START + 0.09, "H₂O₂", fontsize=9.5, color=INK)
ax.text(0.79, END - 0.14, "water + O₂", fontsize=9.5, color=INK)

style_axes(ax)
fig.tight_layout()
fig.savefig(OUT / "catalysed-profile.svg", bbox_inches="tight")
plt.close(fig)
print("wrote catalysed-profile.svg")
