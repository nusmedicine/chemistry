"""Generate the chapter 17 chemical-moves-of-metabolism figures.

Run with: .venv/Scripts/python.exe scripts/figures/ch17_metabolism.py
Outputs committed to content/part3-bridge/figures/:
  stepwise-burn.svg      one drop (flame) vs the same drop in instalments
  thioester-transfer.svg acetyl moving from a thioester to an alcohol
  aldol-scheme.svg       a C-C bond formed next to a carbonyl
  decarb-scheme.svg      a beta-keto acid losing CO2
  steady-state.svg       closed-bottle equilibrium vs open-basin steady state
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import FancyArrowPatch
from rdkit.Chem import AllChem
from rdkit.Chem.Draw import rdMolDraw2D

ROOT = Path(__file__).resolve().parents[2]
FIGS = ROOT / "content" / "part3-bridge" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)

AMBER_HEX = "#f59e0b"
BLUE_HEX = "#3b82f6"
INK = "#334155"
MUTED = "#64748b"

sns.set_theme(style="white", font="DejaVu Sans")


def draw_reaction(smiles, name, width=760, height=200):
    rxn = AllChem.ReactionFromSmarts(smiles, useSmiles=True)
    d = rdMolDraw2D.MolDraw2DSVG(width, height)
    d.drawOptions().bondLineWidth = 2
    d.drawOptions().padding = 0.08
    d.DrawReaction(rxn)
    d.FinishDrawing()
    (FIGS / name).write_text(d.GetDrawingText(), encoding="utf-8")
    print(f"wrote {name}")


# ------------------------------------------------------------- stepwise burn
fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.6))

ax = axes[0]
ax.hlines(2.6, 0.2, 1.4, color="#b45309", lw=2.6)
ax.text(0.8, 2.72, "glucose + O₂", ha="center", fontsize=10.5, color="#b45309")
ax.hlines(0.2, 1.8, 3.0, color=INK, lw=2.6)
ax.text(2.4, 0.32, "CO₂ + water", ha="center", fontsize=10.5, color=INK)
ax.add_patch(FancyArrowPatch((1.6, 2.6), (1.6, 0.2), arrowstyle="-|>",
                             mutation_scale=16, lw=2.4, color="#dc2626"))
ax.text(1.78, 1.5, "one drop,\nall of it heat", fontsize=9.5, color="#dc2626", va="center")
ax.set_title("in a flame", fontsize=11, color=INK)

ax = axes[1]
n_steps = 10
y_top, y_bot = 2.6, 0.2
xs = 0.2
step_w = 0.27
capture = {2: ("NADH", BLUE_HEX), 4: ("ATP", AMBER_HEX), 6: ("NADH", BLUE_HEX), 8: ("ATP", AMBER_HEX)}
for i in range(n_steps):
    y1 = y_top - (y_top - y_bot) * i / n_steps
    y2 = y_top - (y_top - y_bot) * (i + 1) / n_steps
    x0 = xs + i * step_w
    ax.hlines(y1, x0, x0 + step_w, color=INK, lw=1.8)
    ax.vlines(x0 + step_w, y1, y2, color=INK, lw=1.2)
    if i in capture:
        label, colour = capture[i]
        ax.add_patch(FancyArrowPatch((x0 + step_w + 0.02, (y1 + y2) / 2),
                                     (x0 + step_w + 0.34, (y1 + y2) / 2 + 0.28),
                                     arrowstyle="-|>", mutation_scale=9,
                                     lw=1.3, color=colour))
        ax.text(x0 + step_w + 0.38, (y1 + y2) / 2 + 0.34, label,
                fontsize=8.6, color=colour)
ax.hlines(y_bot, xs + n_steps * step_w, xs + n_steps * step_w + 0.7, color=INK, lw=2.6)
ax.text(0.8, 2.72, "glucose + O₂", ha="center", fontsize=10.5, color="#b45309")
ax.text(xs + n_steps * step_w + 0.35, 0.02, "CO₂ + water", ha="center",
        va="top", fontsize=10.5, color=INK)
ax.set_title("in a cell", fontsize=11, color=INK)
ax.text(1.8, -0.18, "the same drop, in instalments — some captured", ha="center",
        fontsize=9.5, color=MUTED)

for ax in axes:
    ax.set_xlim(0, 3.9)
    ax.set_ylim(-0.35, 3.05)
    ax.axis("off")

fig.tight_layout()
fig.savefig(FIGS / "stepwise-burn.svg", bbox_inches="tight")
plt.close(fig)
print("wrote stepwise-burn.svg")


# ----------------------------------------------------------- reaction schemes
# Acetyl transfer: thioester + alcohol -> ordinary ester + free thiol.
draw_reaction("CC(=O)SC.OC>>CC(=O)OC.CS", "thioester-transfer.svg")
# C-C bond formation next to a carbonyl (acetone attacking formaldehyde).
draw_reaction("CC(C)=O.C=O>>CC(=O)CCO", "aldol-scheme.svg")
# A beta-keto acid losing its carboxyl as CO2.
draw_reaction("CC(=O)CC(=O)O>>CC(C)=O.O=C=O", "decarb-scheme.svg")


# -------------------------------------------------------------- steady state
fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.5))

ax = axes[0]
# sealed bottle: rectangle with a lid, liquid level, internal double arrows
ax.plot([0.8, 0.8, 2.2, 2.2], [2.6, 0.3, 0.3, 2.6], color=INK, lw=2)
ax.hlines(2.6, 0.7, 2.3, color=INK, lw=3.2)
ax.fill_between([0.82, 2.18], 0.32, 1.5, color="#dbeafe")
ax.hlines(1.5, 0.82, 2.18, color=BLUE_HEX, lw=1.6)
ax.annotate("", (1.3, 1.95), (1.3, 1.15), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.4))
ax.annotate("", (1.7, 1.15), (1.7, 1.95), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.4))
ax.text(1.5, -0.05, "sealed: exchange continues,\nnothing enters or leaves", ha="center",
        va="top", fontsize=9.5, color=MUTED)
ax.set_title("equilibrium", fontsize=11, color=INK)

ax = axes[1]
# open basin: inflow arrow, outflow arrow, constant level
ax.plot([0.8, 0.8, 2.2, 2.2], [2.3, 0.3, 0.3, 2.3], color=INK, lw=2)
ax.fill_between([0.82, 2.18], 0.32, 1.5, color="#dbeafe")
ax.hlines(1.5, 0.82, 2.18, color=BLUE_HEX, lw=1.6)
ax.add_patch(FancyArrowPatch((0.25, 2.35), (1.0, 1.62), arrowstyle="-|>",
                             mutation_scale=14, lw=2.2, color=AMBER_HEX))
ax.text(0.16, 2.45, "in", fontsize=10, color=AMBER_HEX)
ax.add_patch(FancyArrowPatch((2.18, 0.6), (2.95, 0.35), arrowstyle="-|>",
                             mutation_scale=14, lw=2.2, color=AMBER_HEX))
ax.text(3.0, 0.28, "out", fontsize=10, color=AMBER_HEX)
ax.text(1.5, -0.05, "open: the level holds because\ninflow matches outflow", ha="center",
        va="top", fontsize=9.5, color=MUTED)
ax.set_title("steady state", fontsize=11, color=INK)

for ax in axes:
    ax.set_xlim(-0.1, 3.4)
    ax.set_ylim(-0.75, 2.95)
    ax.set_aspect("equal")
    ax.axis("off")

fig.tight_layout()
fig.savefig(FIGS / "steady-state.svg", bbox_inches="tight")
plt.close(fig)
print("wrote steady-state.svg")
