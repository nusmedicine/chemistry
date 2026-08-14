"""Generate the chapter 11 functional-group figures and chem-groupspot assets.

Run with: .venv/Scripts/python.exe scripts/figures/ch11_groups.py
Figures committed to content/part2-organic/figures/:
  two-carbon-family.svg   ethane, ethanol, acetaldehyde, acetic acid
  groups-oxygen.svg       hydroxyl, ether, aldehyde, ketone, carboxyl, ester
  groups-nsp.svg          amine, amide, thiol, phosphate
  aspirin-groups.svg      aspirin with ester and carboxyl highlighted

Widget assets written to interactive/public/groups/ (served at /groups/):
  <name>.svg   clean RDKit drawing for chem-groupspot
  <name>.json  {label, w, h, groups: [{name, blurb, points: [[x, y], ...]}]}
"""

import json
import math
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

ROOT = Path(__file__).resolve().parents[2]
FIGS = ROOT / "content" / "part2-organic" / "figures"
ASSETS = ROOT / "interactive" / "public" / "groups"
FIGS.mkdir(parents=True, exist_ok=True)
ASSETS.mkdir(parents=True, exist_ok=True)

AMBER = (0.98, 0.84, 0.55)
BLUE = (0.72, 0.83, 0.96)


def prepared(smiles):
    mol = Chem.MolFromSmiles(smiles)
    rdDepictor.Compute2DCoords(mol)
    return mol


def match_atoms(mol, smarts):
    patt = Chem.MolFromSmarts(smarts)
    atoms = set()
    for m in mol.GetSubstructMatches(patt):
        atoms.update(m)
    return sorted(atoms)


def grid_svg(items, fname, panel=(220, 190), per_row=3, highlight_colour=AMBER):
    """items: (smiles, legend, smarts-to-highlight or None)"""
    mols, legends, highlights = [], [], []
    for smi, legend, smarts in items:
        m = prepared(smi)
        mols.append(m)
        legends.append(legend)
        highlights.append(match_atoms(m, smarts) if smarts else [])
    per_row = min(per_row, len(mols))
    rows = math.ceil(len(mols) / per_row)
    d = rdMolDraw2D.MolDraw2DSVG(panel[0] * per_row, panel[1] * rows, panel[0], panel[1])
    opts = d.drawOptions()
    opts.legendFontSize = 15
    opts.bondLineWidth = 2
    opts.padding = 0.12
    d.DrawMolecules(
        mols,
        legends=legends,
        highlightAtoms=highlights,
        highlightAtomColors=[{a: highlight_colour for a in hs} for hs in highlights],
    )
    d.FinishDrawing()
    (FIGS / fname).write_text(d.GetDrawingText(), encoding="utf-8")
    print(f"wrote {fname}")


# ------------------------------------------------------------ chapter figures

grid_svg(
    [
        ("CC", "ethane: fuel gas", None),
        ("CCO", "ethanol: the drink", "[OX2H]"),
        ("CC=O", "acetaldehyde: the hangover", "[CX3H1]=O"),
        ("CC(=O)O", "acetic acid: vinegar", "C(=O)[OX2H]"),
    ],
    "two-carbon-family.svg",
    panel=(180, 170),
    per_row=4,
)

grid_svg(
    [
        ("CCO", "hydroxyl · ethanol", "[OX2H]"),
        ("CCOCC", "ether · diethyl ether", "[#6][OX2][#6]"),
        ("CC=O", "aldehyde · acetaldehyde", "[CX3H1]=O"),
        ("CC(=O)C", "ketone · acetone", "[#6][CX3](=O)[#6]"),
        ("CC(=O)O", "carboxyl · acetic acid", "C(=O)[OX2H]"),
        ("CC(=O)OCC", "ester · ethyl acetate", "[CX3](=O)[OX2][#6]"),
    ],
    "groups-oxygen.svg",
)

grid_svg(
    [
        ("CCN", "amine · ethylamine", "[NX3;H2]"),
        ("CC(=O)NC", "amide", "[CX3](=O)[NX3]"),
        ("CCS", "thiol · ethanethiol", "[SX2H]"),
        ("COP(=O)(O)O", "phosphate", "P(=O)([OX2])([OX2])"),
    ],
    "groups-nsp.svg",
    panel=(220, 190),
    per_row=4,
)

# aspirin with the confusion pair highlighted in two colours
asp = prepared("CC(=O)Oc1ccccc1C(=O)O")
ester_atoms = match_atoms(asp, "[CX3](=O)[OX2][#6]")
carboxyl_atoms = match_atoms(asp, "[CX3](=O)[OX2H]")
ester_atoms = [a for a in ester_atoms if a not in carboxyl_atoms]
colours = {a: AMBER for a in ester_atoms}
colours.update({a: BLUE for a in carboxyl_atoms})
d = rdMolDraw2D.MolDraw2DSVG(340, 280)
opts = d.drawOptions()
opts.bondLineWidth = 2
opts.padding = 0.12
opts.legendFontSize = 15
d.DrawMolecule(
    asp,
    legend="aspirin: ester (amber) and carboxyl (blue)",
    highlightAtoms=ester_atoms + carboxyl_atoms,
    highlightAtomColors=colours,
)
d.FinishDrawing()
(FIGS / "aspirin-groups.svg").write_text(d.GetDrawingText(), encoding="utf-8")
print("wrote aspirin-groups.svg")

# ------------------------------------------------------------- widget assets

BLURBS = {
    "ester": "a C=O with an oxygen continuing the chain — made from an acid and an alcohol, and split again by water.",
    "carboxyl": "C=O and OH sharing one carbon: the acid group, which gives up its proton.",
    "amide": "a C=O bonded straight to nitrogen: rigid and stable — the unit that holds proteins together.",
    "hydroxyl": "an OH on carbon: it hydrogen-bonds with water and pulls molecules into solution.",
    "amine": "a nitrogen with a spare electron pair: the base group, which picks up protons.",
    "aldehyde": "a C=O at a chain end with one hydrogen still attached: the reactive end of every sugar.",
    "benzene ring": "six flat carbons sharing their electrons around the loop — rigid, stable, and everywhere in drugs.",
}

WIDGET_MOLECULES = {
    "aspirin": {
        "smiles": "CC(=O)Oc1ccccc1C(=O)O",
        "label": "aspirin",
        "groups": [
            ("ester", "[CX3](=O)[OX2][#6]"),
            ("carboxyl", "[CX3](=O)[OX2H]"),
            ("benzene ring", "c1ccccc1"),
        ],
    },
    "paracetamol": {
        "smiles": "CC(=O)Nc1ccc(O)cc1",
        "label": "paracetamol",
        "groups": [
            ("amide", "[CX3](=O)[NX3]"),
            ("hydroxyl", "[OX2H]"),
            ("benzene ring", "c1ccccc1"),
        ],
    },
    "adrenaline": {
        "smiles": "CNCC(O)c1ccc(O)c(O)c1",
        "label": "adrenaline",
        "groups": [
            ("amine", "[NX3;H1]"),
            ("hydroxyl", "[OX2H]"),
            ("benzene ring", "c1ccccc1"),
        ],
    },
    "alanine": {
        "smiles": "CC(N)C(=O)O",
        "label": "alanine (an amino acid)",
        "groups": [
            ("amine", "[NX3;H2]"),
            ("carboxyl", "[CX3](=O)[OX2H]"),
        ],
    },
    "glucose": {
        "smiles": "OCC(O)C(O)C(O)C(O)C=O",
        "label": "glucose (open-chain form)",
        "groups": [
            ("aldehyde", "[CX3H1]=O"),
            ("hydroxyl", "[OX2H]"),
        ],
    },
}

W, H = 380, 300

for name, spec in WIDGET_MOLECULES.items():
    mol = prepared(spec["smiles"])
    d = rdMolDraw2D.MolDraw2DSVG(W, H)
    opts = d.drawOptions()
    opts.bondLineWidth = 2
    opts.padding = 0.14
    d.DrawMolecule(mol)
    d.FinishDrawing()
    (ASSETS / f"{name}.svg").write_text(d.GetDrawingText(), encoding="utf-8")

    # Carboxyl matches subsume part of an ester match (the shared C=O never
    # overlaps here because the SMARTS are exclusive; still, drop duplicate
    # atoms from later groups so a click resolves to one group only).
    taken = set()
    groups = []
    for gname, smarts in spec["groups"]:
        atoms = [a for a in match_atoms(mol, smarts) if a not in taken]
        taken.update(atoms)
        points = []
        for a in atoms:
            p = d.GetDrawCoords(a)
            points.append([round(p.x, 1), round(p.y, 1)])
        groups.append({"name": gname, "blurb": BLURBS[gname], "points": points})

    meta = {"label": spec["label"], "w": W, "h": H, "groups": groups}
    (ASSETS / f"{name}.json").write_text(json.dumps(meta), encoding="utf-8")
    print(f"wrote groups/{name}.svg + .json ({sum(len(g['points']) for g in groups)} points)")
