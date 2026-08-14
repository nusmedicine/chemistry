"""Generate the chapter 13 ionisation figures.

Run with: .venv/Scripts/python.exe scripts/figures/ch13_ionisation.py
Outputs committed to content/part2-organic/figures/:
  charge-map.svg      carboxyl and amine charge state across the pH scale
  alanine-forms.svg   alanine as cation, zwitterion, anion (RDKit)
"""

import math
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

FIGS = Path(__file__).resolve().parents[2] / "content" / "part2-organic" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

INK = "#0f172a"
FAINT = "#94a3b8"
MUTED = "#475569"
GREY = np.array([203, 213, 225]) / 255  # neutral form
BLUE = np.array([37, 99, 235]) / 255  # negative form
AMBER = np.array([245, 158, 11]) / 255  # positive form

# ------------------------------------------------------------------ charge map
fig, ax = plt.subplots(figsize=(7.8, 3.1))

ph = np.linspace(0, 14, 400)


def band(y, pka, colour_low, colour_high):
    frac_high = 1 / (1 + 10 ** (pka - ph))  # fraction in the high-pH form
    colours = np.outer(1 - frac_high, colour_low) + np.outer(frac_high, colour_high)
    ax.imshow(
        colours[np.newaxis, :, :],
        extent=(0, 14, y, y + 0.62),
        aspect="auto",
        origin="lower",
        zorder=1,
    )


# carboxyl: neutral COOH below pKa ~4, negative COO- above
band(1.0, 4.0, GREY, BLUE)
# amine: positive NH3+ below pKa ~9, neutral NH2 above
band(0.0, 9.0, AMBER, GREY)

ax.text(-0.3, 1.31, "carboxyl", ha="right", va="center", fontsize=11, color=INK)
ax.text(-0.3, 0.31, "amine", ha="right", va="center", fontsize=11, color=INK)
ax.text(1.9, 1.31, "COOH · neutral", ha="center", va="center", fontsize=9.5, color="#334155")
ax.text(9.6, 1.31, "COO⁻ · negative", ha="center", va="center", fontsize=9.5, color="white")
ax.text(4.4, 0.31, "NH₃⁺ · positive", ha="center", va="center", fontsize=9.5, color="#78350f")
ax.text(12.1, 0.31, "NH₂ · neutral", ha="center", va="center", fontsize=9.5, color="#334155")

for pka, y in [(4.0, 1.0), (9.0, 0.0)]:
    ax.plot([pka, pka], [y - 0.06, y + 0.68], color=FAINT, linewidth=0.9, linestyle=":")
    ax.text(pka, y - 0.13, f"pKa ≈ {pka:.0f}", ha="center", va="top", fontsize=8.5, color=MUTED)

ax.axvline(7.4, color=INK, linewidth=1.2, linestyle="--", zorder=3)
ax.text(7.4, 1.78, "blood, pH 7.4", ha="center", va="bottom", fontsize=9.5, color=INK)

ax.set_xlim(-1.6, 14.2)
ax.set_ylim(-0.5, 2.05)
ax.set_xticks(range(0, 15, 2))
ax.tick_params(axis="x", labelsize=9, colors=MUTED)
ax.set_xlabel("pH", fontsize=10, color=MUTED)
ax.set_yticks([])
for spine in ("top", "right", "left"):
    ax.spines[spine].set_visible(False)
ax.spines["bottom"].set_color(FAINT)

fig.tight_layout()
fig.savefig(FIGS / "charge-map.svg", bbox_inches="tight")
plt.close(fig)
print("wrote charge-map.svg")

# --------------------------------------------------------------- alanine forms
items = [
    ("C[C@@H](C(=O)O)[NH3+]", "strong acid (pH ≈ 1): net +1"),
    ("C[C@@H](C(=O)[O-])[NH3+]", "body pH 7.4: zwitterion, net 0"),
    ("C[C@@H](C(=O)[O-])N", "strong alkali (pH ≈ 13): net −1"),
]
mols, legends = [], []
for smi, legend in items:
    m = Chem.MolFromSmiles(smi)
    rdDepictor.Compute2DCoords(m)
    mols.append(m)
    legends.append(legend)
d = rdMolDraw2D.MolDraw2DSVG(750, 210, 250, 210)
opts = d.drawOptions()
opts.legendFontSize = 14
opts.bondLineWidth = 2
opts.padding = 0.14
d.DrawMolecules(mols, legends=legends)
d.FinishDrawing()
(FIGS / "alanine-forms.svg").write_text(d.GetDrawingText(), encoding="utf-8")
print("wrote alanine-forms.svg")
