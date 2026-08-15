"""Generate the chapter 16 biomolecule-reading figures.

Run with: .venv/Scripts/python.exe scripts/figures/ch16_biomolecules.py
Outputs committed to content/part3-bridge/figures/:
  haworth-anomers.svg     alpha- and beta-D-glucose in the Haworth style
  glycosidic-links.svg    alpha-1,4 vs beta-1,4 links between two rings
  fatty-acids.svg         palmitic (C16:0) beside oleic (C18:1)
  fats-anatomy.svg        triglyceride and phospholipid, links highlighted
  cholesterol.svg         cholesterol with its lone hydroxyl highlighted
  peptide-anatomy.svg     Gly-Ala-Ser tripeptide, backbone vs side chains
  dinucleotide.svg        two DNA units joined by a phosphodiester bridge
Also writes interactive/public/structures/glucose-beta.sdf for the 3D widget.

Haworth panels are schematic (matplotlib): the point is the up/down reading
convention, which RDKit's skeletal layout cannot show. All RDKit molecules
are drawn uncharged; the phospholipid and triglyceride chains are shortened.

RDKit renders legends with its own built-in font and silently drops any glyph
it lacks — an em dash comes out as a gap, and a Greek letter vanishes. Keep
every RDKit legend to plain ASCII; matplotlib text is unaffected, so the
Haworth panels can carry alpha and beta as Greek.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from rdkit import Chem
from rdkit.Chem import AllChem, rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

ROOT = Path(__file__).resolve().parents[2]
FIGS = ROOT / "content" / "part3-bridge" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)
STRUCTURES = ROOT / "interactive" / "public" / "structures"

AMBER = (0.96, 0.62, 0.04)
BLUE = (0.55, 0.72, 0.94)
AMBER_HEX = "#f59e0b"
BLUE_HEX = "#8cb8f0"
INK = "#334155"

sns.set_theme(style="white", font="DejaVu Sans")


# ------------------------------------------------------------ Haworth panels
# Hexagon corners, ring oxygen at back right: O, C1 right, C2, C3 front,
# C4 left, C5. Coordinates chosen for the conventional squashed-hexagon pose.
CORNERS = {
    "O": (1.55, 0.62),
    "C1": (2.35, 0.0),
    "C2": (1.55, -0.62),
    "C3": (0.45, -0.62),
    "C4": (-0.35, 0.0),
    "C5": (0.45, 0.62),
}
RING = ["O", "C1", "C2", "C3", "C4", "C5"]
# D-glucose hydroxyl directions (Haworth): C2 down, C3 up, C4 down; CH2OH up at C5.
FIXED_OH = {"C2": -1, "C3": 1, "C4": -1}


def draw_ring(ax, anomeric_up, label):
    for i, name in enumerate(RING):
        x1, y1 = CORNERS[name]
        x2, y2 = CORNERS[RING[(i + 1) % 6]]
        front = name in ("C2", "C3") or RING[(i + 1) % 6] in ("C2", "C3")
        ax.plot([x1, x2], [y1, y2], color=INK, lw=4.2 if front else 1.6,
                solid_capstyle="round", zorder=2)
    ax.text(*CORNERS["O"], "O", ha="center", va="center", fontsize=13,
            color=INK, bbox=dict(fc="white", ec="none", pad=1.5), zorder=3)
    for name, direction in FIXED_OH.items():
        x, y = CORNERS[name]
        ax.plot([x, x], [y, y + 0.42 * direction], color=INK, lw=1.4)
        ax.text(x, y + 0.58 * direction, "OH", ha="center", va="center",
                fontsize=11, color=INK)
    # CH2OH up at C5
    x, y = CORNERS["C5"]
    ax.plot([x, x], [y, y + 0.42], color=INK, lw=1.4)
    ax.text(x, y + 0.60, "CH$_2$OH", ha="center", va="center", fontsize=11, color=INK)
    # anomeric OH at C1, up or down
    x, y = CORNERS["C1"]
    d = 1 if anomeric_up else -1
    ax.plot([x, x], [y, y + 0.42 * d], color=AMBER_HEX, lw=2.4)
    ax.text(x, y + 0.58 * d, "OH", ha="center", va="center", fontsize=12,
            color=AMBER_HEX, fontweight="bold")
    ax.add_patch(plt.Circle((x, y), 0.13, fc=AMBER_HEX, ec="none", alpha=0.35, zorder=1))
    ax.text(x + 0.22, y, "1", ha="left", va="center", fontsize=10, color="#94a3b8")
    ax.text(1.0, -1.55, label, ha="center", va="center", fontsize=13, color=INK)
    ax.set_xlim(-1.1, 3.1)
    ax.set_ylim(-1.95, 1.5)
    ax.set_aspect("equal")
    ax.axis("off")


fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.4))
draw_ring(axes[0], anomeric_up=False, label="α-D-glucose — OH down at C1")
draw_ring(axes[1], anomeric_up=True, label="β-D-glucose — OH up at C1")
fig.tight_layout()
fig.savefig(FIGS / "haworth-anomers.svg", format="svg", bbox_inches="tight")
plt.close(fig)
print("wrote haworth-anomers.svg")


# ------------------------------------------------- glycosidic link schematic
def draw_bare_ring(ax, ox, oy, scale=0.8):
    pts = [(ox + scale * x, oy + scale * y) for x, y in
           [CORNERS[n] for n in RING]]
    for i in range(6):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % 6]
        ax.plot([x1, x2], [y1, y2], color=INK, lw=1.6, solid_capstyle="round")
    x, y = pts[0]
    ax.text(x, y, "O", ha="center", va="center", fontsize=11, color=INK,
            bbox=dict(fc="white", ec="none", pad=1.2))
    return pts


def draw_link_panel(ax, beta, label):
    left = draw_bare_ring(ax, 0, 0)
    right = draw_bare_ring(ax, 3.15, 0)
    c1 = left[1]      # C1 of the left ring (its anomeric corner)
    c4 = right[4]     # C4 of the right ring
    d = 0.34 if beta else -0.34
    midx, midy = (c1[0] + c4[0]) / 2, c1[1] + d
    ax.plot([c1[0], midx], [c1[1], midy], color=AMBER_HEX, lw=2.2)
    ax.plot([midx, c4[0]], [midy, c4[1]], color=AMBER_HEX, lw=2.2)
    ax.text(midx, midy + (0.22 if beta else -0.22), "O", ha="center",
            va="center", fontsize=12, color=AMBER_HEX, fontweight="bold")
    ax.text(c1[0], c1[1] - 0.28 * (1 if beta else -1), "1", ha="center",
            va="center", fontsize=9, color="#94a3b8")
    ax.text(c4[0] - 0.02, c4[1] + 0.3, "4", ha="center", va="center",
            fontsize=9, color="#94a3b8")
    ax.text(1.9, -1.45, label, ha="center", va="center", fontsize=12.5, color=INK)
    ax.set_xlim(-1.2, 5.3)
    ax.set_ylim(-1.8, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")


fig, axes = plt.subplots(2, 1, figsize=(7.4, 5.4))
draw_link_panel(axes[0], beta=False, label="α-1,4 — the bridge leaves C1 downwards: starch's link")
draw_link_panel(axes[1], beta=True, label="β-1,4 — the bridge leaves C1 upwards: cellulose's link")
fig.tight_layout()
fig.savefig(FIGS / "glycosidic-links.svg", format="svg", bbox_inches="tight")
plt.close(fig)
print("wrote glycosidic-links.svg")


# ------------------------------------------------------------- RDKit figures
def draw_grid(mols, legends, highlights, colors, name, size=(380, 240), n_cols=2):
    for m in mols:
        rdDepictor.Compute2DCoords(m)
    d = rdMolDraw2D.MolDraw2DSVG(size[0] * n_cols, size[1] * ((len(mols) + n_cols - 1) // n_cols), *size)
    opts = d.drawOptions()
    opts.legendFontSize = 15
    opts.bondLineWidth = 2
    opts.padding = 0.1
    d.DrawMolecules(mols, legends=legends, highlightAtoms=highlights,
                    highlightAtomColors=colors)
    d.FinishDrawing()
    (FIGS / name).write_text(d.GetDrawingText(), encoding="utf-8")
    print(f"wrote {name}")


def atom_colors(matches, colour):
    ids = sorted({i for m in matches for i in m})
    return ids, {i: colour for i in ids}


# Fatty acids: palmitic C16:0 and oleic C18:1 (one cis double bond).
palmitic = Chem.MolFromSmiles("CCCCCCCCCCCCCCCC(=O)O")
oleic = Chem.MolFromSmiles("CCCCCCCC/C=C\\CCCCCCCC(=O)O")
assert palmitic is not None and oleic is not None
p_ids, p_cols = atom_colors(palmitic.GetSubstructMatches(Chem.MolFromSmarts("C(=O)O")), AMBER)
o_ids, o_cols = atom_colors(oleic.GetSubstructMatches(Chem.MolFromSmarts("C(=O)O")), AMBER)
k_ids, k_cols = atom_colors(oleic.GetSubstructMatches(Chem.MolFromSmarts("C=C")), BLUE)
o_ids = o_ids + k_ids
o_cols.update(k_cols)
draw_grid([palmitic, oleic],
          ["palmitic acid, C16:0: sixteen carbons, saturated",
           "oleic acid, C18:1: eighteen carbons, one cis kink (blue)"],
          [p_ids, o_ids], [p_cols, o_cols],
          "fatty-acids.svg", size=(760, 190), n_cols=1)

# Triglyceride (tributyrin: chains shortened) and a phospholipid
# (phosphatidylethanolamine with shortened chains), drawn uncharged.
trig = Chem.MolFromSmiles("CCCC(=O)OCC(OC(=O)CCC)COC(=O)CCC")
plip = Chem.MolFromSmiles("CCCC(=O)OCC(COP(=O)(O)OCCN)OC(=O)CCC")
assert trig is not None and plip is not None
t_ids, t_cols = atom_colors(trig.GetSubstructMatches(Chem.MolFromSmarts("C(=O)O[CX4]")), AMBER)
assert len(trig.GetSubstructMatches(Chem.MolFromSmarts("C(=O)O[CX4]"))) == 3
e_ids, e_cols = atom_colors(plip.GetSubstructMatches(Chem.MolFromSmarts("C(=O)O[CX4]")), AMBER)
ph_ids, ph_cols = atom_colors(plip.GetSubstructMatches(Chem.MolFromSmarts("[#15](~[#8])(~[#8])(~[#8])~[#8]")), BLUE)
e_ids = e_ids + ph_ids
e_cols.update(ph_cols)
draw_grid([trig, plip],
          ["triglyceride: glycerol holding three fatty acids by esters (amber)",
           "phospholipid: two chains, and a phosphate (blue) with a head group"],
          [t_ids, e_ids], [t_cols, e_cols],
          "fats-anatomy.svg", size=(760, 210), n_cols=1)

# Cholesterol.
chol = Chem.MolFromSmiles("CC(C)CCCC(C)C1CCC2C3CC=C4CC(O)CCC4(C)C3CCC12C")
assert chol is not None
c_ids, c_cols = atom_colors(chol.GetSubstructMatches(Chem.MolFromSmarts("[OX2H]")), AMBER)
draw_grid([chol], ["cholesterol: four fused rings, one hydroxyl (amber)"],
          [c_ids], [c_cols], "cholesterol.svg", size=(560, 260), n_cols=1)

# Tripeptide Gly-Ala-Ser: backbone amber, side chains blue.
pep = Chem.MolFromSmiles("NCC(=O)NC(C)C(=O)NC(CO)C(=O)O")
assert pep is not None
backbone = pep.GetSubstructMatch(
    Chem.MolFromSmarts("[NX3;H2][CH2]C(=O)[NX3][CH]C(=O)[NX3][CH]C(=O)[OX2H]"))
assert backbone
b_cols = {i: AMBER for i in backbone}
side = [a.GetIdx() for a in pep.GetAtoms() if a.GetIdx() not in backbone]
s_cols = {i: BLUE for i in side}
b_cols.update(s_cols)
draw_grid([pep],
          ["a three-unit peptide: backbone amber, side chains blue"],
          [list(backbone) + side], [b_cols], "peptide-anatomy.svg",
          size=(760, 230), n_cols=1)

# Two DNA units (deoxyadenosine and thymidine) joined 3'->5' by a
# phosphodiester, with a free 5'-phosphate on the adenosine unit.
dinuc = Chem.MolFromSmiles(
    "Nc1ncnc2c1ncn2C1CC(OP(=O)(O)OCC3OC(n4cc(C)c(=O)[nH]c4=O)CC3O)C(COP(=O)(O)O)O1")
assert dinuc is not None
# Both bases: every ring that contains a nitrogen (the sugar rings have none).
base_rings = [ring for ring in dinuc.GetRingInfo().AtomRings()
              if any(dinuc.GetAtomWithIdx(i).GetSymbol() == "N" for i in ring)]
assert len(base_rings) == 3  # adenine's two fused rings + thymine's one
bases_ids, bases_cols = atom_colors(base_rings, BLUE)
bridge = dinuc.GetSubstructMatches(Chem.MolFromSmarts("[CX4]O[P](=O)(O)O[CX4]"))
assert len(bridge) == 1
br_ids, br_cols = atom_colors(bridge, AMBER)
all_ids = bases_ids + br_ids
bases_cols.update(br_cols)
draw_grid([dinuc],
          ["two DNA units: bases blue; the phosphodiester bridge (amber) joins sugar to sugar"],
          [all_ids], [bases_cols], "dinucleotide.svg", size=(760, 300), n_cols=1)


# --------------------------------------------------- 3D glucose for chem-mol3d
beta_glucose = Chem.MolFromSmiles("OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O")
assert beta_glucose is not None
m3d = Chem.AddHs(beta_glucose)
assert AllChem.EmbedMolecule(m3d, randomSeed=16) == 0
AllChem.MMFFOptimizeMolecule(m3d)
STRUCTURES.mkdir(parents=True, exist_ok=True)
writer = Chem.SDWriter(str(STRUCTURES / "glucose-beta.sdf"))
writer.write(m3d)
writer.close()
print("wrote glucose-beta.sdf")
