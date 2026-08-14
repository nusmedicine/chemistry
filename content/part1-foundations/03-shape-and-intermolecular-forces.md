# Molecular shape and intermolecular forces

Water boils at 100 °C. Methane, a molecule of almost the same size and weight, boils at −162 °C. Nothing inside either molecule explains a gap of 262 degrees — the explanation sits *between* the molecules, in forces that depend on two things this chapter builds: what shape a molecule has, and whether that shape leaves its charges showing.

Chapter 2 built molecules bond by bond, and showed that many bonds share their electrons unevenly, leaving partial charges δ+ and δ− on the atoms. This chapter puts those bonds into three dimensions, where a molecule's shape decides whether the partial charges show.

## Learning objectives

By the end of this chapter you can:

1. Predict the shapes of small molecules from their bonding and lone pairs.
2. Decide whether a molecule is polar from its bond polarities and its shape.
3. Describe a hydrogen bond — what forms it, roughly how strong it is, and where it appears.
4. Explain dispersion forces and why they grow with molecular size.
5. Use "like dissolves like" and the hydrophobic effect to predict what mixes with what.

## Electron pairs repel, and that sets the shape

The electron pairs around an atom — bonding pairs and lone pairs alike — all carry negative charge, so they spread as far from each other as they can. Four pairs spread to the corners of a **tetrahedron**, a pyramid of four points with 109.5° between any two.

Carbon in methane (CH₄) has four bonding pairs: four H corners, a perfect tetrahedron. Nitrogen in ammonia (NH₃) also has four pairs, but one is a **lone pair** — the pair nitrogen keeps for itself, drawn in chapter 2's sharing diagram. The lone pair takes a corner but bonds to nothing, so the molecule you see is a three-legged pyramid. Oxygen in water has two bonding pairs and two lone pairs: two corners occupied by invisible electrons, and the visible molecule is **bent**.

:::{figure} figures/molecular-shapes.svg
:alt: Four panels. Methane: carbon bonded to four hydrogens at 109.5 degrees, no lone pairs. Ammonia: nitrogen with three hydrogens and one shaded lone pair lobe, 107 degrees. Water: oxygen with two hydrogens and two lone pair lobes, 104.5 degrees. Carbon dioxide: two oxygens double bonded on opposite sides of carbon in a straight line at 180 degrees.
Swap bonding pairs for lone pairs and the visible shape changes: tetrahedron, pyramid, bent. Lone pairs push slightly harder than bonding pairs, so the angle tightens down the series. Carbon dioxide has no lone pairs on carbon, and its two double bonds sit as far apart as possible: a straight line.
:::

Water is bent — as chapter 2 stated without explanation — because two of oxygen's four electron pairs are lone pairs. Flat drawings distort these shapes — rotate the real things:

:::{chem-mol3d} methane — a regular tetrahedron
:src: /structures/methane.sdf
:height: 260
:zoom: 1.6
:::

:::{chem-mol3d} water — bent
:src: /structures/water.sdf
:height: 220
:zoom: 1.8
:::

## Shape decides whether polar bonds add up

Each C=O bond in carbon dioxide is strongly polar — oxygen pulls hard. But the two bonds point in exactly opposite directions, so the two pulls cancel, the way two people dragging a box opposite ways move nothing. CO₂ is a **nonpolar molecule** built from polar bonds.

Water's bent shape refuses to cancel. Both O–H bonds pull towards oxygen from the same side, the two δ+ hydrogens face one way and the δ− oxygen the other, and the molecule as a whole is a dipole. A molecule is polar only if it passes both tests: polar bonds, *and* a shape that lets them add up.

## The hydrogen bond

Put two water molecules near each other. One molecule's δ+ hydrogen is attracted to a lone pair on the other molecule's δ− oxygen. That attraction — a δ+ hydrogen on O or N, reaching for a lone pair on a neighbouring O or N — is a **hydrogen bond**.

:::{figure} figures/hbond-network.svg
:alt: Five bent water molecules. Dashed blue lines run from the delta-plus hydrogens of some molecules to the delta-minus oxygens of their neighbours, linking all five into a network.
Every water molecule can form hydrogen bonds in four directions — two through its hydrogens, two through its oxygen's lone pairs. Liquid water is this network, constantly breaking and re-forming.
:::

A hydrogen bond is roughly one-twentieth the strength of a covalent bond — weak enough to break and re-form constantly at body temperature, strong enough to add up in bulk. Boiling water means tearing every molecule out of the hydrogen-bond network, and that costs energy: 100 °C of it. Methane has no O–H or N–H, no δ+ hydrogens, no network to tear, and it boils at −162 °C, as soon as the faintest attractions give way. That is the whole 262-degree gap. And boiling is all that happens: the O–H bonds inside each water molecule never break. Steam is still H₂O.

## Dispersion forces: everyone attracts everyone, a little

Molecules with no polar bonds still attract each other weakly. Electrons are always in motion, and at any instant a molecule's charge is slightly lopsided; that flicker nudges the electrons of its neighbours, and the net effect is a faint, universal stickiness called **dispersion forces** (one of the van der Waals forces). They grow with size — more electrons, more flicker. Methane (1 carbon) is a gas; petrol molecules (about 8 carbons) are liquid; candle wax (about 30) is solid. Same family, same chemistry, more stickiness.

## Like dissolves like

Whether two substances mix comes down to whether their molecules can attract each other as well as they attract themselves.

Sugar vanishes into tea because glucose is studded with O–H groups: water hydrogen-bonds to them as happily as to itself. Salt dissolves because water's charged faces grip ions, as chapter 2 described. Alcohol mixes with water for the same O–H reason.

Cooking oil refuses. An oil molecule is almost entirely C–H bonds — nonpolar, chargeless, nothing for water to grip. The rule that summarises all of this: **like dissolves like**. Polar dissolves polar and ions; nonpolar dissolves nonpolar.

## The hydrophobic effect, and soap

Oil in water does something stronger than not dissolving: it gathers itself into droplets and stands apart. The pushing comes from the water, not the oil. Water molecules at an oil surface cannot hydrogen-bond into the oil, so the network arranges itself to touch as little oil as possible — herding the oil together into the smallest surface it can manage. Nonpolar molecules being squeezed together by excluded water is the **hydrophobic effect** ("water-fearing"; its opposite is **hydrophilic**).

Soap works by cheating both sides:

:::{figure} figures/soap-micelle.svg
:alt: Left: a single soap molecule drawn as an amber charged head with a zigzag hydrocarbon tail labelled as having no charges anywhere. Right: fourteen soap molecules arranged in a ring around a grease droplet, tails buried inward in the grease and heads facing outward into the water, forming a micelle.
A soap molecule has two agendas: a charged, water-loving head and a nonpolar, water-fearing tail. Around grease, the tails bury themselves and the heads face the water — the parcel, a micelle, rinses away.
:::

A molecule with a hydrophilic end and a hydrophobic end is called **amphipathic**, and the trick is bigger than washing-up. Cell membranes are built from amphipathic molecules running the same manoeuvre — Part III opens that door.

## Why this matters for medicine

Three previews of later chapters:

- **Membranes.** Every cell is wrapped in a double layer of amphipathic molecules, tails inward — the hydrophobic effect holding your anatomy together at the smallest scale.
- **Protein shape.** Proteins fold with hydrogen bonds and bury their nonpolar parts in hydrophobic cores; the forces of this chapter set the shapes of Part III.
- **Which drugs dissolve where.** "Like dissolves like" plus chapter 7's ionisation decides whether a medicine dissolves in gut fluid and crosses a fatty membrane — chapter 18's central trade-off.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
Water is bent rather than straight because:
* oxygen's two lone pairs occupy two corners of the tetrahedron || Four electron pairs spread to four corners; hydrogens take only two of them, so the visible molecule is bent.
- the two hydrogens attract each other and pull inwards || Both hydrogens are δ+; like charges push apart, not together.
- oxygen is heavier than hydrogen and sags in the middle || Atomic mass has no say in geometry; electron-pair repulsion does.
- the O–H bonds are different lengths || The two bonds are identical; the bend comes from the invisible pairs, not the visible ones.
:::

:::{chem-mcq}
Both C=O bonds in carbon dioxide are strongly polar, yet the molecule is nonpolar, because:
* the two pulls point in opposite directions and cancel || Polarity is a tug in a direction; equal tugs at 180° add to nothing.
- the bonds are double bonds, which cannot be polar || Bond order and bond polarity are separate; double bonds polarise like any other.
- carbon pulls the electrons back to the centre || Carbon is the weaker puller here — that is exactly why each bond is polar.
- the molecule spins too fast to have a direction || All molecules tumble; polar ones stay polar while doing it.
:::

:::{chem-mcq}
Glucose dissolves superbly in water. The best explanation is:
* its many O–H groups hydrogen-bond with water || Water accepts the sugar into its network because the sugar can join the network.
- glucose molecules are small enough to slip between water molecules || Size is not the test — methane is smaller and barely dissolves at all.
- glucose is sweet, and sweet substances are water-soluble || Taste is a biological response, not a chemical force.
- water breaks glucose into carbon and water || Dissolving leaves the molecule intact; sweet tea still contains glucose.
:::

:::{chem-mcq}
When water boils, what breaks?
* the hydrogen bonds between molecules — each H₂O leaves intact || Boiling is molecules escaping the network; steam is still water.
- the O–H bonds inside each molecule || That would turn water into hydrogen and oxygen gas — a chemical decomposition, not boiling.
- both kinds of bond at once || The covalent bonds are about twenty times stronger and untouched at 100 °C.
- neither — heat just speeds the molecules up || Speeding up is most of it, but escaping the liquid still means paying the hydrogen-bond cost.
:::

:::{chem-mcq}
Oil and water separate into layers because:
* water hydrogen-bonds to itself and squeezes the oil out || The oil is herded, not repelled — water minimises contact with what it cannot bond to.
- oil and water molecules repel each other electrically || There is no repulsion; oil and water even attract weakly through dispersion forces.
- oil is less dense, and density differences prevent mixing || Density decides which layer floats, not whether layers form — alcohol is less dense too, and mixes freely.
- oil molecules bond covalently to each other into one sheet || Oil molecules stick by weak dispersion forces; no new bonds form in a salad dressing.
:::
