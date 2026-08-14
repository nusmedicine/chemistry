# Carboxylic acids, amines, and ionisation

Chapter 11 named the acid and base groups — carboxyl gives up a proton, amine takes one — and chapter 7 built the machinery that says when: pH against p*K*{sub}`a`. This chapter puts the two together and asks one question of every molecule: what charge does it carry at the body's pH of 7.4?

At this moment, nearly every aspirin molecule in your blood carries a negative charge, and nearly every adrenaline molecule a positive one. Neither is drawn that way anywhere — structures are drawn in their neutral forms, and the neutral form is usually not the one that lives in you.

## Learning objectives

By the end of this chapter you can:

1. Attach typical p*K*{sub}`a` values to the ionisable groups: carboxyl around 2–5, amines around 8–11.
2. Work out a molecule's charge at any pH by comparing pH with each group's p*K*{sub}`a`.
3. Explain the zwitterion, and why every amino acid is doubly charged at body pH.
4. Connect charge to membrane crossing, and predict which form of a drug is absorbed.

## The groups get numbers

Chapter 7 measured acids one at a time — vinegar, lactic acid, bicarbonate. Chapter 11's "same group, same behaviour" turns those single measurements into a rule: every carboxyl is an acid of roughly the same strength, with a p*K*{sub}`a` between about 2 and 5. Acetic acid sits at 4.76, lactic at 3.9, aspirin's carboxyl at 3.5, alanine's at 2.3. Wherever it appears, a carboxyl below its p*K*{sub}`a` holds its proton and is neutral; above, it has let go and carries a negative charge: COO⁻.

Amines run the same way from the other side. Chapter 7's convention covers them: the p*K*{sub}`a` quoted for a base is that of its protonated form, and for amines it falls around 8 to 11 — ammonia 9.2, adrenaline's amine 8.7, alanine's 9.7. Below that p*K*{sub}`a`, protons are abundant and the amine holds one, carrying a positive charge: NH₃⁺. Above it, the amine is neutral.

:::{figure} figures/charge-map.svg
:alt: Two horizontal colour bands across the pH scale from 0 to 14. The carboxyl band changes from neutral COOH, grey, to negative COO minus, blue, around pKa 4. The amine band changes from positive NH3 plus, amber, to neutral NH2, grey, around pKa 9. A dashed vertical line marks blood pH 7.4, which falls in the blue region of the carboxyl band and the amber region of the amine band.
Charge against pH for the two ionisable groups. Blood pH falls between the two p*K*{sub}`a` regions — so at 7.4, carboxyls are negative and amines are positive.
:::

Blood pH sits in the gap between the two ranges, and that placement is the chapter's central fact: **at pH 7.4, acids have already let go and bases have already grabbed on.** Carboxyls are negative, amines are positive, and the neutral drawings on paper describe molecules that barely exist in you.

The explorer below is chapter 7's two-pool picture loaded with aspirin. Its carboxyl p*K*{sub}`a` is 3.5 — slide up to 7.4 and watch how little neutral aspirin remains:

:::{chem-ionisation} aspirin
:pka: 3.5
:kind: acid
:::

And the same explorer for adrenaline's amine, a base:

:::{chem-ionisation} adrenaline
:pka: 8.7
:kind: base
:::

::::{note} Worked example: how charged is "nearly all"?
**Aspirin's carboxyl has p*K*{sub}`a` 3.5. What fraction is ionised in blood at pH 7.4?**

Henderson–Hasselbalch, rearranged as in chapter 7: the ratio of deprotonated to protonated is $10^{7.4-3.5} = 10^{3.9} \approx 8000$. For every neutral aspirin molecule in blood, about eight thousand carry a negative charge.

For adrenaline the direction flips, because the ionised form of a base is the *protonated* one: at pH 7.4, with p*K*{sub}`a` 8.7, the ratio of protonated to neutral is $10^{8.7-7.4} = 10^{1.3} \approx 20$. About 95 in every 100 adrenaline molecules are positively charged.

A common error is using $10^{\mathrm{pH}-\mathrm{p}K_\mathrm{a}}$ for both and concluding that adrenaline, like aspirin, is mostly deprotonated. It is — but for a base, "deprotonated" is the *neutral* form, so the exponent answers a different question. Decide first which form carries the charge, then compute.
::::

One practical consequence sits on medicine boxes everywhere. An amine drug is usually sold as its protonated salt — the "hydrochloride" in names like phenylephrine hydrochloride — because the charged form is stable and dissolves cleanly. The label is announcing the chemistry of this chapter.

## Two groups at once: the zwitterion

Chapter 12's alanine carries both groups — carboxyl at p*K*{sub}`a` 2.3, amine at 9.7 — and at pH 7.4 both have taken their charged forms. The result is a **zwitterion** (from the German for "hybrid"): a molecule carrying a full negative and a full positive charge at once, net zero.

:::{figure} figures/alanine-forms.svg
:alt: Alanine drawn three times. In strong acid both groups are protonated: COOH neutral and NH3 plus positive, net charge plus one. At body pH it is a zwitterion: COO minus and NH3 plus, net zero. In strong alkali both groups are deprotonated: COO minus and NH2 neutral, net minus one.
Alanine across the pH scale. At every pH the body uses, the middle form dominates: both groups charged, net zero.
:::

A zwitterion is neutral only in arithmetic. Chemically it behaves like a salt — and amino acids behave accordingly: glycine is a crystalline solid that dissolves freely in water and melts above 200 °C, nothing like the small oily molecules its size would suggest. Every free amino acid in your body is a zwitterion, and the +/− pair returns in chapter 16 as the charge pattern on protein surfaces.

## Charge decides what crosses

Chapter 3 made cell membranes oily on the inside, and chapter 7 noted the consequence: charged molecules cannot cross them. This chapter supplies the arithmetic of who is charged, and the combination runs a good part of pharmacology.

Aspirin swallowed into stomach acid at pH 1.5 sits two units *below* its p*K*{sub}`a`: neutral, membrane-ready, absorbed. The same molecule in blood at pH 7.4 is four units *above* it: charged, and effectively held where it is. Adrenaline is charged at every pH the gut offers — part of the reason it is given by injection, never swallowed. And alanine's zwitterion crosses no membrane unassisted; cells import amino acids through dedicated protein channels instead. Chapter 18 builds absorption and distribution on exactly this arithmetic.

## Why this matters for medicine

Three previews of later chapters:

- **Proteins wear these charges.** Chapter 16's amino acid side chains include extra carboxyls and amines; their +/− pattern at pH 7.4 shapes how every protein folds and what it binds.
- **Absorption is ionisation arithmetic.** Chapter 18 turns this chapter's ratios into pharmacokinetics: where a drug is absorbed, whether it enters the brain, how it is excreted.
- **Formulation reads straight off the label.** Hydrochlorides, sodium salts, and "enteric-coated" are all responses to the charge states worked out here.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
Aspirin's carboxyl has pKa 3.5. In blood at pH 7.4, aspirin is mostly:
* deprotonated, carrying a negative charge || Almost four units above the pKa means about 8000 charged molecules for every neutral one.
- protonated and neutral || That is the picture below the pKa — in stomach acid, not blood.
- an even mixture of both forms || The even split happens only at pH = pKa, which blood is far above.
- positively charged || A carboxyl can lose a proton or keep it; it has no way to become positive.
:::

:::{chem-mcq}
Adrenaline's amine has pKa 8.7. At blood pH, most adrenaline molecules are:
* protonated, carrying a positive charge || Blood pH is 1.3 units below the pKa, so the proton-holding form outnumbers the neutral one about 20 to 1.
- deprotonated and negative || An amine gains or lacks a proton; neither state is negative.
- neutral, since adrenaline is not an acid || Bases ionise too — by picking protons up rather than letting them go.
- unable to ionise at any pH || The amine's spare pair takes a proton readily; only the amide lacks that option.
:::

:::{chem-mcq}
At pH 7.4, the amino acid alanine carries:
* one negative charge and one positive charge — a zwitterion, net zero || The carboxyl (pKa 2.3) has let go and the amine (pKa 9.7) has grabbed on; both charged, cancelling.
- no charges at all || Both of its groups are far from their pKa values at 7.4 — each has committed to its charged form.
- a single negative charge || That counts the carboxyl and forgets the protonated amine.
- a single positive charge || That counts the amine and forgets the deprotonated carboxyl.
:::

:::{chem-mcq}
Glycine, a molecule of five heavy atoms, is a water-soluble crystalline solid melting above 200 °C because it:
* exists as a zwitterion — effectively a salt, held by charge attractions || Full + and − charges grip neighbouring molecules the way an ionic lattice does, and water pries the charges apart as it does any salt's.
- forms unusually strong covalent bonds || Its bonds are ordinary; the difference is between molecules, not within them.
- is a large polymer || Free glycine is a single small molecule; the polymer story is chapter 15's.
- contains no carbon || It is an organic molecule; carbon is not the issue.
:::

:::{chem-mcq}
Aspirin is absorbed across the stomach lining (pH about 1.5) more readily than many drugs because there it is:
* below its pKa, so neutral — and neutral molecules can cross the oily membrane || In acid the carboxyl keeps its proton; the uncharged form slips through the lipid interior.
- above its pKa, so charged || Stomach pH is two units below aspirin's pKa; the charged form dominates in blood, not the stomach.
- dissolved faster by stomach acid || Dissolution is not the point; the crossing of the membrane is, and charge controls it.
- pumped across by dedicated channels || Channels are how zwitterions like amino acids get in; aspirin's neutral form needs no help.
:::
