"""Generate the chapter 19 drug-chemistry figures.

Run with: .venv/Scripts/python.exe scripts/figures/ch19_drugs.py
Outputs committed to content/part3-bridge/figures/:
  drug-structures.svg    the four worked drugs, ionisable group and reactive link marked
  logp-scale.svg         lipophilicity axis, the four drugs against everyday anchors
  ph-partition.svg       two compartments across a membrane: only the uncharged form crosses
  paracetamol-fate.svg   the two conjugates, and the oxidation branch to NAPQI
  penicillin-lactam.svg  benzylpenicillin, and the ring opened

Structures are drawn without stereochemistry: these figures teach which groups
are present, not configuration. Conjugates are drawn as products rather than as
reactions, because the donors arrive activated (UDP-glucuronic acid, PAPS) and a
condensation arrow would misstate the chemistry.

RDKit renders legends with its own built-in font and silently drops any glyph it
lacks — an em dash comes out as a gap, and a Greek letter vanishes. Keep every
RDKit legend to plain ASCII; the prose caption carries the proper typography.
Matplotlib text is unaffected.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

FIGS = Path(__file__).resolve().parents[2] / "content" / "part3-bridge" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)

# RDKit highlight colours, matching the rest of the book: blue for the group
# that ionises, amber for the link that gets broken or made.
AMBER = (0.96, 0.62, 0.04)
BLUE = (0.55, 0.72, 0.94)

# Matplotlib palette (as ch 17 and ch 18).
MPL_AMBER = "#f59e0b"
MPL_BLUE = "#3b82f6"
GREY = "#94a3b8"
DARK = "#475569"
RED = "#dc2626"
INK = "#334155"
MUTED = "#64748b"

sns.set_theme(style="white", font="DejaVu Sans")


def draw_grid(mols, legends, highlights, colors, name, size=(380, 260), n_cols=2):
    for m in mols:
        rdDepictor.Compute2DCoords(m)
    rows = (len(mols) + n_cols - 1) // n_cols
    d = rdMolDraw2D.MolDraw2DSVG(size[0] * n_cols, size[1] * rows, *size)
    opts = d.drawOptions()
    opts.legendFontSize = 15
    opts.bondLineWidth = 2
    opts.padding = 0.1
    d.DrawMolecules(mols, legends=legends, highlightAtoms=highlights,
                    highlightAtomColors=colors)
    d.FinishDrawing()
    (FIGS / name).write_text(d.GetDrawingText(), encoding="utf-8")
    print(f"wrote {name}")


def match_atoms(mol, smarts, expect=None):
    """Atom indices matching a SMARTS pattern, with the count asserted."""
    patt = Chem.MolFromSmarts(smarts)
    assert patt is not None, smarts
    matches = mol.GetSubstructMatches(patt)
    if expect is not None:
        assert len(matches) == expect, f"{smarts}: {len(matches)} matches, expected {expect}"
    return sorted({i for m in matches for i in m})


def ring_of_size(mol, atoms, size):
    """The full ring of the given size containing all the listed atoms."""
    for ring in mol.GetRingInfo().AtomRings():
        if len(ring) == size and set(atoms) <= set(ring):
            return list(ring)
    raise AssertionError(f"no {size}-membered ring containing {atoms}")


def paint(*groups):
    """Combine (atom indices, colour) pairs into RDKit's highlight arguments."""
    ids, colours = [], {}
    for atoms, colour in groups:
        for i in atoms:
            if i not in colours:
                ids.append(i)
            colours[i] = colour
    return ids, colours


# --------------------------------------------------- the four worked drugs
aspirin = Chem.MolFromSmiles("CC(=O)Oc1ccccc1C(=O)O")
paracetamol = Chem.MolFromSmiles("CC(=O)Nc1ccc(O)cc1")
penicillin = Chem.MolFromSmiles("CC1(C)SC2C(NC(=O)Cc3ccccc3)C(=O)N2C1C(=O)O")
omeprazole = Chem.MolFromSmiles("CC1=CN=C(C(=C1OC)C)CS(=O)C2=NC3=C(N2)C=C(C=C3)OC")
for m in (aspirin, paracetamol, penicillin, omeprazole):
    assert m is not None

# Aspirin: carboxyl (ionises, pKa 3.5) and the ester the body splits off.
a_ids, a_cols = paint(
    (match_atoms(aspirin, "[CX3](=O)[OX2H1]", expect=1), BLUE),
    (match_atoms(aspirin, "[CX3](=O)[OX2][c]", expect=1), AMBER),
)
# Paracetamol: phenol (pKa 9.5, so uncharged at body pH) and its amide.
p_ids, p_cols = paint(
    (match_atoms(paracetamol, "[OX2H][c]", expect=1), BLUE),
    (match_atoms(paracetamol, "[CX3](=O)[NX3]", expect=1), AMBER),
)
# Penicillin: carboxyl, and the whole four-membered beta-lactam ring.
lactam_pair = match_atoms(penicillin, "[#6;r4](=[#8])[#7;r4]", expect=1)
lactam_ring = ring_of_size(penicillin, [i for i in lactam_pair if
                                        penicillin.GetAtomWithIdx(i).IsInRingSize(4)], 4)
n_ids, n_cols = paint(
    (match_atoms(penicillin, "[CX3](=O)[OX2H1]", expect=1), BLUE),
    (sorted(set(lactam_ring) | set(lactam_pair)), AMBER),
)
# Omeprazole: the pyridine nitrogen (the basic centre, pKa 4) and the sulfoxide.
o_ids, o_cols = paint(
    (match_atoms(omeprazole, "[n;$(n1ccccc1)]", expect=1), BLUE),
    (match_atoms(omeprazole, "[#16X3](=O)", expect=1), AMBER),
)

draw_grid(
    [aspirin, paracetamol, penicillin, omeprazole],
    ["aspirin: carboxyl (blue), pKa 3.5; ester (amber)",
     "paracetamol: phenol (blue), pKa 9.5; amide (amber)",
     "benzylpenicillin: carboxyl (blue), pKa 2.7; the strained ring (amber)",
     "omeprazole: pyridine nitrogen (blue), pKa 4.0; sulfoxide (amber)"],
    [a_ids, p_ids, n_ids, o_ids],
    [a_cols, p_cols, n_cols, o_cols],
    "drug-structures.svg", size=(420, 300), n_cols=2,
)


# ------------------------------------------------------------- logP scale
# Octanol/water partition coefficients of the uncharged forms. The tier keeps
# long neighbouring labels off each other's line.
POINTS = [
    ("glucose", -3.0, "below", 0),
    ("ethanol", -0.3, "above", 0),
    ("paracetamol", 0.5, "below", 0),
    ("aspirin", 1.2, "above", 0),
    ("penicillin", 1.8, "below", 1),
    ("omeprazole", 2.2, "above", 0),
    ("diazepam", 2.8, "below", 0),
]

fig, ax = plt.subplots(figsize=(9.0, 2.8))
ax.add_patch(Rectangle((0, -0.09), 3, 0.18, fc="#dbeafe", ec="none", zorder=0))
ax.text(1.5, 0.34, "the usable range for a swallowed drug", ha="center",
        fontsize=9.5, color="#1d4ed8")
ax.hlines(0, -3.5, 3.5, color=DARK, lw=1.6, zorder=1)
for x in range(-3, 4):
    ax.vlines(x, -0.035, 0.035, color=DARK, lw=1.2, zorder=1)
    ax.text(x, -0.10, f"{x}".replace("-", "−"), ha="center", va="top",
            fontsize=9, color=MUTED)

for name, x, side, tier in POINTS:
    inside = 0 <= x <= 3
    colour = MPL_BLUE if inside else GREY
    ax.plot([x], [0], marker="o", ms=8, mfc=colour, mec="white", mew=1.2, zorder=3)
    y_text = (0.10 if side == "above" else -0.24) + (0.13 if tier else 0) * (1 if side == "above" else -1)
    ax.text(x, y_text, name, ha="center",
            va="bottom" if side == "above" else "top",
            fontsize=9.5, color=INK if inside else MUTED)

ax.text(-3.7, 0.20, "dissolves in water,\nstopped by the membrane",
        ha="center", fontsize=9, color=MUTED)
ax.text(3.7, 0.20, "crosses easily, but hardly\ndissolves in gut fluid or blood",
        ha="center", fontsize=9, color=MUTED)
ax.text(0, -0.72, "logP: greasier to the right. Measured for the uncharged form, "
                  "so ionisation moves a drug leftwards.",
        ha="center", fontsize=9.5, color=MUTED)
ax.set_xlim(-5.0, 5.0)
ax.set_ylim(-0.85, 0.62)
ax.axis("off")
fig.tight_layout()
fig.savefig(FIGS / "logp-scale.svg", bbox_inches="tight")
plt.close(fig)
print("wrote logp-scale.svg")


# ------------------------------------------------------------ pH partition
# Aspirin (pKa 3.5) across the stomach wall. Uncharged fractions:
#   stomach pH 1.5 1 / (1 + 10^(1.5 - 3.5)) = 0.99
#   plasma  pH 7.4 1 / (1 + 10^(7.4 - 3.5)) = 0.00013
fig, ax = plt.subplots(figsize=(8.4, 4.2))

BOX = dict(boxstyle="round,pad=0.02", lw=1.5)
ax.add_patch(FancyBboxPatch((0.1, 0.3), 3.0, 3.0, fc="#f8fafc", ec=GREY, **BOX))
ax.add_patch(FancyBboxPatch((4.9, 0.3), 3.0, 3.0, fc="#f8fafc", ec=GREY, **BOX))
ax.add_patch(Rectangle((3.4, 0.3), 1.2, 3.0, fc="#e2e8f0", ec=GREY, lw=1.4, hatch="//"))
ax.text(4.0, 1.8, "membrane", ha="center", va="center", rotation=90,
        fontsize=10, color=DARK)

ax.text(1.6, 3.55, "stomach, pH 1.5", ha="center", fontsize=11, color=INK, fontweight="bold")
ax.text(6.4, 3.55, "blood plasma, pH 7.4", ha="center", fontsize=11, color=INK, fontweight="bold")


def molecule(ax, x, y, charged):
    colour = MPL_BLUE if charged else "white"
    ax.add_patch(Circle((x, y), 0.16, fc=colour, ec=DARK if not charged else "#1d4ed8", lw=1.3, zorder=3))
    ax.text(x, y, "A⁻" if charged else "HA", ha="center", va="center",
            fontsize=7.5, color="white" if charged else INK, zorder=4)


# Stomach: nearly all uncharged. Plasma: charged, to the last molecule drawn —
# one uncharged dot here would overstate a share of 1 in 7900.
for x in np.linspace(0.55, 2.65, 5):
    molecule(ax, x, 2.6, charged=False)
molecule(ax, 0.55, 1.95, charged=True)
for y in (2.6, 1.95):
    for x in np.linspace(5.35, 7.45, 5):
        molecule(ax, x, y, charged=True)

# The uncharged form crosses, in both directions; the charged form does not.
ax.add_patch(FancyArrowPatch((3.15, 2.6), (4.85, 2.6), arrowstyle="<|-|>",
                             mutation_scale=14, color=DARK, lw=1.6, zorder=5))
ax.text(4.0, 2.82, "HA crosses", ha="center", fontsize=9.5, color=DARK, zorder=6,
        bbox=dict(fc="white", ec="none", pad=1.5))
ax.add_patch(FancyArrowPatch((5.15, 1.25), (4.78, 1.25), arrowstyle="-|>",
                             mutation_scale=12, color=RED, lw=1.5, zorder=5))
ax.vlines(4.62, 1.05, 1.45, color=RED, lw=2.4, zorder=6)
ax.text(5.3, 1.25, "A⁻ cannot", ha="left", va="center", fontsize=9.5, color=RED)

ax.text(1.6, 0.7, "99 in 100 uncharged", ha="center", fontsize=9.5, color=MUTED)
ax.text(6.4, 0.7, "1 in 7900 uncharged", ha="center", fontsize=9.5, color=MUTED)
ax.text(4.0, -0.05,
        "The uncharged form settles to the same concentration on both sides.\n"
        "The side that holds more of its share as A⁻ therefore holds more drug in total.",
        ha="center", fontsize=9.5, color=MUTED)
ax.set_xlim(-0.2, 8.2)
ax.set_ylim(-0.6, 3.9)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout()
fig.savefig(FIGS / "ph-partition.svg", bbox_inches="tight")
plt.close(fig)
print("wrote ph-partition.svg")


# -------------------------------------------------------- paracetamol's fate
glucuronide = Chem.MolFromSmiles("CC(=O)Nc1ccc(OC2OC(C(=O)O)C(O)C(O)C2O)cc1")
sulfate = Chem.MolFromSmiles("CC(=O)Nc1ccc(OS(=O)(=O)O)cc1")
napqi = Chem.MolFromSmiles("CC(=O)N=C1C=CC(=O)C=C1")
gsh_adduct = Chem.MolFromSmiles(
    "CC(=O)Nc1ccc(O)c(SCC(NC(=O)CCC(N)C(=O)O)C(=O)NCC(=O)O)c1")
for m in (glucuronide, sulfate, napqi, gsh_adduct):
    assert m is not None

g_ids, g_cols = paint((match_atoms(glucuronide, "[c][OX2][CX4;R]", expect=1), AMBER))
s_ids, s_cols = paint((match_atoms(sulfate, "[c][OX2]S(=O)(=O)[OX2H]", expect=1), AMBER))
q_ids, q_cols = paint((match_atoms(napqi, "[CX3]=[NX2]", expect=1), BLUE),
                      (match_atoms(napqi, "[CX3;R]=O", expect=1), BLUE))
x_ids, x_cols = paint((match_atoms(gsh_adduct, "[c][SX2][CX4]", expect=1), AMBER))

draw_grid(
    [glucuronide, sulfate, napqi, gsh_adduct],
    ["paracetamol glucuronide: a sugar acid on the phenol oxygen (amber)",
     "paracetamol sulfate: a sulfate on the same oxygen (amber)",
     "NAPQI: the oxidation product, reactive (blue)",
     "NAPQI captured by glutathione, through its thiol (amber)"],
    [g_ids, s_ids, q_ids, x_ids],
    [g_cols, s_cols, q_cols, x_cols],
    "paracetamol-fate.svg", size=(430, 300), n_cols=2,
)


# ------------------------------------------------------- penicillin's lactam
opened = Chem.MolFromSmiles("CC1(C)SC(C(NC(=O)Cc2ccccc2)C(=O)O)NC1C(=O)O")
assert opened is not None
open_ids, open_cols = paint(
    (match_atoms(opened, "[CX3](=O)[OX2H1]", expect=2), AMBER),
    (match_atoms(opened, "[NX3;H1;R]", expect=1), AMBER),
)

# Here the ring alone is marked: the carboxyl belongs to the structures figure.
ring_ids, ring_cols = paint((sorted(set(lactam_ring) | set(lactam_pair)), AMBER))

draw_grid(
    [penicillin, opened],
    ["benzylpenicillin: the amide (amber) bent into a four-membered ring",
     "the ring opened: the amide is now an acid and an amine (amber)"],
    [ring_ids, open_ids], [ring_cols, open_cols],
    "penicillin-lactam.svg", size=(430, 300), n_cols=2,
)
