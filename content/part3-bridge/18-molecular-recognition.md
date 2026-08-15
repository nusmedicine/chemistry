# Molecular recognition

:::{chem-bridge} chapter 17
Metabolism's moves all wait for an enzyme, and the enzyme is the sharpest case of something more general: a protein binding one chosen molecule, tightly and specifically, with no covalent bond involved. How weak attractions manage that — folding chains, pairing DNA's strands, setting proteins into membranes and holding molecules on receptors — is this chapter's subject.
:::

## Learning objectives

By the end of this chapter you can:

1. List the attractions available between molecules and place their strengths against a covalent bond.
2. Explain how those attractions fold a protein chain, pair DNA's bases, and hold proteins in membranes.
3. Describe binding as complementarity: matched shape, matched contacts, matched handedness.
4. Read Kd as a dissociation constant: small Kd means tight binding, and at a ligand concentration equal to Kd, half the sites are occupied.
5. Predict what a pH change does to a binding contact.

## The attractions, gathered

A covalent bond takes about 350 kJ per mole to break. Everything recognition uses is far weaker:

| Attraction | Acts between | Rough strength (kJ/mol) |
| --- | --- | --- |
| hydrogen bond | a δ+ hydrogen and a lone pair on O or N | about 20 |
| ionic contact | a full + and a full − charge, in water | 5–20 |
| dispersion | any two surfaces in close contact | 1–5 per patch, adding with area |
| hydrophobic effect | nonpolar surfaces, pushed together by water | an exclusion, not a bond |

Individually feeble, these attractions become firm in numbers, and their weakness is a working requirement: binding in biology must be reversible at body temperature, and covalent bonds are not.

## Folding

In water, a protein chain of several hundred residues collapses to one specific shape within seconds, and the side-chain classes decide the shape. Hydrophobic side chains are squeezed inward by the water they cannot join, forming a dry, **hydrophobic core**: the exclusion that gathers oil into droplets, now sculpting a molecule. Polar and charged side chains end up on the outside, facing the water. Hydrogen bonds and ionic contacts between distant parts of the chain pin the arrangement, and an occasional disulfide bridge staples it.

:::{figure} figures/folding-forces.svg
:alt: A schematic folded protein chain. Grey hydrophobic side chains cluster in a shaded central core; blue polar and amber or red charged side chains sit on the outside. A dashed blue line between two surface groups is labelled hydrogen bond, and a dotted amber line between a plus and a minus group is labelled ionic contact.
One chain, folded. Water pushes the grey side chains into a dry core, and surface contacts hold the result in shape.
:::

The fold's surface is not smooth. It has crevices whose size, charge pattern and hydrogen-bond offerings are set by the residues lining them, and a crevice shaped to bind one molecule is a **binding site**. On an enzyme, where the bound molecule also reacts, the pocket is called the **active site**. The molecule a protein binds, drug or nutrient or hormone, is its **ligand**.

Folding is held by weak attractions, so it can be lost without breaking any bond of the chain. Heat or pH extremes **denature** a protein: cooking an egg white turns its dissolved proteins into a tangled solid, every peptide bond intact.

## Pairing

DNA's bases entered as flat, nitrogen-rich rings. Their edges are lined with hydrogen-bond donors (N–H) and acceptors (lone pairs on N and O), and the geometry works out to two exclusive partnerships: adenine pairs with thymine through two hydrogen bonds, guanine with cytosine through three. A two-ring base always faces a one-ring base, so every pair spans the same width between the two backbones.

:::{figure} figures/base-pairing.svg
:alt: Schematic of the two base pairs drawn between two vertical backbone marks. Adenine, a wide block, faces thymine, a narrow block, joined by two dashed lines labelled two hydrogen bonds. Below, guanine faces cytosine joined by three dashed lines labelled three hydrogen bonds. A note reads: a two-ring base always faces a one-ring base, so every pair spans the same width.
The two partnerships. Matched edges, matched widths, and one more hydrogen bond in G:C than in A:T.
:::

Two strands whose sequences match therefore pair along their entire length, weak bonds by the thousand, and twist into the double helix. Nothing covalent joins the strands, so heat can separate them and cooling lets them find each other again. Each strand specifies its partner (**complementarity**), and that is the chemical basis of copying genetic information, a story the molecular biology lectures take over.

:::{chem-mol3d} a DNA double helix (twelve base pairs)
:src: /structures/dna-duplex.pdb
:format: pdb
:view: stick
:height: 320
:::

## Set into membranes

Membrane proteins follow the folding rule with the sides swapped. A belt of hydrophobic side chains faces the bilayer's oily interior, polar surfaces face the water on either side, and the protein sits pinned through the membrane. Two shapes do most of medicine's work. A **channel** is a lined pore: a polar tunnel through the oily wall, and the way ions such as Na⁺ and K⁺, and other charged passengers such as amino acids, ever cross. A **receptor** holds a binding site facing the outside water, and binding nudges the protein's shape, and the change shows on the inner face: how a cell responds to a molecule it never lets in.

:::{figure} figures/bilayer-receptor.svg
:alt: A cross-section of a lipid bilayer: two rows of blue head groups with grey tails pointing inward. Set into it are a channel, drawn as two green pillars with a pore between them through which amber ions pass, and a receptor, a purple block spanning the membrane with a white binding pocket facing the outside water, holding a small red ligand.
The bilayer with its machinery. The channel's lining is polar, and the receptor's binding site faces outward while its other end faces the cell's interior.
:::

## Binding is an equilibrium

Binding is written like any reversible reaction: ligand + protein ⇌ complex. Its strength is quoted as **Kd**, the equilibrium constant of the *dissociation* direction, d for the complex falling apart. The harder the complex is to pull apart, the smaller the constant: **small Kd, tight binding**. The fraction of sites occupied follows concentration ÷ (concentration + Kd), so at a ligand concentration equal to Kd half the sites are occupied, the balance point, as pH equal to p*K*{sub}`a` gives half-protonation.

:::{figure} figures/binding-curve.svg
:alt: A graph of fraction of sites occupied against ligand concentration on a logarithmic axis running from one hundredth of Kd to one hundred times Kd. The curve is an S shape rising from near zero to near one, crossing one half exactly where the concentration equals Kd, marked with a dashed line.
Occupancy against concentration: the titration curve's shape, with Kd at the midpoint in place of p*K*{sub}`a`.
:::

Tightness is **affinity**, and Kd measures it. **Specificity** is a comparison: binding the right ligand far more tightly than the thousands of wrong ones, which takes a site whose shape, charges and hydrogen-bond partners all match at once. Handedness is part of the match: the three-point-contact rule means a chiral site completes its contacts with one enantiomer only, which is why mirror-image drugs can behave as different medicines.

::::{note} Worked example: two candidate drugs
**Drug A binds a receptor with Kd 1 nmol/L; drug B binds the same receptor with Kd 100 nmol/L. At a blood concentration of 10 nmol/L, roughly what fraction of receptors does each occupy?**

Occupancy follows concentration ÷ (concentration + Kd). Drug A: 10 ÷ 11 ≈ 0.9, so about nine sites in ten are filled. Drug B: 10 ÷ 110 ≈ 0.09, fewer than one in ten. At the same blood level, A achieves ten times the occupancy.

The inversion to avoid is reading the larger Kd as the stronger binder. Kd belongs to the falling-apart direction, so a large value means a loose complex. The scale runs like p*K*{sub}`a`'s.
::::

## When the pH changes

Every contact in a binding site depends on the state of the groups making it, and the charged contacts depend on pH. An amine can anchor a ligand ionically only while it is protonated; a COO⁻, only while it is deprotonated. Shift the pH across either group's p*K*{sub}`a` and the contact is lost: the ionisation balance of the acid–base chapters, now moving binding strengths rather than membrane crossing.

::::{note} Worked example: a contact against pH
**A ligand is held partly by an ionic contact: its amine (p*K*{sub}`a` 9) against a protein COO⁻. What happens to this contact at pH 7.4, and in a laboratory buffer at pH 11?**

At pH 7.4, 1.6 units below the p*K*{sub}`a`, the amine is protonated about 40 to 1: the positive charge is present and the contact holds. At pH 11, two units above, the ratio inverts to about 100 to 1 neutral: the charge is gone, the contact with it, and binding weakens sharply.

The error underneath is treating the ligand as one fixed structure. The molecule the protein meets at pH 11 is chemically different from the one at 7.4, and ionisation arithmetic applies to a bound ligand as much as to a free one.
::::

## Where this leads

- **Dose–response.** Pharmacology reads a drug's effect as receptor occupancy: the curve above with dose along the axis, and Kd read as potency.
- **Competition.** Two ligands for one site follow the same mass action, and a large share of medicines are deliberate competitors for a natural ligand's site, which pharmacology takes up.
- **Enzyme kinetics.** Rates that level off as active sites fill are the occupancy curve under different labels, and biochemistry's first-year enzyme equation starts there.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
In a folded protein in water, hydrocarbon side chains cluster in the interior because:
- they bond covalently to one another || The core is held by attractions and exclusion, not new bonds. Only cysteine pairs covalently.
- they attract each other more strongly than water attracts water || Dispersion between chains is weak. The push comes from water keeping its own hydrogen-bond network.
- they are repelled by the surface charges || Neutral chains feel no electrostatic repulsion. Exclusion by water is what buries them.
* water excludes them, as it excludes oil || The hydrophobic effect: water minimises contact with nonpolar surfaces, and the chains end up in a dry core.
:::

:::{chem-mcq}
DNA rich in G:C pairs needs a higher temperature to pull its strands apart because:
* each G:C pair adds three hydrogen bonds, not two || One extra weak bond per pair, over thousands of pairs, means separating the strands takes correspondingly more energy.
- G and C are joined covalently across the strands || Pairing is never covalent, whatever the bases. Strands separate without breaking either backbone.
- G:C pairs carry more backbone phosphate charge || The backbone is identical for every pair, and charge does not differ by base.
- longer molecules always separate at higher temperature || Length matters in its own right, but the comparison here is composition at equal length.
:::

:::{chem-mcq}
Drug A binds its receptor with Kd 2 nmol/L; drug B binds the same receptor with Kd 200 nmol/L. The tighter binder is:
- drug B, because its constant is larger || Kd measures the falling-apart direction, so larger means looser.
- both equally, at matching concentrations || At any shared concentration, A occupies far more of the receptors.
* drug A, because a small Kd means tight binding || Kd is the dissociation constant: the harder the complex is to pull apart, the smaller the number.
- neither can be judged without their structures || Kd already summarises the binding. Structures explain it, but are not needed to compare it.
:::

:::{chem-mcq}
One contact holding a ligand in its site is ionic: the ligand's protonated amine (pKa 9) against a protein COO⁻. In a compartment at pH 11, this contact:
- is unchanged, since the atoms are all still there || The atoms remain, but at pH 11 the amine has lost its proton, and an ionic contact needs both charges.
* is lost, because the amine deprotonates || Two units above the pKa, the amine is overwhelmingly neutral. No positive charge, no ionic contact.
- becomes stronger as protons are removed || Removing the proton removes the very charge that made the contact.
- reverses, the amine turning negative || An amine is neutral or positive. It has no negative form to offer.
:::

:::{chem-mcq}
The two enantiomers of a drug can differ a hundred-fold in receptor affinity because:
- their bonds differ in strength || Enantiomers share identical bonds and groups. Only the spatial arrangement differs.
- the tighter binder attaches covalently || Nearly all drug binding is non-covalent, for either enantiomer.
* only one lands all its contacts at once || Three-point contact: a handed site lets one enantiomer place every group on its matching patch, while the mirror form manages fewer.
- one is heavier than the other || Enantiomers have identical formulas and identical mass.
:::
