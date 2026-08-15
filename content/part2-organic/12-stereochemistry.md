# Isomerism and stereochemistry

:::{chem-bridge} chapter 11
A molecule reads as a skeleton plus its groups. But two molecules can share a formula — even share every group — and still be different substances. The ways that happens, down to the subtlest — two molecules different only as a left hand differs from a right — are the subject of this chapter.
:::

## Learning objectives

By the end of this chapter you can:

1. Distinguish structural isomers, cis/trans isomers, and enantiomers, and say what each pair shares.
2. Spot a chiral centre: a carbon with four different attachments.
3. Read wedge-and-dash drawings, and read D/L and R/S as naming labels for enantiomers.
4. Explain why enzymes and receptors treat enantiomers as different molecules.

## Structural isomers

**Isomers** are molecules that share a molecular formula. The loosest kind, **structural isomers**, share nothing else: the same atoms connected in different orders.

:::{figure} figures/formula-twins.svg
:alt: Two skeletal structures, both with the formula C2H6O: ethanol, drawn as a two-carbon chain ending in OH, and dimethyl ether, drawn as two carbons joined through an oxygen.
The formula C₂H₆O drawn both ways: ethanol with a hydroxyl, dimethyl ether with an ether link. A formula alone does not name a molecule.
:::

C₂H₆O is both ethanol and dimethyl ether — a drink and a gas — because the oxygen can sit at the end of the chain or in the middle of it. Different connections make different groups, and different groups mean different chemistry. Structural isomers are different substances in every ordinary sense; only the formula ties them together.

## Cis and trans

The double bond's rigidity, met with the fats, has a second consequence: a bond that cannot rotate can trap two arrangements of the same connections. When the chain continues on the same side of a C=C, the arrangement is called **cis**; on opposite sides, **trans**. Nothing can interconvert them short of breaking the double bond.

:::{figure} figures/cis-trans-fats.svg
:alt: Two eighteen-carbon fatty acid structures. Oleic acid has a cis double bond and bends sharply at it. Elaidic acid has a trans double bond and runs nearly straight despite having the same connections.
The same eighteen-carbon acid, cis and trans. The cis form is the kinked chain of every cooking oil; the trans form packs nearly as well as a saturated chain.
:::

The kink in every cooking-oil chain is the cis form. Industrial partial hydrogenation, used for a century to harden vegetable oil into margarine, converts some cis bonds to trans — and the **trans fat** chains, nearly straight, pack like saturated ones. They also raise the risk of heart disease enough that they are now banned or restricted in much of the world, Singapore included. A single geometric label on a single bond ends up printed on the nutrition panel.

## Chirality

Spearmint leaves and caraway seeds owe their smells to the same molecule, carvone. The two plants build mirror-image copies of it, and your nose tells the copies apart instantly — yet nothing in any formula distinguishes them. The difference is of a third, subtler kind.

Your two hands have the same parts, connected the same way, and no rotation will ever turn one into the other. Objects like that are **chiral**: different from their mirror image.

A carbon becomes a **chiral centre** when its four attachments are all different. Swap any two and you get the mirror arrangement; with four different neighbours, no rotation can undo the swap. The two resulting molecules are **enantiomers**: a mirror-image pair with the same formula, the same connections, the same groups — and no way to superimpose one on the other.

::::{note} Worked example: finding the chiral centre
**Lactic acid, CH₃–CH(OH)–COOH, appeared in a chapter 10 worked example. Which of its three carbons is a chiral centre?**

Check each carbon's attachments. The CH₃ carbon holds three identical hydrogens — not chiral. The COOH carbon has only three different neighbours, since the doubled bond goes to one oxygen — not chiral. The middle carbon holds four different attachments: an H, an OH, a CH₃ and a COOH. That is the chiral centre, and lactic acid therefore exists as two enantiomers.

The slip is stopping at "four bonds" — every carbon has four bonds. Chirality needs four *different* attachments, so compare the neighbours, not the count.
::::

Paper needs a convention to show handedness. In **wedge-and-dash** drawing, a solid wedge is a bond pointing out of the page towards you, and a dashed bond points back behind it:

:::{figure} figures/alanine-mirror.svg
:alt: L-alanine and D-alanine drawn with wedge and dash bonds. The two drawings are identical except that the wedge and dash are exchanged, showing the amino group in front of the page in one and behind it in the other.
The amino acid alanine, twice. The drawings differ only in the wedge: the two molecules differ only in handedness.
:::

A flat drawing can only assert the difference; rotating the real shapes shows it. The viewer below holds both alanines. Look at each one alone, rotating about its chiral centre — then superimpose them. The superimposed view is the best match possible: three of the four groups lie together, and the last pair, highlighted, points opposite ways.

:::{chem-superpose} L-alanine|D-alanine
:src: /structures/alanine-pair.sdf
:center: 1
:hl: 9
:zoom: 1.4
:::

However the pair is turned, that highlighted mismatch survives. It cannot be rotated away — that is what chirality means.

The three kinds of isomer, side by side:

| Kind | What is shared | What differs | Example |
| --- | --- | --- | --- |
| structural isomers | the formula | the connections — different groups, different chemistry | ethanol and dimethyl ether |
| cis and trans | formula and connections | which side of a locked C=C the chain continues on | the kinked and straight C18 acids |
| enantiomers | formula, connections and groups | handedness only | the two alanines |

## Naming the two hands

Two labelling systems mark which enantiomer is which. Chemists use **R** and **S**; biology mostly keeps an older pair, **D** and **L**. The assignment rules won't be needed in this book — the labels only ever need reading. They are arbitrary in the way street names are: what matters is that they are fixed, and that biology's choices are absolute. The amino acids your ribosomes use are all L, and the sugars of your metabolism are all D. Your proteins are built from one hand only, and everything downstream follows from that.

## One-handed biology

How does an enzyme "see" handedness? By touch, at several places at once. An enzyme's surface holds a fixed arrangement of **contact points** — a patch that attracts a COO⁻ here, one that holds an NH₃⁺ there, a nook that fits a CH₃ beside them — and a molecule binds by landing its groups on their matching points simultaneously.

:::{figure} figures/three-point.svg
:alt: Two panels. In each, an enzyme surface carries three coloured sites: one that binds COO minus, one that binds NH3 plus, one that holds CH3. Above the surface floats alanine, drawn as a central carbon with three groups facing the surface and one pointing away. Left panel, L-alanine: each group sits over its matching site, with three dashed contact lines. Right panel, D-alanine in its best orientation: the COO minus and NH3 plus land on their sites, but the third site is faced by the H, marked with a cross, while the CH3 points away from the surface.
Three-point contact. L-alanine lands all three groups on their sites at once. Turn D-alanine however you like: at best two groups reach their sites, and the third site faces the wrong group.
:::

Three simultaneous contacts are what make the surface handed. One or two contact points cannot tell left from right — the mirror form could always rotate to satisfy them — but with three, only one enantiomer can complete the set. Enzymes and receptors make at least that many contacts with anything they bind, so they treat enantiomers as different molecules. The carvone pair smells different for the same reason: the receptors in your nose are chiral surfaces, and the two mirror forms make different contacts.

It is also why pharmacology cares. Half of all drugs are chiral, and the two forms can behave as differently as two unrelated compounds: one binds the target, the other may do nothing — or something else entirely.

## Where this leads

- **Biology's raw materials are single-handed.** L-amino acids and D-sugars are fixed choices, and the structures of chapter 16 inherit them everywhere.
- **Enantiomers are separate drugs.** Thalidomide, sold in the 1950s for morning sickness, caused severe birth defects attributed to differing biology of its two enantiomers — the episode that rebuilt drug regulation. Regulators now treat a mirror-image pair as distinct compounds; chapter 18 looks at single-enantiomer medicines.
- **Molecular recognition.** Chapter 17's receptor binding is intermolecular forces plus handedness.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
Ethanol and dimethyl ether share the formula C₂H₆O. They are:
* structural isomers — the same atoms connected in different orders || The oxygen sits at the end of one skeleton and inside the other, making different groups and different chemistry.
- enantiomers — mirror images of each other || Enantiomers share their connections; these two differ in which atom bonds to which.
- cis and trans forms of one molecule || Cis and trans need a locked double bond with the same connections; these differ in the connections themselves.
- the same substance drawn two ways || A drink and a gas are not one substance; the formula hides a real difference.
:::

:::{chem-mcq}
Cis and trans isomers exist only where a molecule has:
* a bond that cannot rotate, such as C=C || Free rotation would interconvert the two arrangements instantly; the locked bond is what traps them.
- a chiral centre somewhere in the molecule || A chiral centre makes enantiomers, not cis/trans pairs.
- an oxygen atom somewhere in the skeleton || Geometry, not any particular element, is what cis and trans describe.
- more than ten carbons in its longest chain || Size is irrelevant — 2-butene, four carbons, has a cis and a trans form.
:::

:::{chem-mcq}
In adrenaline, one carbon is bonded to an H, an OH, a benzene ring, and a CH₂ chain. That carbon is:
* a chiral centre — its four attachments are all different || Swapping any two makes the unmatchable mirror arrangement, so adrenaline exists as two enantiomers.
- not chiral, because two of the attachments contain carbon || What counts is whether the attachments differ as wholes; a ring and a chain are different neighbours.
- not chiral, because it has only four bonds || Every carbon has four bonds. Chirality asks whether the four attachments differ.
- chiral only when the molecule is dissolved || Handedness is built into the structure; no solvent adds or removes it.
:::

:::{chem-mcq}
Enzymes can tell the two enantiomers of a molecule apart because enzymes:
* touch a molecule at three or more points at once || Only one enantiomer can land all its groups on their matching contact points; the mirror form manages two at best.
- are much larger than the molecules they bind || Size does not create handedness; a large surface without arranged contact points would accept both forms.
- recognise molecular formulas rather than shapes || Enantiomers share a formula exactly; formulas cannot tell them apart.
- bind only the charged groups of a molecule || Charge is shared identically by both enantiomers; one contact point alone offers no distinction.
:::

:::{chem-mcq}
Two enantiomers of a drug molecule always share:
* their formula, their connections, and their groups || Everything listable is identical. The difference appears only against another handed object, such as a receptor.
- nothing — they are unrelated compounds || They are as related as two molecules can be without being identical.
- their effects in the chiral body || The body is chiral, so effects are where the two can differ most.
- their arrangement of atoms in space || The spatial arrangement is the one thing they do not share.
:::
