# Molecular shape and intermolecular forces

:::{chem-bridge} chapter 2
Molecules so far are lists of bonds, some of them sharing unevenly, δ+ here and δ− there. A list hides what matters next: a molecule has a shape, and the shape decides what its charges can do to the neighbours. Those forces between molecules, and the shapes that set them, are this chapter's subject.
:::

## Learning objectives

By the end of this chapter you can:

1. Predict the shapes of small molecules from their bonding and lone pairs.
2. Decide whether a molecule is polar from its bond polarities and its shape.
3. Describe a hydrogen bond: what forms it, roughly how strong it is, and where it appears.
4. Explain dispersion forces and why they grow with molecular size.
5. Use "like dissolves like" and the hydrophobic effect to predict what mixes with what.

## From electron pairs to shape

The electron pairs around an atom, bonding pairs and lone pairs alike, all carry negative charge, so they spread as far from each other as they can. Four pairs spread to the corners of a **tetrahedron**, four points with 109.5° between any two. What spreads is directions, not pairs: a double bond holds two pairs pointing the same way and counts as one direction. Four small molecules cover the shapes this book needs, and one thing separates them: how many of the directions around the central atom are lone pairs rather than bonds. Methane has none, ammonia one, water two, and carbon dioxide has only two directions to begin with.

Carbon in methane (CH₄) has four bonding pairs: four H corners, a perfect tetrahedron. Nitrogen in ammonia (NH₃) also has four pairs, but one is a **lone pair**, a pair not shared with any neighbour. The lone pair takes a corner but bonds to nothing, so the molecule you see is a three-legged pyramid. Oxygen in water has two bonding pairs and two lone pairs: two corners occupied by invisible electrons, and the visible molecule is **bent**. Carbon dioxide's carbon has no lone pairs and only two directions, its two double bonds, so they point opposite ways and the molecule is a straight line.

:::{figure} figures/molecular-shapes.svg
:alt: Four panels. Methane: carbon bonded to four hydrogens at 109.5 degrees, no lone pairs. Ammonia: nitrogen with three hydrogens and one shaded lone pair lobe, 107 degrees. Water: oxygen with two hydrogens and two lone pair lobes, 104.5 degrees. Carbon dioxide: two oxygens double bonded on opposite sides of carbon in a straight line at 180 degrees.
Swap bonding pairs for lone pairs and the visible shape changes: tetrahedron, pyramid, bent. Lone pairs push slightly harder than bonding pairs, so the angle tightens down the series. Carbon dioxide has only two directions to place, its two double bonds, and they sit as far apart as possible: a straight line.
:::

The four shapes, side by side:

| Molecule | Directions around the central atom | Of which lone pairs | Shape | Angle |
| --- | --- | --- | --- | --- |
| methane, CH₄ | 4 | 0 | tetrahedron | 109.5° |
| ammonia, NH₃ | 4 | 1 | pyramid | 107° |
| water, H₂O | 4 | 2 | bent | 104.5° |
| carbon dioxide, CO₂ | 2 | 0 | straight line | 180° |

Flat drawings distort these shapes. Rotate the real things:

:::{chem-mol3d} methane, a regular tetrahedron
:src: /structures/methane.sdf
:height: 260
:zoom: 1.6
:::

:::{chem-mol3d} water, bent at its oxygen
:src: /structures/water.sdf
:height: 220
:zoom: 1.8
:::

## Shape decides whether polar bonds add up

Each C=O bond in carbon dioxide is strongly polar, since oxygen pulls hard. But the two bonds point in exactly opposite directions, so the two pulls cancel, the way two people dragging a box opposite ways move nothing. CO₂ is a **nonpolar molecule** built from polar bonds.

Water's bent shape cannot cancel. Both O–H bonds pull towards oxygen from the same side, the two δ+ hydrogens face one way and the δ− oxygen the other, and the molecule as a whole is a dipole. A molecule is polar only if it passes both tests: polar bonds, *and* a shape that lets them add up.

## Attractions between molecules

A polar molecule has charged patches, and charged patches attract. Between molecules there are three kinds of attraction in this chapter, all far weaker than the bonds inside a molecule:

- the hydrogen bond, the attraction water is built on
- dispersion forces, the faint stickiness every molecule feels
- the hold of water's charged faces on an ion, met with salt in the bonding chapter.

The first two get a section each, and all three return when the question becomes what dissolves in what.

### The hydrogen bond

Put two water molecules near each other. One molecule's δ+ hydrogen is attracted to a lone pair on the other molecule's δ− oxygen. That attraction, a δ+ hydrogen on O or N directed at a lone pair on a neighbouring O or N, is a **hydrogen bond**.

:::{figure} figures/hbond-network.svg
:alt: Five bent water molecules. Dashed blue lines run from the delta-plus hydrogens of some molecules to the delta-minus oxygens of their neighbours, linking all five into a network.
Every water molecule can form hydrogen bonds in four directions: two through its hydrogens and two through its oxygen's lone pairs. Liquid water is this network, constantly breaking and re-forming.
:::

A hydrogen bond is roughly one-twentieth the strength of a covalent bond: weak enough to break and re-form constantly at body temperature, strong enough to add up in bulk. Boiling water means tearing every molecule out of the hydrogen-bond network, and that takes energy, 100 °C of it. Methane, a molecule of almost the same size and weight, has no δ+ hydrogens and no network to tear, so it boils at −162 °C, as soon as the faintest attractions give way. Nothing inside either molecule explains the 262-degree gap. The network between them is the whole difference.

Boiling is all that happens, though: the O–H bonds inside each molecule never break, and steam is still H₂O. Changes like boiling, melting and dissolving, which rearrange molecules without altering them, are **physical changes**.

### Dispersion forces

Molecules with no polar bonds still attract each other weakly. Electrons are always in motion, and at any instant a molecule's charge is slightly lopsided, so that flicker nudges the electrons of its neighbours, and the net effect is a faint, universal stickiness called **dispersion forces** (one of the van der Waals forces). They grow with size, since more electrons mean more flicker. Methane (1 carbon) is a gas, petrol molecules (about 8 carbons) are liquid, and candle wax (about 30) is solid. Nothing changes along that series but size, and with size, stickiness.

## Like dissolves like

Whether two substances mix comes down to whether their molecules can attract each other as well as they attract themselves.

Sugar vanishes into tea because glucose is studded with O–H groups, and water hydrogen-bonds to them as readily as to itself. Alcohol mixes with water for the same reason. Salt dissolves through water's charged faces, as the bonding chapter showed.

Cooking oil does not dissolve. An oil molecule is almost entirely C–H bonds: nonpolar, with nothing water can bond to. The summary rule is **like dissolves like**: polar dissolves polar and ions, nonpolar dissolves nonpolar.

The three attractions, side by side:

| Attraction | What forms it | Strength, against a covalent bond | Where you meet it |
| --- | --- | --- | --- |
| hydrogen bond | a δ+ hydrogen on O or N, pointed at a lone pair on a neighbouring O or N | about one-twentieth | water, sugar dissolving in tea, later proteins and DNA |
| ion held by a charged face | an ion sitting against water's δ− or δ+ side | about one-eighth | salt dissolving |
| dispersion forces | a momentary lopsidedness in any molecule's electrons, felt by its neighbours | about a hundredth per contact, adding up with size | oils, waxes, the packing of fat |

## The hydrophobic effect, and soap

Oil in water does something stronger than not dissolving: it gathers into droplets and stands apart. The pushing comes from the water, not the oil. Water molecules at an oil surface cannot hydrogen-bond into the oil, so the network rearranges to touch as little oil as possible, and the oil ends up squeezed into the smallest surface available. Nonpolar molecules forced together by excluded water is the **hydrophobic effect**: **hydrophobic** means water-fearing, and its opposite is **hydrophilic**.

A soap molecule satisfies both rules at once:

:::{figure} figures/soap-micelle.svg
:alt: Left: a single soap molecule drawn as an amber charged head with a zigzag hydrocarbon tail labelled as having no charges anywhere. Right: fourteen soap molecules arranged in a ring around a grease droplet, tails buried inward in the grease and heads facing outward into the water, forming a micelle.
A soap molecule has two ends: a charged, water-loving head and a nonpolar, water-fearing tail. Around grease, the tails bury inward and the heads face the water, and the parcel, a micelle, rinses away.
:::

A molecule with a hydrophilic end and a hydrophobic end is called **amphipathic**, the parcel it forms around grease is a **micelle**, and washing-up is the least of what such molecules do. Cell membranes are built from them: two back-to-back sheets, a **bilayer**, with the tails buried inward away from water and the charged heads facing out. Every cell in your body is wrapped in a wall whose interior is oil, and that interior decides which molecules can pass through.

## Where this leads

- **Membranes.** The bilayer is the hydrophobic effect holding your anatomy together at its smallest scale, and Part III builds receptors and channels into it.
- **Protein shape.** Proteins fold with hydrogen bonds and bury their nonpolar parts in hydrophobic cores, so these forces set the shapes of Part III.
- **Which drugs dissolve where.** "Like dissolves like", plus the acid–base chemistry of chapter 8, decides whether a medicine dissolves in gut fluid and crosses the oily membrane, the central trade-off of chapter 19.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
Water is bent rather than straight because:
- the two hydrogens attract each other and pull inwards || Both hydrogens are δ+, and like charges push apart.
* oxygen's lone pairs occupy two corners of the tetrahedron || Four electron pairs spread to four corners, and hydrogens take only two of them, so the visible molecule is bent.
- oxygen is heavier than hydrogen and sags in the middle || Atomic mass has no say in geometry. Electron-pair repulsion does.
- the two O–H bonds are of different lengths || The two bonds are identical. The bend comes from the lone pairs.
:::

:::{chem-mcq}
Both C=O bonds in carbon dioxide are strongly polar, yet the molecule is nonpolar, because:
* the two pulls point in opposite directions and cancel || Polarity is a tug in a direction, and equal tugs at 180° add to nothing.
- the bonds are double bonds, which cannot be polar || Bond order and bond polarity are separate things. Double bonds polarise like any other.
- carbon pulls the electrons back to the centre || Carbon is the weaker puller here, which is why each bond is polar in the first place.
- the molecule spins too fast to have a direction || All molecules tumble, and polar ones stay polar while doing it.
:::

:::{chem-mcq}
Glucose dissolves superbly in water. The best explanation is:
- its molecules are small enough to slip between water molecules || Methane is smaller still and barely dissolves. Joining water's network is what counts.
- it is sweet, and sweet substances are water-soluble || Taste is a biological response, not a chemical force.
* its many O–H groups hydrogen-bond with water || Water accepts the sugar into its network because the sugar can join the network.
- water breaks it down into carbon and water || Dissolving leaves the molecule intact, and sweet tea still contains glucose.
:::

:::{chem-mcq}
When water boils, what breaks?
- the O–H bonds inside each molecule || That would turn water into hydrogen and oxygen gas, a chemical decomposition rather than boiling. Each H₂O leaves intact.
- both kinds of bond at once || The covalent bonds are about twenty times stronger and untouched at 100 °C.
* the hydrogen bonds between molecules || Boiling is molecules escaping the network, and steam is still water.
- neither kind of bond || Heat speeds the molecules up, but escaping the liquid still means breaking the hydrogen bonds first.
:::

:::{chem-mcq}
Oil and water separate into layers because:
* water hydrogen-bonds to itself and squeezes the oil out || The push comes from water minimising contact with what it cannot bond to.
- oil and water molecules repel each other electrically || There is no repulsion, and oil and water even attract weakly through dispersion forces.
- oil is less dense, and density differences prevent mixing || Density decides which layer floats, not whether layers form. Alcohol is less dense too, and mixes freely.
- oil molecules bond covalently to each other into one sheet || Oil molecules stick by weak dispersion forces, and no new bonds form in a salad dressing.
:::
