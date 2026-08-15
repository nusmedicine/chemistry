# Taught ledger

The cumulative record of every term and every piece of notation the book has
introduced, chapter by chapter. Purpose: defeat the curse of knowledge. A
novice reader owns *only* what appears above the line they are reading.

**The rule:** before committing a chapter, sweep its text for every technical
term and every piece of notation (arrows, brackets, subscripts, symbols). Each
one must either appear in an earlier chapter's ledger entry or be introduced —
defined at first use — in the chapter itself, and added to this ledger in the
same commit. Anything that fails the sweep is a gap: teach it or move it.
"Obvious" is not an exemption; the reactions-before-equilibrium gap this file
exists to prevent was made of obvious things.

## Part I roadmap page (00-foundations-roadmap)

Teaches nothing, by design — the reader has not yet met chapter 1. Every
technical word on it appears only inside a chapter title or is glossed in
plain language. Keep it term-free when editing.

## Chapter 1 — Atoms and elements

Terms: atom, nucleus, proton, neutron, electron, charge (+/−), atomic number,
element, mass number, isotope, shell, outer shell, valence electrons, ion,
chloride (chlorine's ion, named), electrolyte, CHNOPS, trace element, periodic table, column.
Notation: element symbols (H, C, Na…), shell configurations "2, 8, 1",
ion charges Na⁺ / Cl⁻ / Ca²⁺, carbon-12 style isotope names.

## Chapter 2 — Chemical bonding

Terms: ionic bond, lattice (a repeating stack), covalent bond, molecule, shared pair, double bond,
triple bond, electronegativity, polar/nonpolar bond, dipole, partial charge.
Notation: chemical formulas (H₂O, CO₂, CH₄, NaCl, MgCl₂ — subscripts as
identity), bond lines (O=O, N≡N), δ+ / δ−, the electronegativity "gap" (ΔEN in other books, never written so here), 10¹⁸-style powers of ten (glossed as a 1 followed by zeros).

## Chapter 3 — Molecular shape and intermolecular forces

Terms: lone pair, tetrahedron/tetrahedral, bent, pyramid, bond angle, polar
molecule, hydrogen bond, dispersion forces, van der Waals forces, like
dissolves like, hydrophobic, hydrophilic, hydrophobic effect, amphipathic,
micelle, bilayer (two back-to-back amphipathic sheets; oily interior),
physical change (boiling/melting/dissolving leave molecules intact).
Notation: degree angles (109.5°), dashed H-bond lines in figures.

## Chapter 4 — Chemical reactions

Terms: chemical reaction, reactant, product, conservation of atoms, chemical
equation, coefficient (vs subscript), balanced equation, exothermic,
endothermic, reversible reaction (also "two-way"), carbonic acid (H₂CO₃,
named as the reversible example; its acid chemistry waits for ch 8).
Notation: the reaction arrow →, coefficients (2 H₂O), the double arrow ⇌.

## Chapter 5 — Amount of substance and concentration

Terms: mole, relative atomic mass (the periodic-table number, isotope-averaged), molar mass, concentration, solute, solvent, dilution.
Notation: mol, g/mol, mol/L, mmol/L, µmol/L, nmol/L, prefixes milli/micro/nano,
scientific notation refresher (10⁻³ etc.), C₁V₁ = C₂V₂, mg/dL.

## Chapter 6 — Equilibrium

Terms: dynamic equilibrium, equilibrium constant, Le Chatelier's principle,
open vs closed system.
Notation: K, square brackets [A] for concentration in expressions.

## Chapter 7 — Reaction energy and rates

Terms: ΔG (Gibbs energy change; counts how far a reaction spreads its molecules out as well as heat, so a heat-absorbing reaction can be downhill — the word entropy is not used), spontaneous (energetically allowed),
activation energy, rate (of reaction), catalyst, catalase, enzyme,
coupled reactions, ATP/ADP, phosphate group as the thing that passes between
a coupled pair (named here, with its chemistry deferred), the shared
intermediate (the starting material with ATP's outer phosphate attached,
more reactive than it was, and the molecule that goes on to the product),
kilojoule per mole as the unit of reaction
energies and barriers (moved forward from ch 9, which used to introduce kJ
first), the share of collisions carrying at least the activation energy
(quoted at body temperature, collapsing as the barrier grows; rate depends
on that share as well as on how often molecules meet and how they are
oriented, so a profile fixes the share and not the speed).
Notation: ΔG sign convention, kJ/mol, reaction profile (energy against
progress of reaction, with the barrier as a hump between reactant and
product levels).

## Chapter 8 — Acids, bases, and buffers

Terms: pH, acid (proton donor), base (proton acceptor), conjugate pair,
strong/weak acid, dissociated, Ka, pKa, protonated/deprotonated, buffer,
titration, half-equivalence, equivalence point.
Notation: pH = −log₁₀[H⁺], pKa, Henderson–Hasselbalch equation, HA / A⁻ / B /
BH⁺ shorthand.

## Chapter 9 — Oxidation and reduction

Terms: oxidation, reduction, redox, oxidising agent, reducing agent,
the carbon oxidation ladder (H-loss/O-gain shortcut),
electron carrier, NAD⁺/NADH, FAD (named), redox couple,
electron transport chain (named), final electron acceptor.
Notation: e⁻ (a bare electron in a half-equation), kJ.

## Part II roadmap page (00-organic-roadmap)

Same rule as the Part I roadmap: teaches nothing new. It may use any term
Part I taught; anything from Part II appears only as a chapter title or is
glossed in plain words (the C=O group, mirror-image pairs, clusters of
atoms) — never as an unexplained term.

## Chapter 10 — Carbon frameworks

Terms: organic chemistry (name and its dead origin), hydrocarbon, skeleton/
framework, skeletal formula (corners and ends are carbons, hydrogens on
carbon implied, other atoms written out), chain, branch, ring, benzene
ring (flat, electrons shared around the loop), free rotation of single
bonds, double-bond rigidity, kink, saturated, unsaturated, molecular
formula (as the name for C₃H₆O₃-style formulas).
Notation: skeletal line drawings, the hexagon-with-circle benzene symbol,
condensed formulas (CH₃CH₂OH).

## Chapter 11 — Functional groups

Terms: functional group, hydroxyl, ether, carbonyl as aldehyde vs ketone,
carboxyl, ester, alcohol (as a class: any molecule whose working group is a hydroxyl on carbon), amine (fish smell; lone pair), amide (no base;
rigid, protein unit), thiol, sulfur–sulfur pairing (named, not yet
"disulfide"), phosphate (charged at body pH), "same group, same
behaviour", amino acid (first defined here: an amine and a carboxyl on one skeleton), protein (named as the amide-linked chain; defined by structure in ch 15).
Notation: group highlighting in figures; SH; the P-in-oxygens phosphate
drawing.

## Chapter 12 — Isomerism and stereochemistry

Terms: isomer, structural isomer, cis, trans, trans fat, partial
hydrogenation (named), chiral/chirality, chiral centre, enantiomer,
superimpose (lay one over the other so every atom coincides), receptor (a cell-surface protein that binds a molecule and responds; glossed here, developed in ch 18), D/L and R/S (read as fixed labels; assignment rules out of
scope), three-point contact (an enzyme surface touching three groups at
once; only one enantiomer completes the set), single-enantiomer drug
(named in pointer).
Notation: wedge (bond towards the viewer) and dash (bond behind the
page); COO⁻ and NH₃⁺ glossed in passing (ch 13 develops them).

## Chapter 13 — Carboxylic acids, amines, and ionisation

Terms: typical pKa ranges (carboxyl ≈ 2–5; amine ≈ 8–11, quoted for the
protonated form per chapter 8's convention), the ionised form (acid:
deprotonated and negative; base: protonated and positive), zwitterion,
hydrochloride salt (named only in the Formulation pointer), amino acid
transport channels (named), the neutral-form-crosses-membranes rule.
Notation: COO⁻ and NH₃⁺ charged-group formulas.

## Chapter 14 — Reactions of the carbonyl group

Terms: nucleophile / nucleophilic addition (lone pair joins the δ+
carbonyl carbon; reversible; flat carbon becomes tetrahedral), hydrate
(water's addition product), hemiacetal (one carbon holding OH and an
O–C link; "a carbonyl in storage"), acetal (two O–C links, no OH; stable
until acid or an enzyme splits it), glucose ring closure (intramolecular
hemiacetal; the old aldehyde carbon becomes a new chiral centre with two
ring forms, names deferred), imine (C=N; reversible; distinct from
amide), lactase / lactose intolerance (named in one anchor sentence),
browning as sugar–amine chemistry (Maillard not named). Glycation,
HbA1c and pyridoxal phosphate are named only in the Where-this-leads
pointers, not taught.
Notation: positional carbon numbering (C1, C5 — glossed in text).

## Chapter 15 — Condensation and hydrolysis

Terms: hydrolysis (water splits a link; its OH and H cap the cut ends),
condensation (two molecules join, water given off), polymer, monomer,
glycerol, fatty acid (long hydrocarbon chain ending in a carboxyl),
triglyceride (glycerol + three fatty acids, three ester links), peptide
bond (the amide between two amino acids), phosphoester, anhydride /
phosphoanhydride ("without water"; two acids joined), ATP's structure
read as links (sugar-and-rings stalk unnamed; adenosine/adenine deferred),
water ≈ 55 mol/L as a reactant in excess, favoured-but-slow (unstable by
equilibrium, stable by rate), aspartame (worked example; amino acids not
named). DNA backbone, penicillin's strained amide and prodrugs appear
only as one-sentence anchors or Where-this-leads pointers.
Notation: none new.

## Chapter 16 — The biomolecules

Terms: biomolecule (the four families), Haworth-style drawing (groups
strictly up or down; front edge nearest), anomer / α (OH down) / β (OH
up), glycosidic bond (the sugar–sugar acetal; named anomer-1,4 style),
maltose, starch, glycogen (α-1,6 branches named), cellulose / dietary
fibre, D-sugar as the biological default, glycation (uncatalysed
imine-type attachment; taught, was pointer-only in ch 14), HbA1c
(taught), lipid (defined by oil-solubility), fatty-acid shorthand
(C16:0 = carbons:double bonds), palmitic/oleic (named), phospholipid,
head group, cholesterol (anatomy only), backbone, side chain, the four
side-chain classes (hydrophobic/polar/acidic/basic), residue,
N-terminus / C-terminus (read N → C), cysteine, disulfide bridge
(ch 11's sulfur pairing named), L-amino acid default, insulin
(disulfide anchor), base in the nucleotide sense (flagged as a different sense from ch 8's proton acceptor) / adenine, guanine, cytosine, thymine (A G C
T), ribose / deoxyribose, nucleotide, phosphodiester, RNA (named, one
sentence), leucine/serine/aspartate/lysine/alanine/glycine (class
examples only, structures not required), galactose, fructose, steroid hormones and bile salts (named only), sugars = carbohydrates (the class name given once in the families table).
Notation: prime numbering 1′–5′, strand direction 5′ → 3′, α-1,4 /
β-1,4 / α-1,6 link names.

## Chapter 17 — The chemical moves of metabolism

Terms: move (plain-English organiser), central metabolism (the shared pathways that dismantle food and rebuild the body's molecules), hydride (H⁻, hydrogen with both
bonding electrons), dehydrogenase, FADH₂ (FAD's loaded form), kinase,
phosphorylation / phosphoryl transfer (named as lecture-note labels for phosphate transfer),
glucose 6-phosphate (the chapter's single named intermediate), carrier (ch 9's sense kept: a molecule holding a group or an electron pair ready to hand on),
"high-energy bond" decoded (a reaction property, never a spring in the
bond), acyl, acetyl, thioester, coenzyme A / CoA (thiol-tipped handle,
structure not drawn), acetyl-CoA, decarboxylation, hydration/
isomerisation (as adjustments, named), transamination, pyridoxal
phosphate as vitamin B6's working form (cashing ch 14's pointer),
steady state (constant amounts, matched flows; vs equilibrium), ATP
turnover (~50 g pool, ~65 kg/day flow). Glycolysis, TCA cycle and fat
oxidation are named only in Where-this-leads pointers.
Notation: the ~P squiggle, read as shorthand; R for "the rest of the molecule" (glossed once, in R–C=O).

## Chapter 18 — Molecular recognition

Terms: recognition/binding (plain use), attraction strengths table
(kJ/mol scale for weak contacts), ionic contact, folding / fold,
hydrophobic (dry) core, hydrogen-bond donor (N–H, O–H) and acceptor (a lone pair on N or O), binding site, active site, ligand, denature (egg-white
anchor), base pair (A:T two H-bonds, G:C three; two-ring faces
one-ring), double helix (named), complementarity (each strand specifies
its partner), membrane protein (hydrophobic belt), channel (lined
pore — how ions and other charged passengers such as amino acids cross, cashing ch 1's electrolytes pointer), receptor
(outward binding site), Kd (dissociation constant; small = tight;
[ligand] = Kd gives half-occupancy), occupancy = c ÷ (c + Kd), affinity,
specificity. Dose–response, competition and enzyme saturation are named
only in Where-this-leads pointers.
Notation: Kd; the occupancy fraction written in words and plain arithmetic.

## Chapter 19 — The chemistry of drugs

Terms: phenol (hydroxyl on a benzene ring; weak acid, p*K*{sub}`a` 9.5), pyridine ring and sulfoxide (named, from the four-medicines figure), activated donor (a group loaded onto a carrier, as acetyl on CoA),
logP (octanol/water partition, logarithmic, measured on the uncharged
form), blood–brain barrier (capillary cells sealed to one another, so entry means crossing
membranes), pH partition rule (uncharged form crosses; stated with its
limit, that surface area and time decide where absorption happens), ion
trapping, urine alkalinisation with sodium bicarbonate (aspirin overdose,
cashing ch 8's deferred pointer), phase I and phase II metabolism, P450
enzymes (one O atom into the drug, the other to water), NADPH (NADH's
near-twin, for building work), conjugation, glucuronic acid / glucuronide,
sulfate conjugate, NAPQI (named as paracetamol's reactive oxidation
product), glutathione (three-unit peptide, cysteine thiol), acetylcysteine
(named as the antidote), prodrug, esterase, proton pump (named, and the source of the drug-class name), β-lactam (ch 15's strained
amide, now named), conjugation disambiguated from conjugate pairs, aspirin's hydrolysis to salicylic acid (cashing ch 11's ester pointer).
Notation: 10^(pH − pKa) as the charged/uncharged ratio (the Henderson–
Hasselbalch rearrangement, written out); logP values on a signed scale.

Deliberately not taught: anion and cation (Parts I–II say "negatively
charged" and "the ionised form", and this chapter keeps to that),
bioavailability, half-life, clearance, volume of distribution, racemate,
enzyme-inhibition constants. Pharmacokinetics, prescribing interactions and
dose–response appear only in Where this leads.

## Part III roadmap page (00-bridge-roadmap)

Same rule as the earlier roadmap pages: teaches nothing new. It may use
anything Parts I–II taught; Part III ideas appear only as chapter titles
or in plain words (binding without bonds, medicines read as molecules) —
never as unexplained terms.
