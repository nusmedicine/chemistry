"""Generate the chapter 12 isomerism/stereochemistry figures and 3D models.

Run with: .venv/Scripts/python.exe scripts/figures/ch12_stereo.py
Figures committed to content/part2-organic/figures/:
  formula-twins.svg     ethanol vs dimethyl ether (structural isomers)
  cis-trans-fats.svg    oleic (cis) vs elaidic (trans) acid
  alanine-mirror.svg    L- and D-alanine with wedge bonds
  thalidomide.svg       thalidomide with its chiral centre highlighted

3D models for chem-superpose, embedded and optimised locally with RDKit
(no external downloads), written to interactive/public/structures/:
  alanine-pair.sdf  L-alanine, then D-alanine pre-aligned onto it at the
                    chiral centre and three substituent anchors, so the
                    superimposed view shows three groups coinciding and
                    the fourth pair pointing opposite ways.
"""

import math
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import AllChem, rdDepictor, rdMolAlign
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


def embedded(smi, name):
    mol = Chem.MolFromSmiles(smi)
    mol = Chem.AddHs(mol)
    params = AllChem.ETKDGv3()
    params.randomSeed = 42  # reproducible builds
    AllChem.EmbedMolecule(mol, params)
    AllChem.MMFFOptimizeMolecule(mol)
    mol.SetProp("_Name", name)
    return mol


l_ala = embedded("C[C@@H](C(=O)O)N", "L-alanine")
d_ala = embedded("C[C@H](C(=O)O)N", "D-alanine")

# Atom order is identical in both (same SMILES layout): 0 methyl C,
# 1 chiral C, 2 carboxyl C, 3/4 O, 5 N; hydrogens appended after.
CHIRAL_C = 1
ANCHORS = [0, 1, 2, 5]  # methyl, centre, carboxyl, amino — the matched three legs

# Align D onto L using only the centre and three substituent anchors: those
# then coincide, and the mismatch concentrates in the fourth substituent
# (the chiral centre's hydrogen) instead of smearing over all atoms.
rmsd = rdMolAlign.AlignMol(d_ala, l_ala, atomMap=[(a, a) for a in ANCHORS])


def centre_hydrogen(mol):
    for nbr in mol.GetAtomWithIdx(CHIRAL_C).GetNeighbors():
        if nbr.GetAtomicNum() == 1:
            return nbr.GetIdx()
    raise ValueError("no hydrogen on the chiral centre")


h_l = centre_hydrogen(l_ala)
h_d = centre_hydrogen(d_ala)
assert h_l == h_d, "atom ordering diverged between the enantiomers"

writer = Chem.SDWriter(str(STRUCT / "alanine-pair.sdf"))
writer.write(l_ala)
writer.write(d_ala)
writer.close()
print(
    f"wrote structures/alanine-pair.sdf "
    f"(anchor RMSD {rmsd:.3f} Å; chiral C index {CHIRAL_C}, centre H index {h_l})"
)
