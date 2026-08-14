"""Generate the chapter 12 isomerism/stereochemistry figures and 3D models.

Run with: .venv/Scripts/python.exe scripts/figures/ch12_stereo.py
Figures committed to content/part2-organic/figures/:
  formula-twins.svg     ethanol vs dimethyl ether (structural isomers)
  cis-trans-fats.svg    oleic (cis) vs elaidic (trans) acid
  alanine-mirror.svg    L- and D-alanine with wedge bonds
  thalidomide.svg       thalidomide with its chiral centre highlighted

3D models for chem-mol3d, embedded and optimised locally with RDKit
(no external downloads), written to interactive/public/structures/:
  l-alanine.sdf
  d-alanine.sdf
"""

import math
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import AllChem, rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

ROOT = Path(__file__).resolve().parents[2]
FIGS = ROOT / "content" / "part2-organic" / "figures"
STRUCT = ROOT / "interactive" / "public" / "structures"
FIGS.mkdir(parents=True, exist_ok=True)
STRUCT.mkdir(parents=True, exist_ok=True)

AMBER = (0.98, 0.84, 0.55)


def prepared(smiles):
    mol = Chem.MolFromSmiles(smiles)
    rdDepictor.Compute2DCoords(mol)
    return mol


def grid_svg(items, fname, panel=(240, 210), per_row=None, highlights=None):
    mols = [prepared(smi) for smi, _ in items]
    legends = [legend for _, legend in items]
    highlights = highlights or [[] for _ in mols]
    per_row = per_row or len(mols)
    rows = math.ceil(len(mols) / per_row)
    d = rdMolDraw2D.MolDraw2DSVG(panel[0] * per_row, panel[1] * rows, panel[0], panel[1])
    opts = d.drawOptions()
    opts.legendFontSize = 15
    opts.bondLineWidth = 2
    opts.padding = 0.12
    opts.addStereoAnnotation = False
    d.DrawMolecules(
        mols,
        legends=legends,
        highlightAtoms=highlights,
        highlightAtomColors=[{a: AMBER for a in hs} for hs in highlights],
    )
    d.FinishDrawing()
    (FIGS / fname).write_text(d.GetDrawingText(), encoding="utf-8")
    print(f"wrote {fname}")


# ------------------------------------------------------------------ 2D figures

grid_svg(
    [
        ("CCO", "ethanol: C₂H₆O"),
        ("COC", "dimethyl ether: C₂H₆O"),
    ],
    "formula-twins.svg",
    panel=(230, 190),
)

grid_svg(
    [
        ("CCCCCCCC/C=C\\CCCCCCCC(=O)O", "oleic acid: cis — the kink of chapter 10"),
        ("CCCCCCCC/C=C/CCCCCCCC(=O)O", "elaidic acid: trans — nearly straight"),
    ],
    "cis-trans-fats.svg",
    panel=(640, 170),
    per_row=1,
)

grid_svg(
    [
        ("C[C@@H](C(=O)O)N", "L-alanine"),
        ("C[C@H](C(=O)O)N", "D-alanine"),
    ],
    "alanine-mirror.svg",
    panel=(250, 210),
)

thal = prepared("O=C1CCC(N2C(=O)c3ccccc3C2=O)C(=O)N1")
centres = [idx for idx, _ in Chem.FindMolChiralCenters(thal, includeUnassigned=True)]
d = rdMolDraw2D.MolDraw2DSVG(320, 260)
opts = d.drawOptions()
opts.legendFontSize = 15
opts.bondLineWidth = 2
opts.padding = 0.12
d.DrawMolecule(
    thal,
    legend="thalidomide: one chiral centre (highlighted)",
    highlightAtoms=centres,
    highlightAtomColors={a: AMBER for a in centres},
)
d.FinishDrawing()
(FIGS / "thalidomide.svg").write_text(d.GetDrawingText(), encoding="utf-8")
print("wrote thalidomide.svg")

# ------------------------------------------------- 3D models (local embedding)

for name, smi in [
    ("l-alanine", "C[C@@H](C(=O)O)N"),
    ("d-alanine", "C[C@H](C(=O)O)N"),
]:
    mol = Chem.MolFromSmiles(smi)
    mol = Chem.AddHs(mol)
    params = AllChem.ETKDGv3()
    params.randomSeed = 42  # reproducible builds
    AllChem.EmbedMolecule(mol, params)
    AllChem.MMFFOptimizeMolecule(mol)
    mol.SetProp("_Name", name)
    writer = Chem.SDWriter(str(STRUCT / f"{name}.sdf"))
    writer.write(mol)
    writer.close()
    print(f"wrote structures/{name}.sdf")
