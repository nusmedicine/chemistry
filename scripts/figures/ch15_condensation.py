"""Generate the chapter 15 condensation-and-hydrolysis figures.

Run with: .venv/Scripts/python.exe scripts/figures/ch15_condensation.py
Outputs committed to content/part2-organic/figures/:
  ester-scheme.svg         acetic acid + ethanol -> ethyl acetate + water
  peptide-scheme.svg       glycine + alanine -> dipeptide + water
  phosphoester-scheme.svg  methanol + phosphoric acid -> methyl phosphate + water
  anhydride-scheme.svg     two phosphoric acids -> pyrophosphate + water
  atp-links.svg            ATP with its anhydride bridges and ester link marked

All molecules are drawn in their uncharged forms and without stereochemistry:
the figures teach connectivity, not configuration or charge state.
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


# ----------------------------------------------------- condensation schemes
# Acetic acid + ethanol -> ethyl acetate + water (the ester link).
draw_reaction("CC(=O)O.OCC>>CC(=O)OCC.O", "ester-scheme.svg")
# Glycine + alanine -> a dipeptide + water (the amide link between amino acids).
draw_reaction("NCC(=O)O.CC(N)C(=O)O>>NCC(=O)NC(C)C(=O)O.O", "peptide-scheme.svg", width=820)
# Methanol + phosphoric acid -> methyl phosphate + water (the phosphoester link).
draw_reaction("CO.OP(=O)(O)O>>COP(=O)(O)O.O", "phosphoester-scheme.svg")
# Two phosphoric acids -> pyrophosphate + water (the anhydride link).
draw_reaction("OP(=O)(O)O.OP(=O)(O)O>>OP(=O)(O)OP(=O)(O)O.O", "anhydride-scheme.svg")

# ------------------------------------------------------------- ATP's links
atp = Chem.MolFromSmiles("Nc1ncnc2c1ncn2C1OC(COP(=O)(O)OP(=O)(O)OP(=O)(O)O)C(O)C1O")

# The two P-O-P anhydride bridges and the single C-O-P ester link.
anhydride_matches = atp.GetSubstructMatches(Chem.MolFromSmarts("[#15]-[#8]-[#15]"))
ester_matches = atp.GetSubstructMatches(Chem.MolFromSmarts("[CX4]-[#8]-[#15]"))
assert len(anhydride_matches) == 2
assert len(ester_matches) == 1

atom_colors = {}
bond_ids = []
bond_colors = {}
for match, colour in [(m, AMBER) for m in anhydride_matches] + [
    (m, BLUE) for m in ester_matches
]:
    for idx in match:
        atom_colors[idx] = colour
    for a, b in zip(match, match[1:]):
        bond = atp.GetBondBetweenAtoms(a, b)
        bond_ids.append(bond.GetIdx())
        bond_colors[bond.GetIdx()] = colour

rdDepictor.Compute2DCoords(atp)
d = rdMolDraw2D.MolDraw2DSVG(760, 300)
opts = d.drawOptions()
opts.legendFontSize = 14
opts.bondLineWidth = 2
opts.padding = 0.08
rdMolDraw2D.PrepareAndDrawMolecule(
    d,
    atp,
    legend="ATP: two anhydride bridges (amber), one ester link to the sugar (blue)",
    highlightAtoms=list(atom_colors),
    highlightAtomColors=atom_colors,
    highlightBonds=bond_ids,
    highlightBondColors=bond_colors,
)
d.FinishDrawing()
(FIGS / "atp-links.svg").write_text(d.GetDrawingText(), encoding="utf-8")
print("wrote atp-links.svg")
