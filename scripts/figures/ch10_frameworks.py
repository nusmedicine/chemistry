"""Generate the chapter 10 carbon-framework figures.

Run with: .venv/Scripts/python.exe scripts/figures/ch10_frameworks.py
Outputs committed to content/part2-organic/figures/:
  carbon-connectors.svg    bonding capacities of H, O, N, C
  skeletal-convention.svg  ethanol drawn three ways
  lactic-acid.svg          skeletal lactic acid (worked example)
  chains-rings.svg         hexane, cyclohexane, benzene (RDKit)
  chain-kink.svg           18-carbon chain, saturated vs one double bond (RDKit)
  paracetamol.svg          paracetamol skeletal structure (RDKit)
"""

import math
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

OUT = Path(__file__).resolve().parents[2] / "content" / "part2-organic" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="white", font="DejaVu Sans")

INK = "#0f172a"
MUTED = "#475569"

# ------------------------------------------------------------- RDKit helpers


def mol_grid_svg(items, fname, panel=(240, 220), per_row=None):
    mols, legends = [], []
    for smi, legend in items:
        m = Chem.MolFromSmiles(smi)
        rdDepictor.Compute2DCoords(m)
        mols.append(m)
        legends.append(legend)
    n = len(mols)
    per_row = per_row or n
    rows = math.ceil(n / per_row)
    d = rdMolDraw2D.MolDraw2DSVG(panel[0] * per_row, panel[1] * rows, panel[0], panel[1])
    opts = d.drawOptions()
    opts.legendFontSize = 16
    opts.bondLineWidth = 2
    opts.padding = 0.1
    d.DrawMolecules(mols, legends=legends)
    d.FinishDrawing()
    (OUT / fname).write_text(d.GetDrawingText(), encoding="utf-8")
    print(f"wrote {fname}")


mol_grid_svg(
    [
        ("CCCCCC", "hexane: a chain"),
        ("C1CCCCC1", "cyclohexane: a ring"),
        ("c1ccccc1", "benzene: the flat ring"),
    ],
    "chains-rings.svg",
)

mol_grid_svg(
    [
        ("CCCCCCCCCCCCCCCCCC", "18 carbons, saturated: straight, packs closely"),
        ("CCCCCCCC/C=C\\CCCCCCCC", "one double bond: a permanent kink"),
    ],
    "chain-kink.svg",
    panel=(640, 170),
    per_row=1,
)

mol_grid_svg([("CC(O)C(=O)O", "lactic acid")], "lactic-acid.svg", panel=(260, 220))

mol_grid_svg([("CC(=O)Nc1ccc(O)cc1", "paracetamol")], "paracetamol.svg", panel=(320, 260))

# -------------------------------------------------------- bonding capacities
fig, axes = plt.subplots(1, 4, figsize=(8.2, 2.2))

ELEMENTS = [
    ("H", 1, "hydrogen — one bond"),
    ("O", 2, "oxygen — two"),
    ("N", 3, "nitrogen — three"),
    ("C", 4, "carbon — four"),
]
STUB_ANGLES = {
    1: [0],
    2: [0, 180],
    3: [90, 210, 330],
    4: [0, 90, 180, 270],
}

for ax, (sym, n, label) in zip(axes, ELEMENTS):
    ax.text(0, 0, sym, fontsize=26, ha="center", va="center", color=INK)
    for ang in STUB_ANGLES[n]:
        a = math.radians(ang)
        x0, y0 = 0.42 * math.cos(a), 0.42 * math.sin(a)
        x1, y1 = 1.0 * math.cos(a), 1.0 * math.sin(a)
        ax.plot([x0, x1], [y0, y1], color=INK, linewidth=2.2, solid_capstyle="round")
    ax.text(0, -1.55, label, fontsize=10, ha="center", color=MUTED)
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-1.9, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")

fig.tight_layout()
fig.savefig(OUT / "carbon-connectors.svg", bbox_inches="tight")
plt.close(fig)
print("wrote carbon-connectors.svg")

# --------------------------------------------------- ethanol drawn three ways
fig, axes = plt.subplots(1, 3, figsize=(8.6, 2.5))


def bond(ax, p, q, pad=0.16):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    ax.plot(
        [p[0] + ux * pad, q[0] - ux * pad],
        [p[1] + uy * pad, q[1] - uy * pad],
        color=INK,
        linewidth=1.8,
        solid_capstyle="round",
    )


# (a) every atom shown
ax = axes[0]
C1, C2, O = (0, 0), (0.9, 0), (1.7, 0.45)
atoms = {
    C1: "C",
    C2: "C",
    O: "O",
    (-0.9, 0): "H",
    (0, 0.8): "H",
    (0, -0.8): "H",
    (0.9, 0.8): "H",
    (0.9, -0.8): "H",
    (2.5, 0.75): "H",
}
for pos, sym in atoms.items():
    ax.text(pos[0], pos[1], sym, fontsize=13, ha="center", va="center", color=INK)
for p, q in [(C1, C2), (C2, O), (O, (2.5, 0.75)), ((-0.9, 0), C1),
             ((0, 0.8), C1), ((0, -0.8), C1), ((0.9, 0.8), C2), ((0.9, -0.8), C2)]:
    bond(ax, p, q)
ax.set_title("every atom shown", fontsize=10, color=MUTED)

# (b) condensed
ax = axes[1]
ax.text(0.85, 0, "CH₃CH₂OH", fontsize=17, ha="center", va="center", color=INK)
ax.set_title("condensed", fontsize=10, color=MUTED)

# (c) skeletal: two carbons (line ends and the bend), then the written OH
ax = axes[2]
ax.plot([0, 0.55], [0, 0.35], color=INK, linewidth=2.0, solid_capstyle="round")
ax.plot([0.55, 1.02], [0.35, 0.06], color=INK, linewidth=2.0, solid_capstyle="round")
ax.text(1.12, 0, "OH", fontsize=13, ha="left", va="center", color=INK)
ax.set_title("skeletal", fontsize=10, color=MUTED)

for ax in axes:
    ax.set_xlim(-1.4, 3.0)
    ax.set_ylim(-1.25, 1.25)
    ax.set_aspect("equal")
    ax.axis("off")

fig.tight_layout()
fig.savefig(OUT / "skeletal-convention.svg", bbox_inches="tight")
plt.close(fig)
print("wrote skeletal-convention.svg")

# ------------------------------------------- hydrogen-count drill assets
# The {chem-hydrogens} widget (interactive/src/HydrogenDrill.svelte) loads a
# skeletal drawing plus a JSON of carbon positions and their implied hydrogen
# counts from /hydrogens/<name>.{svg,json}. Same recipe as the ch 11
# group-spotting assets: draw with RDKit, then read each atom's drawing
# coordinates back with GetDrawCoords so the hit regions line up exactly.
import json
from rdkit.Chem import rdMolDescriptors

ASSETS = Path(__file__).resolve().parents[2] / "interactive" / "public" / "hydrogens"
ASSETS.mkdir(parents=True, exist_ok=True)

SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")

DRILL_MOLECULES = {
    "isopropanol": ("CC(C)O", "isopropanol (rubbing alcohol)"),
    "citric-acid": ("OC(=O)CC(O)(C(=O)O)CC(=O)O", "citric acid"),
    "ibuprofen": ("CC(C)Cc1ccc(cc1)C(C)C(=O)O", "ibuprofen"),
}

W, H = 400, 250

for name, (smi, label) in DRILL_MOLECULES.items():
    mol = Chem.MolFromSmiles(smi)
    rdDepictor.Compute2DCoords(mol)
    d = rdMolDraw2D.MolDraw2DSVG(W, H)
    opts = d.drawOptions()
    opts.bondLineWidth = 2
    opts.padding = 0.16
    d.DrawMolecule(mol)
    d.FinishDrawing()
    (ASSETS / f"{name}.svg").write_text(d.GetDrawingText(), encoding="utf-8")

    carbons = []
    hetero_h = 0
    for a in mol.GetAtoms():
        h = a.GetTotalNumHs()
        if a.GetSymbol() == "C":
            p = d.GetDrawCoords(a.GetIdx())
            # Tag direction: opposite the mean of the drawn bond directions,
            # i.e. where the implied hydrogens would be drawn. A carbon with
            # bonds all round (rare) or perfectly opposed bonds falls back to
            # straight up.
            sx = sy = 0.0
            for nb in a.GetNeighbors():
                q = d.GetDrawCoords(nb.GetIdx())
                dx, dy = q.x - p.x, q.y - p.y
                L = math.hypot(dx, dy) or 1.0
                sx += dx / L
                sy += dy / L
            L = math.hypot(sx, sy)
            ux, uy = (-sx / L, -sy / L) if L > 0.2 else (0.0, -1.0)
            carbons.append({
                "x": round(p.x, 1), "y": round(p.y, 1), "h": h, "ring": a.IsInRing(),
                "ux": round(ux, 3), "uy": round(uy, 3),
            })
        else:
            hetero_h += h
    formula = rdMolDescriptors.CalcMolFormula(mol).translate(SUB)
    meta = {"label": label, "w": W, "h": H, "carbons": carbons, "heteroH": hetero_h, "formula": formula}
    (ASSETS / f"{name}.json").write_text(json.dumps(meta), encoding="utf-8")
    print(f"wrote hydrogens/{name}.svg + .json ({len(carbons)} carbons, {rdMolDescriptors.CalcMolFormula(mol)})")
