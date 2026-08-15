"""Generate the equilibrium and energy figures for chapter 6.

Run with: .venv/Scripts/python.exe scripts/figures/ch06_equilibrium.py
Outputs committed to content/part1-foundations/figures/:
  approach-equilibrium.svg  amounts of A and B settling while exchange continues

The energy-coupling figure that used to live here was replaced by the
{chem-coupling} widget in chapter 7: a climb drawn beside a drop reads as two
separate reactions, and coupling is one pathway through a shared intermediate.
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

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
