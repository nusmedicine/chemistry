# The chemistry of drugs

:::{chem-bridge} chapter 18
Binding accounted for how a protein picks one molecule out of thousands, and every medicine in a pharmacy is a molecule shaped to be picked. Reaching the protein is the harder half of the problem, because a tablet has to dissolve, cross barriers built to keep molecules out, survive the liver, and eventually leave. All of that is decided by the chemistry of the drug itself, read from its structure, and that reading is the subject of this chapter.
:::

## Learning objectives

By the end of this chapter you can:

1. Read a drug structure, name the group that ionises, and state the charge the molecule holds at pH 7.4.
2. Convert a p*K*{sub}`a` and a pH into the ratio of charged to uncharged molecules, and say what that ratio does to membrane crossing.
3. State the pH partition rule, apply it to two compartments of different pH, and say where the rule stops holding.
4. Describe phase I and phase II metabolism as chemistry already met, and explain how they make a molecule excretable.
5. Account for the behaviour of a strained amide, an ester prodrug, and a single-enantiomer medicine.

## Reading a medicine

Four medicines, each built from between twenty and forty-five atoms:

:::{figure} figures/drug-structures.svg
:alt: Four skeletal structures. Aspirin, with a benzene ring bearing a carboxyl highlighted blue and an ester highlighted amber. Paracetamol, with a benzene ring bearing a phenol hydroxyl highlighted blue and an amide highlighted amber. Benzylpenicillin, with a carboxyl highlighted blue and a four-membered ring containing nitrogen and a carbonyl highlighted amber, fused to a five-membered sulfur ring. Omeprazole, with a pyridine ring nitrogen highlighted blue and a sulfoxide highlighted amber.
Four medicines with their ionisable group in blue and, in amber, one link on each that a later section returns to: the ester the body splits, the amide it leaves alone, the ring it opens, and the sulfoxide that acid rearranges.
:::

Rings, carboxyls, amides, esters, a hydroxyl on a ring (a **phenol**), a ring nitrogen with a lone pair (a **pyridine** ring), sulfur in two of its forms (one of them the S=O of a **sulfoxide**), all of them met in organic chemistry or named here. Reading a drug means listing its groups and asking what each one does at body pH.

| Drug | Groups present | Ionisable group and p*K*{sub}`a` | Charge at pH 7.4 | logP |
| --- | --- | --- | --- | --- |
| aspirin | carboxyl, ester, benzene ring | carboxyl, 3.5 | negative | 1.2 |
| paracetamol | phenol, amide, benzene ring | phenol, 9.5 | none | 0.5 |
| benzylpenicillin | carboxyl, two amides, sulfur ring | carboxyl, 2.7 | negative | 1.8 |
| omeprazole | pyridine nitrogen, sulfoxide, ethers | ring nitrogen, 4.0 | none to speak of | 2.2 |

The last two columns decide where a drug goes: what charge it holds in a given compartment, and how readily it dissolves in oil rather than water.

## Charge at body pH

Work from the structure, not from the name. Three of the four groups need no new ruling. A carboxyl ionises above its p*K*{sub}`a` and the molecule is negatively charged there, while a nitrogen with a lone pair collects a proton below its own p*K*{sub}`a` and is positive there, in a ring exactly as in a chain. The group that does need a ruling is paracetamol's hydroxyl. Attached to a benzene ring, a hydroxyl is a phenol, and the ring pulls hard enough on the O–H to make it a weak acid of p*K*{sub}`a` 9.5, far weaker than a carboxyl but an acid nonetheless. Everything else on these four structures stays neutral at any pH the body reaches.

Only then does the arithmetic start. Henderson–Hasselbalch rearranges to a ratio, which for an acid is

$$
\frac{[\mathrm{A^-}]}{[\mathrm{HA}]} = 10^{(\mathrm{pH} - \mathrm{p}K_\mathrm{a})}
$$

so each pH unit above the p*K*{sub}`a` multiplies the charged share by ten. Aspirin's carboxyl at pH 7.4 sits 3.9 units above 3.5, putting roughly eight thousand charged molecules to every uncharged one. For a base the exponent reverses, and the protonated form is the charged one.

::::{note} Worked example: paracetamol's phenol at blood pH
**Paracetamol's only ionisable group is a phenol of p*K*{sub}`a` 9.5. What fraction of the drug in blood at pH 7.4 is charged?**

The pH is 2.1 units below the p*K*{sub}`a`, so the ratio of charged to uncharged is $10^{7.4-9.5} = 10^{-2.1}$, about 1 in 130. Paracetamol travels through the body almost entirely uncharged, which is why it reaches tissues that charged molecules never enter, the brain included.

The misreading to avoid is treating "has an acidic group" as "is charged at body pH". Aspirin and paracetamol both hold an acidic hydrogen, and at pH 7.4 one of them is almost wholly ionised while the other is almost wholly neutral. The p*K*{sub}`a` decides, not the label.
::::

## Two demands at once

A swallowed drug has to do two incompatible things. It has to dissolve in the watery contents of the gut, which favours polar and charged molecules, and it has to cross the oily interior of a membrane, which favours the opposite. Fail either and nothing reaches the blood.

The compromise is measured as **logP**. Shake a compound between water and octanol, an oily solvent, and take the logarithm of the ratio of concentrations: negative means the compound prefers water, positive that it prefers oil, and each unit is another factor of ten.

:::{figure} figures/logp-scale.svg
:alt: A horizontal logP axis from minus 3 to plus 3 with a shaded band from 0 to 3 labelled the usable range for a swallowed drug. Points are marked at glucose minus 3.0, ethanol minus 0.3, paracetamol 0.5, aspirin 1.2, penicillin 1.8, omeprazole 2.2 and diazepam 2.8. Notes at either end read: dissolves in water, stopped by the membrane, and crosses easily, but hardly dissolves in gut fluid or blood.
Where oral medicines sit. The values are measured on the uncharged form, so ionisation moves a drug leftwards.
:::

Almost every drug taken by mouth lands between 0 and 3, and both ends of the axis show why. Glucose, at −3, needs dedicated transport proteins to cross a membrane at all. Push much beyond 3 and a molecule stops dissolving in gut fluid and collects in body fat instead of reaching its target.

The brain applies the same test more strictly. The cells lining its capillaries are sealed to one another, so anything entering crosses membranes rather than slipping between cells, an arrangement called the **blood–brain barrier**. Uncharged paracetamol crosses it and treats fever from the inside. Penicillin, ionised at blood pH, barely enters, which is why meningitis needs doses far above those that cure a sore throat.

::::{note} Worked example: from the label to the blood
**A paracetamol tablet contains 500 mg. Molar mass 151 g/mol, and total body water in a 70 kg adult is about 42 L. How many molecules is that, and what concentration if the drug spreads through body water?**

Amount: 0.500 g ÷ 151 g/mol = 3.3 mmol, which is 3.3 × 10⁻³ × 6.02 × 10²³ ≈ 2 × 10²¹ molecules. Concentration: 3.3 mmol ÷ 42 L ≈ 79 µmol/L. Measured plasma levels after a 500 mg dose run around 70 to 130 µmol/L, so the one-line estimate lands in the right place.

Dividing by the 5 L of blood instead of by total body water is the error worth naming. It gives 660 µmol/L, eight times too high, because a drug that crosses membranes does not stay in the bloodstream.
::::

## The pH partition rule, and where it stops

A weak acid is almost wholly uncharged in the stomach at pH 1.5 and almost wholly ionised in blood at pH 7.4. Only the uncharged form crosses, so the drug moves from stomach to blood and is then largely stuck where it landed. That is the **pH partition rule**, with each compartment's pH setting how much uncharged form it holds.

:::{figure} figures/ph-partition.svg
:alt: Two compartments side by side separated by a hatched membrane. On the left, stomach at pH 1.5, holding five uncharged HA molecules and one charged A minus, labelled 99 in 100 uncharged. On the right, blood plasma at pH 7.4, holding ten charged A minus molecules, labelled 1 in 7900 uncharged. A double-headed arrow across the membrane is labelled HA crosses, and a red arrow from the plasma side stops at a bar with the label A minus cannot.
Only the uncharged form crosses, so it settles to the same concentration on both sides. The compartment holding more of its share as the charged form therefore holds more drug in total.
:::

The rule predicts direction reliably and location badly, and the failure is worth more than the rule. Aspirin should on this argument be absorbed mainly from the stomach, where it is uncharged. It is not. Most of it is absorbed further down, in the small intestine at pH 6 to 7, where 99.9% of it is ionised. Folds and finger-like villi give the small intestine an absorbing surface measured in tens of square metres against a fraction of one for the stomach, and a tablet spends hours there against minutes above. The remaining 0.1% is replenished the instant any of it crosses, and over that much surface, for that long, a small fraction is plenty.

Treat the rule as a first approximation, then. It earns its place in what happens when two compartments are held at pH values far apart.

## Trapped by a pH gradient

Urine pH varies with diet and physiology between about 4.5 and 8, while blood is held at 7.4. A weak acid filtered into the urine therefore arrives in a compartment that may differ from blood by more than a pH unit, and only the uncharged form crosses back into the blood. Alkalinise the urine, and less of the drug returns. This is **ion trapping**.

:::{chem-partition} aspirin
:pka: 3.5
:kind: acid
:side: urine
:ph: 6.5
:min: 4.5
:max: 8
:::

::::{note} Worked example: alkalinising the urine
**Aspirin's ester is split within an hour of absorption to salicylic acid, which does most of the work; both are acids, of p*K*{sub}`a` 3.5 and 3.0. Taking 3.5, compare the amount held in urine at pH 6.5 with the amount at pH 8.0, blood being 7.4 in both cases.**

A compartment at pH $p$ holds $10^{(p-3.5)}$ ionised molecules for every uncharged one. Urine at 6.5 holds about 1000 to each uncharged molecule and blood about 7900, so the urine reaches roughly one-eighth of the blood concentration and most of the filtered drug is reabsorbed. At urine pH 8.0 the figure becomes 32 000 against blood's 7900, which is four times the blood concentration, and reabsorption largely stops. Raising urine pH by 1.5 units changes the ratio thirty-fold.

Sodium bicarbonate is given in aspirin overdose for exactly this reason. Expecting the same treatment to help with paracetamol is the error to avoid, because its phenol is too weak an acid for any urine pH the kidney can produce to change its charge appreciably.
::::

The gradient works in reverse for a base. Omeprazole, uncharged in blood, diffuses into the acid space of the stomach's acid-secreting cells, where the pH is close to 1 and its ring nitrogen is protonated. Held there as a positive ion, it reaches a concentration a thousandfold above the blood's, which is how a single small dose acts almost exclusively where it is wanted.

## What the liver does

The kidney excretes what dissolves in water. A greasy molecule filtered into the urine simply crosses back into the blood, as the trapping argument requires, so clearing a drug means making it polar first. The liver does this in two stages.

| Stage | What changes | The chemistry reused |
| --- | --- | --- |
| phase I | an oxidation adds or uncovers a reactive group, usually an OH | the carbon oxidation ladder, applied to a foreign molecule |
| phase II | a hydroxyl or amine, new or original, is joined to a large polar donor, giving a charged product | condensation with a carrier-loaded (activated) donor |

Phase I is the work of the **P450 enzymes**, a large family in liver cells. Each inserts one oxygen atom from O₂ into the drug and reduces the other to water, drawing electrons from NADPH, the near-twin of NADH used for building work rather than for energy release. Ethanol takes a familiar route instead, oxidised by dehydrogenases one rung and then another down the ladder, to acetaldehyde and then to acetate.

Phase II is **conjugation** (joining, unrelated to the conjugate pairs of acid–base chemistry), a condensation joining a hydroxyl or amine, whether phase I made it or the drug arrived with it, to glucuronic acid or to sulfate. The donor arrives **activated**, loaded onto a carrier the way acetyl rides CoA, so the condensation runs downhill, and the product holds a full negative charge, dissolves readily, and cannot cross back out of the urine.

:::{figure} figures/paracetamol-fate.svg
:alt: Four skeletal structures. Paracetamol glucuronide, with the sugar acid attached to the phenol oxygen highlighted amber. Paracetamol sulfate, with a sulfate group on the same oxygen highlighted amber. NAPQI, a six-membered ring with a carbonyl at one end and a carbon-nitrogen double bond at the other, both highlighted blue. The glutathione adduct, in which a sulfur link on the ring joins paracetamol to the glutathione tripeptide, highlighted amber.
Paracetamol's three routes out, two of them conjugations and the third an oxidation whose product has to be captured.
:::

Paracetamol shows both stages and their limits. Most of a normal dose skips phase I altogether and leaves as the glucuronide or the sulfate, conjugated straight onto its phenol; its amide, an ordinary one, passes through untouched. A few per cent takes the P450 route and becomes NAPQI, a molecule reactive enough to attack proteins, which is disarmed by **glutathione**, a small three-unit peptide whose cysteine thiol bonds to it. In overdose the conjugation routes saturate, since the supply of activated donor is finite, and the excess flows down the P450 route. Glutathione is consumed faster than the liver can remake it, unquenched NAPQI attacks liver cells, and the damage appears a day or two later, long after the patient has felt better. The antidote, acetylcysteine, is a thiol given to restore the supply, and it works only while there is liver left to save.

## Switched on by the body

Some medicines are given in a form that does nothing until the body's own chemistry converts it. A **prodrug** built with an ester group is hydrolysed by esterases in the gut wall and blood, which releases the active acid; oseltamivir, sold as Tamiflu, is one. The ester masks a charge that would otherwise stop the molecule being absorbed at all.

Omeprazole is switched on by acid rather than by water. Trapped beside the enzyme that pumps the stomach's hydrochloric acid (the proton pump, which gives the drug class its name), its sulfoxide rearranges into a form that bonds covalently to that enzyme and stops it. A covalent bond does not come off, so secretion resumes only as the cell builds new pumps over the following days, long after the drug itself has gone from the blood.

## Bonded for good

Omeprazole's covalent bond is one of two in this chapter. Penicillin makes the other, on a different enzyme, and nothing switches it on: it arrives ready to react.

:::{figure} figures/penicillin-lactam.svg
:alt: Two skeletal structures. Benzylpenicillin with its four-membered ring, containing the nitrogen and the carbonyl carbon, highlighted amber. Beside it the same molecule with that ring opened, now showing a carboxylic acid and a ring N-H, both highlighted amber.
The strained ring before and after. Opening it converts one amide into an acid and an amine.
:::

An ordinary amide is stable because its nitrogen shares a lone pair into the carbonyl, and that sharing needs a flat arrangement. Penicillin's amide is bent into a four-membered ring, the **β-lactam**, where the bond angles are squeezed towards 90° and the sharing is poor, so the carbonyl keeps its reactivity. The enzyme that cross-links the bacterial cell wall attacks that carbonyl with a hydroxyl in its own active site, the ring opens, and the fragment stays bonded to the enzyme. The wall goes uncross-linked and the growing bacterium bursts. Nearly all drug binding is reversible, and omeprazole and penicillin are the two deliberate exceptions here.

## One mirror form, one medicine

A binding site is handed, and three-point contact means only one of a mirror-image pair completes its contacts there. Ibuprofen sold as a mixture of both forms works through one of them. The liver is equally handed. Omeprazole's two mirror forms differ in nothing but their arrangement in space, yet the P450 enzymes clear them at different rates, so the single-enantiomer version reaches higher blood levels for the same dose and is sold as a medicine of its own. Regulators have treated mirror forms as different compounds since thalidomide.

## Where this leads

- **Pharmacokinetics** puts numbers on all of it: how fast a drug is absorbed, how widely it spreads, how long clearance takes, and what dose interval follows.
- **Prescribing safely** starts at the liver. Two drugs cleared by the same P450 enzyme interfere with each other, and a failing liver or kidney changes every clearance figure in the formulary.
- **Dose and effect** joins this chemistry to binding, since the fraction of receptors occupied sets the response, and most medicines that block something compete with a natural ligand for its site.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
A patient has taken too much aspirin, an acid of pKa 3.5. Giving sodium bicarbonate raises the urine pH from 6.5 to 8.0. This increases excretion because in the more alkaline urine:
- the drug is broken down faster by the kidney || The kidney filters and reabsorbs this drug rather than metabolising it.
- the acid becomes chemically neutral and inert || Raising the pH makes more of it charged, not less.
* a larger share is ionised, so less crosses back || Only the uncharged form is reabsorbed into blood, so the extra charge leaves more drug in the urine.
- more water is drawn into the urine with it || Extra volume would dilute the drug without changing the share reabsorbed.
:::

:::{chem-mcq}
Aspirin is uncharged in the stomach and 99.9% ionised in the small intestine, yet most of it is absorbed from the intestine. The explanation is that the intestine:
* offers vastly more surface and more time || Tens of square metres over hours beats a small area over minutes, and the uncharged 0.1% is replenished as fast as it crosses.
- keeps a lower pH than the stomach does || Intestinal contents are far less acidic than gastric contents.
- absorbs charged molecules through its wall || Charged molecules still cross poorly there.
- holds the drug in a more soluble form || Dissolving is not the limiting step for this molecule.
:::

:::{chem-mcq}
Phase II conjugation attaches glucuronic acid or sulfate to a drug. The point of doing so is that the product:
- binds its target more tightly than before || Conjugation is disposal, and the conjugate is normally inactive.
- becomes small enough to be filtered out || Conjugation makes the molecule larger, not smaller.
- dissolves in membranes more readily || The change moves it the other way, away from the oily interior.
* holds a charge, so it cannot be reabsorbed || A charged, water-soluble conjugate stays in the urine instead of crossing back into blood.
:::

:::{chem-mcq}
In paracetamol overdose the liver damage is caused by:
- the drug itself accumulating in liver cells || Paracetamol at any dose is unreactive towards proteins.
* a reactive oxidation product left unquenched || The conjugation routes saturate, more of the dose takes the P450 route to NAPQI, and glutathione runs out.
- the conjugates blocking the kidney's filters || The conjugates are the safe products and leave in the urine.
- acid released as the tablets dissolve || Paracetamol is a very weak acid and releases nothing corrosive.
:::

:::{chem-mcq}
Penicillin's amide reacts with a bacterial enzyme while the amide links in your own proteins do not. The difference is that penicillin's amide:
- holds a negative charge next to the carbonyl || The carboxyl sits elsewhere in the molecule and is not what makes the carbonyl reactive.
- sits beside a sulfur atom that weakens it || The sulfur ring is present, but the strained geometry is what matters.
* is bent into a four-membered ring || Squeezed bond angles stop the nitrogen sharing its lone pair into the carbonyl, so the carbonyl stays reactive.
- is attacked by water more readily in blood || Hydrolysis in blood would destroy the drug rather than explain its action.
:::
