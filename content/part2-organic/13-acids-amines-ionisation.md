# Carboxylic acids, amines, and ionisation

:::{chem-bridge} chapters 8 and 11
The functional groups supplied an acid and a base, with carboxyl donating a proton and amine collecting one, and the buffer chapter built the machinery that says when: pH against pKa. Put together, they decide what charge a molecule carries at the body's pH of 7.4, and that charge is the subject of this chapter.
:::

## Learning objectives

By the end of this chapter you can:

1. Attach typical p*K*{sub}`a` values to the ionisable groups: carboxyl around 2–5, amines around 8–11.
2. Work out a molecule's charge at any pH by comparing pH with each group's p*K*{sub}`a`.
3. Explain the zwitterion, and why every amino acid is doubly charged at body pH.
4. Connect charge to membrane crossing, and predict which form of a drug is absorbed.

## The groups get numbers

Vinegar, lactic acid and bicarbonate arrived one at a time. "Same group, same behaviour" turns those single measurements into a rule: every carboxyl is an acid of roughly the same strength, with a p*K*{sub}`a` between about 2 and 5. Acetic acid sits at 4.76, lactic at 3.9, aspirin's carboxyl at 3.5, alanine's at 2.3. Wherever it appears, a carboxyl below its p*K*{sub}`a` is protonated and neutral, and above it deprotonated and negative: COO⁻.

Amines follow the same rule from the other side. The usual convention covers them: the p*K*{sub}`a` quoted for a base is that of its protonated form, and for amines it falls around 8 to 11: ammonia 9.2, adrenaline's amine 8.7, alanine's 9.7. Below that p*K*{sub}`a`, protons are abundant and the amine is protonated, carrying a positive charge: NH₃⁺. Above it, the amine is neutral.

| Group | Typical p*K*{sub}`a` | At blood pH 7.4 |
| --- | --- | --- |
| carboxyl | 2–5 | deprotonated, so negative: COO⁻ |
| amine | 8–11 (of the protonated form) | protonated, so positive: NH₃⁺ |

:::{figure} figures/charge-map.svg
:alt: Two horizontal colour bands across the pH scale from 0 to 14. The carboxyl band changes from neutral COOH, grey, to negative COO minus, blue, around pKa 4. The amine band changes from positive NH3 plus, amber, to neutral NH2, grey, around pKa 9. A dashed vertical line marks blood pH 7.4, which falls in the blue region of the carboxyl band and the amber region of the amine band.
Charge against pH for the two ionisable groups. Blood pH falls between the two p*K*{sub}`a` regions, so at 7.4 carboxyls are negative and amines are positive.
:::

Blood pH sits in the gap between the two ranges, and the placement decides everything: **at pH 7.4, carboxyls have already donated their protons and sit negative, while amines have collected theirs and sit positive.** Nearly every aspirin molecule in your blood is negative and nearly every adrenaline molecule positive. Chemists say the acid has *dissociated* and pharmacologists that the drug is *ionised*, two words for the one event, a molecule gaining a charge by losing or taking a proton. Neither is ever drawn that way, and the neutral structures on paper describe minority forms.

The explorer below is the same two-pool picture you used for vinegar, now loaded with aspirin. Its carboxyl p*K*{sub}`a` is 3.5, so slide up to 7.4 and watch how little neutral aspirin remains:

:::{chem-ionisation} aspirin
:pka: 3.5
:kind: acid
:::

The same explorer, for adrenaline's amine, a base:

:::{chem-ionisation} adrenaline
:pka: 8.7
:kind: base
:::

::::{note} Worked example: how charged is "nearly all"?
**Aspirin's carboxyl has p*K*{sub}`a` 3.5. What fraction is ionised in blood at pH 7.4?**

Henderson–Hasselbalch, rearranged as before: the ratio of deprotonated to protonated is $10^{7.4-3.5} = 10^{3.9} \approx 8000$. For every neutral aspirin molecule in blood, about eight thousand carry a negative charge.

For adrenaline the direction flips, because the ionised form of a base is the *protonated* one: at pH 7.4, with p*K*{sub}`a` 8.7, the ratio of protonated to neutral is $10^{8.7-7.4} = 10^{1.3} \approx 20$. About 95 in every 100 adrenaline molecules are positively charged.

Using $10^{\mathrm{pH}-\mathrm{p}K_\mathrm{a}}$ for both is the tempting slip: it concludes that adrenaline, like aspirin, is mostly deprotonated. It is, but for a base "deprotonated" is the *neutral* form, so the exponent answers a different question. Decide first which form carries the charge, then compute.
::::

## Two groups at once: the zwitterion

Alanine, the amino acid from the enantiomer viewer, has both groups, carboxyl at p*K*{sub}`a` 2.3 and amine at 9.7, and at pH 7.4 both sit in their charged forms. The result is a **zwitterion** (from the German for "hybrid"): a molecule carrying a full negative and a full positive charge at once, net zero.

:::{figure} figures/alanine-forms.svg
:alt: Alanine drawn three times. In strong acid both groups are protonated: COOH neutral and NH3 plus positive, net charge plus one. At body pH it is a zwitterion: COO minus and NH3 plus, net zero. In strong alkali both groups are deprotonated: COO minus and NH2 neutral, net minus one.
Alanine across the pH scale. At every pH the body uses, the middle form dominates: both groups charged, net zero.
:::

The three drawings are populations, and pH slides the balance between them. Drag it yourself. Each group changes state around its own p*K*{sub}`a`, and the net charge passes through zero in the long stretch between the two:

:::{chem-zwitterion} alanine
:acid: 2.3
:base: 9.7
:::

Two p*K*{sub}`a` values also mean an amino acid is a buffer twice over. Titrate the fully protonated form with base and the curve flattens twice, around pH 2.3 while the carboxyls hand over their protons and again around 9.7 for the amines, with a steep, unbuffered climb between the two:

:::{chem-titration} alanine
:pka: 2.3
:pka2: 9.7
:::

At pH 7.4 alanine sits on that steep middle stretch, with nothing left to buffer: both groups are far from their p*K*{sub}`a`. The buffering the body actually relies on at blood pH comes from pairs whose p*K*{sub}`a` sits nearby, bicarbonate and phosphate.

A zwitterion is neutral only in arithmetic: chemically it behaves like a salt. Amino acids bear this out, and glycine is a crystalline solid that dissolves freely in water and melts above 200 °C, nothing like the small oily molecules its size would suggest. Every free amino acid in your body is a zwitterion, and the +/− pair returns later as the charge pattern on protein surfaces.

## Charge decides what crosses

A cell membrane's interior is oil, the bilayer's buried tails, so charged molecules cannot cross it. Which molecules are charged is now arithmetic, and that combination decides a good part of pharmacology.

Aspirin swallowed into stomach acid at pH 1.5 sits two units *below* its p*K*{sub}`a`, so it is neutral and crosses the stomach lining readily. The same molecule in blood at pH 7.4 is four units *above* it: charged, and effectively held where it is. Alanine's zwitterion crosses no membrane unassisted, and cells import amino acids through dedicated protein channels instead.

## Where this leads

- **Charged protein surfaces.** The amino acid side chains of chapter 16 include extra carboxyls and amines, and their +/− pattern at pH 7.4 shapes how every protein folds and what it binds.
- **Absorption arithmetic.** Chapter 19 turns this chapter's ratios into the movements of a medicine: where it is absorbed, whether it enters the brain, how it is excreted.
- **Formulation.** An amine drug is usually sold as its protonated salt, the "hydrochloride" on the box, because the charged form is stable and dissolves cleanly. Sodium salts and "enteric-coated" answer the same charge arithmetic.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
Aspirin's carboxyl has pKa 3.5. In blood at pH 7.4, aspirin is mostly:
* deprotonated, carrying a negative charge || Almost four units above the pKa means about 8000 charged molecules for every neutral one.
- protonated and neutral || That is the picture below the pKa, in stomach acid rather than blood.
- an even mixture of both forms || The even split happens only at pH = pKa, which blood is far above.
- carrying a positive charge instead || A carboxyl can lose a proton or keep it, and it has no way to become positive.
:::

:::{chem-mcq}
Adrenaline's amine has pKa 8.7. At blood pH, most adrenaline molecules are:
- deprotonated and negative || An amine gains or lacks a proton, and neither state is negative.
* protonated, carrying a positive charge || Blood pH is 1.3 units below the pKa, so the protonated form outnumbers the neutral one about 20 to 1.
- neutral, since adrenaline is not an acid || Bases ionise too, by collecting protons rather than donating them.
- unable to ionise at any pH || The amine's lone pair takes a proton readily, and only the amide lacks that option.
:::

:::{chem-mcq}
At pH 7.4, the amino acid alanine carries:
- no charges on either of its groups || Both groups are far past their pKa values at 7.4, each fully in its charged form.
- a single negative charge || That counts the carboxyl and forgets the protonated amine.
- a single positive charge || That counts the amine and forgets the deprotonated carboxyl.
* one negative and one positive charge, net zero || The zwitterion: the carboxyl (pKa 2.3) has donated and the amine (pKa 9.7) has collected, so both are charged and they cancel.
:::

:::{chem-mcq}
Glycine, a molecule of just ten atoms, is a water-soluble crystalline solid melting above 200 °C because it:
- forms unusually strong covalent bonds || Its bonds are ordinary, and the difference lies between molecules rather than within them.
* exists as a zwitterion, effectively an ionic salt || Full + and − charges hold neighbouring molecules the way an ionic lattice does, and water pries them apart as it does any salt's.
- is a chain of many glycines joined together || Free glycine is a single small molecule, and no joining is involved.
- contains no carbon in its structure || It is an organic molecule, and its carbon count has no bearing on the melting point.
:::

:::{chem-mcq}
Aspirin is absorbed across the stomach lining (pH about 1.5) more readily than many drugs because there it is:
* below its pKa, so neutral and able to cross || In acid the carboxyl keeps its proton, and the uncharged form slips through the membrane's oily interior.
- above its pKa, so charged and held back || Stomach pH is two units below aspirin's pKa, and the charged form dominates in blood rather than the stomach.
- dissolved faster by stomach acid || Dissolving happens either way, and the crossing of the membrane is what charge controls.
- pumped across by dedicated channels || Channels are how zwitterions like amino acids get in, and aspirin's neutral form needs no help.
:::
