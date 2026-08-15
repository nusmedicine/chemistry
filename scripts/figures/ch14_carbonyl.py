"""Generate the chapter 14 carbonyl-chemistry figures.

Run with: .venv/Scripts/python.exe scripts/figures/ch14_carbonyl.py
Outputs committed to content/part2-organic/figures/:
  hemiacetal-scheme.svg   acetaldehyde + methanol -> hemiacetal (RDKit reaction)
  glucose-ring.svg        open-chain glucose beside its ring, key atoms marked
  imine-scheme.svg        acetaldehyde + methylamine -> imine + water

Sugar drawings are deliberately stereo-free: the figures teach connectivity
(which atoms bond where), not configuration.
"""

from pathlib import Path

from rdkit import Chem
from rdkit.Chem import AllChem, rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

FIGS = Path(__file__).resolve().parents[2] / "content" / "part2-organic" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)

AMBER = (0.96, 0.62, 0.04)
BLUE = (0.55, 0.72, 0.94)


def draw_reaction(smiles, name, width=760, height=200):
    rxn = AllChem.ReactionFromSmarts(smiles, useSmiles=True)
    d = rdMolDraw2D.MolDraw2DSVG(width, height)
    d.drawOptions().bondLineWidth = 2
    d.drawOptions().padding = 0.08
    d.DrawReaction(rxn)
    d.FinishDrawing()
    (FIGS / name).write_text(d.GetDrawingText(), encoding="utf-8")
    print(f"wrote {name}")


# --------------------------------------------- hemiacetal and imine schemes
# Acetaldehyde + methanol -> the hemiacetal (one carbon holding OH and OR).
draw_reaction("CC=O.CO>>COC(C)O", "hemiacetal-scheme.svg")
# Hemiacetal + a second methanol -> the acetal (two OR links), releasing water.
draw_reaction("COC(C)O.CO>>COC(C)OC.O", "acetal-scheme.svg")
# Acetaldehyde + methylamine -> the imine, releasing water.
draw_reaction("CC=O.CN>>CC=NC.O", "imine-scheme.svg")

# ------------------------------------------------------- glucose ring closure
# Atom indices follow the SMILES atom order (asserted below).
open_chain = Chem.MolFromSmiles("OCC(O)C(O)C(O)C(O)C=O")
ring = Chem.MolFromSmiles("OCC1OC(O)C(O)C(O)C1O")

OPEN_ATTACK_O = 3  # the C5 hydroxyl oxygen that will bridge into the ring
OPEN_CARBONYL_C = 10  # the aldehyde carbon (C1)
assert open_chain.GetAtomWithIdx(OPEN_ATTACK_O).GetSymbol() == "O"
assert (OPEN_CARBONYL_C,) == tuple(
    open_chain.GetSubstructMatch(Chem.MolFromSmarts("[CX3H1]=O"))[:1]
)

RING_O = 3  # the ring oxygen (was the C5 hydroxyl)
RING_ANOMERIC_C = 4  # the old aldehyde carbon, now a new chiral centre
RING_NEW_OH = 5  # the carbonyl oxygen, now an OH
a = ring.GetAtomWithIdx(RING_ANOMERIC_C)
assert a.GetSymbol() == "C"
assert {n.GetIdx() for n in a.GetNeighbors() if n.GetSymbol() == "O"} == {RING_O, RING_NEW_OH}

for m in (open_chain, ring):
    rdDepictor.Compute2DCoords(m)

d = rdMolDraw2D.MolDraw2DSVG(760, 250, 380, 250)
opts = d.drawOptions()
opts.legendFontSize = 14
opts.bondLineWidth = 2
opts.padding = 0.12
d.DrawMolecules(
    [open_chain, ring],
    legends=[
        "open chain: aldehyde, with a hydroxyl in reach",
        "ring: one carbon now holds both oxygens",
    ],
    highlightAtoms=[
        [OPEN_ATTACK_O, OPEN_CARBONYL_C],
        [RING_O, RING_ANOMERIC_C, RING_NEW_OH],
    ],
    highlightAtomColors=[
        {OPEN_ATTACK_O: AMBER, OPEN_CARBONYL_C: BLUE},
        {RING_O: AMBER, RING_ANOMERIC_C: BLUE, RING_NEW_OH: BLUE},
    ],
)
d.FinishDrawing()
(FIGS / "glucose-ring.svg").write_text(d.GetDrawingText(), encoding="utf-8")
print("wrote glucose-ring.svg")
