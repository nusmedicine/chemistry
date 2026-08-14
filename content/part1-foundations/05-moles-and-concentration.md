# Amount of substance and concentration

A glucose meter reads 5.5. The unit it never prints is **mmol/L** — and behind that unit is a count: about 3 × 10²¹ glucose molecules in every litre of blood. This chapter is about how chemists count molecules by weighing them, and why nearly every number on a blood report is a concentration.

Chapter 4's equations count in molecules — two of these give one of those. Real samples hold far too many molecules to count one at a time, so this chapter introduces the unit that counts them in bulk, and the measure of how crowded they are in solution.

## Learning objectives

By the end of this chapter you can:

1. Explain why chemistry counts molecules rather than weighing them, and what a mole is.
2. Calculate molar mass from a formula and convert between grams and moles.
3. Read and use the prefixes milli, micro and nano.
4. Calculate concentration in mol/L, and work out the effect of a dilution.
5. Convert between mmol/L and mass-based units such as mg/dL.

## Chemistry counts; scales weigh

Reactions happen molecule to molecule. When glucose is burned for energy, each glucose molecule meets six oxygen molecules — a fixed count, written into the reaction itself. So the useful measure of "how much" is *how many*.

But molecules differ in mass, so equal masses hide unequal counts. A gram of water contains ten times as many molecules as a gram of glucose, because a glucose molecule (C₆H₁₂O₆, twenty-four atoms) weighs ten times as much as a water molecule (three atoms). Weighing is what a balance can do; counting is what chemistry needs. The mole connects them.

## The mole

A **mole** is a count, the way a dozen is a count: a dozen is 12 of anything, and a mole is 6.022 × 10²³ of anything — molecules, ions, atoms. The number is chosen to make chapter 1's mass numbers do double duty: one atom of carbon-12 has mass number 12, and one mole of carbon-12 weighs exactly 12 g. The mass numbers on the periodic table, read in grams, each contain one mole of atoms.

The **molar mass** of a molecule follows by addition. Water, H₂O: 1 + 1 + 16 = 18 g per mole. Glucose, C₆H₁₂O₆: (6 × 12) + (12 × 1) + (6 × 16) = 180 g per mole. Sodium chloride: 23 + 35.5 = 58.5 g per mole of NaCl pairs.

:::{note} Worked example: from grams to moles
**How many moles of water are in 9 g?**

$$
\text{moles} = \frac{\text{mass}}{\text{molar mass}} = \frac{9\ \text{g}}{18\ \text{g/mol}} = 0.5\ \text{mol}
$$

The same count of glucose molecules — 0.5 mol — weighs 90 g. Equal moles, unequal masses: that is the whole point of the unit.

A common error is dividing by the wrong thing: 18 ÷ 9 = 2 looks just as tidy. Check the direction with sense: 9 g is *half* of one mole's worth (18 g), so the answer must be 0.5, not 2.
:::

:::{note} Powers of ten, quickly
Body chemistry runs on small numbers, so three prefixes carry this book:

| Prefix | Meaning | Written |
| --- | --- | --- |
| milli (m) | one thousandth | 10⁻³ |
| micro (µ) | one millionth | 10⁻⁶ |
| nano (n) | one billionth | 10⁻⁹ |

Each step down is a thousand-fold: 1 mol = 1000 mmol = 1 000 000 µmol. Large powers read the same way: 10²¹ is a 1 followed by 21 zeros.
:::

## Concentration: amount per volume

Dissolve a spoonful of sugar in a cup of tea or in a bathtub and the *amount* of sugar is identical; the experiences are not. What the tongue detects — and what every molecule in the body responds to — is **concentration**: amount per volume.

$$
\text{concentration (mol/L)} = \frac{\text{moles of solute}}{\text{litres of solution}}
$$

A solution holding 1 mol per litre is written 1 mol/L. The solid being dissolved is the **solute**; the liquid doing the dissolving is the **solvent**.

Adding water changes nothing about the solute except how spread out it is:

:::{chem-dilution}
:::

Amount stays; concentration falls in exact proportion to the volume rise. That proportion is the dilution rule — concentration × volume = amount, before and after:

$$
C_1 V_1 = C_2 V_2
$$

:::{note} Worked example: cordial
**A cordial concentrate contains 0.80 mol/L of sugar. The label says one part concentrate, four parts water — 100 mL made up to 500 mL. What is the drink's concentration?**

$$
C_2 = \frac{C_1 V_1}{V_2} = \frac{0.80 \times 100}{500} = 0.16\ \text{mol/L}
$$

A common error is dividing by the *added* water (400 mL) instead of the final volume (500 mL). $V_2$ is the total the solute ends up spread through.
:::

## The clinical scale: mmol/L

Blood is a solution, and its solutes sit at very different concentrations — spanning six powers of ten:

:::{figure} figures/blood-scale.svg
:alt: A logarithmic number line of concentrations in blood from one nanomole per litre to one mole per litre. Marked points: hydrogen ions at 40 nanomoles per litre, iron at 18 micromoles per litre, calcium at 2.4 millimoles per litre, glucose at 5 millimoles per litre, and sodium at 140 millimoles per litre.
What blood carries, counted per litre. Most working solutes sit in the mmol/L band — which is why laboratories report in it — while hydrogen ions sit five orders below sodium.
:::

Sodium at 140 mmol/L, glucose around 5, calcium 2.4: the mmol/L band is where most of the body's solutes live, so **mmol/L is the working unit of every blood report in Singapore**. Converting is a factor of a thousand each way: 0.005 mol/L = 5 mmol/L = 5000 µmol/L.

The figure's leftmost point is a preview: hydrogen ions sit at a lonely 40 *nano*moles per litre — a concentration so far below the others that the next chapter will need a whole new scale to handle it comfortably.

## Counting hiding inside mass units

Some laboratories abroad report glucose in **mg/dL** — milligrams per decilitre (a tenth of a litre). Mass-based and count-based units describe the same blood, and molar mass is the bridge between them.

:::{note} Worked example: the same glucose, two units
**An American paper reports fasting glucose of 90 mg/dL. What is that in mmol/L?**

Per litre: 90 mg/dL × 10 = 900 mg/L. Count it with glucose's molar mass (180 g/mol, so 180 mg/mmol):

$$
\frac{900\ \text{mg/L}}{180\ \text{mg/mmol}} = 5\ \text{mmol/L}
$$

The same healthy fasting value, in the unit your meter uses.
:::

The same conversion makes a glucose meter reading tangible: 5.5 mmol/L × 180 mg/mmol ≈ 1 g of glucose per litre — about a fifth of a teaspoon of sugar dissolved in each litre of your blood.

## Why this matters for medicine

Three previews of later chapters:

- **Every lab report is this chapter.** Sodium, potassium, glucose, creatinine — all mmol/L or µmol/L; reading them is reading concentrations, and mistaking units is a real category of clinical error.
- **Doses are masses; effects are counts.** A tablet is quoted in mg, but receptors meet molecules — molar mass links the label to the action (chapter 18).
- **pH needs the nano scale.** Chapter 7 takes the 40 nmol/L point on the figure and compresses the whole hydrogen-ion axis into one number — after chapter 6 puts these square brackets to work in the equilibrium constant.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
18 g of water and 18 g of glucose sit side by side. Which contains more molecules?
* the water — its molecules are lighter, so 18 g holds more of them || 18 g is a full mole of water (6 × 10²³ molecules) but only a tenth of a mole of glucose.
- the glucose — bigger molecules mean more substance || Bigger molecules mean *fewer* per gram; size and count pull in opposite directions.
- equal numbers, since the masses are equal || Equal mass only means equal count when the molecules weigh the same — these differ ten-fold.
- it cannot be determined without knowing the volumes || Counting molecules in a solid or liquid needs mass and molar mass, not volume.
:::

:::{chem-mcq}
Water's molar mass is 18 g/mol. How many moles are in 9 g of water?
* 0.5 mol || 9 g is half of one mole's worth: 9 ÷ 18 = 0.5.
- 2 mol || This divides the numbers upside down (18 ÷ 9); 9 g cannot hold more than a mole when a mole weighs 18 g.
- 162 mol || Multiplying instead of dividing — the units would come out as g²/mol, which is not a count.
- 0.5 g || Grams measure mass; moles were the question. The number is right but the unit undoes it.
:::

:::{chem-mcq}
You top up 100 mL of a 20 mmol/L solution with water to a final 400 mL. Afterwards:
* the amount of solute is unchanged and the concentration is 5 mmol/L || Nothing was added but water: same 2 mmol, now spread through four times the volume — a quarter of the concentration.
- both the amount and the concentration fall || Water adds no solute and removes none; only the spreading changes.
- the concentration is unchanged — water does not affect solute || Concentration is amount *per volume*; changing the volume changes it by definition.
- the concentration is 6.7 mmol/L || That divides by the added 300 mL; the solute is spread through the full 400 mL.
:::

:::{chem-mcq}
Blood glucose is 5.5 mmol/L and glucose's molar mass is 180 g/mol. Roughly how much glucose is dissolved in each litre of blood?
* about 1 g || 5.5 mmol × 180 mg/mmol = 990 mg — call it a gram per litre.
- about 180 g || That is a full mole's worth; blood carries millimoles, a thousand-fold less.
- about 5.5 g || This forgets the molar mass and reads mmol as grams directly.
- about 30 mg || A thirty-fold underestimate — check by multiplying, not guessing the order of magnitude.
:::

:::{chem-mcq}
Which of these is the highest concentration?
* 1 mol/L || The other three are 100 mmol/L, 10 mmol/L and 0.1 mmol/L once the prefixes are unwound — all smaller.
- 100 mmol/L || 0.1 mol/L: a tenth of the leading option.
- 10 000 µmol/L || Micro is a millionth: this is 10 mmol/L, or 0.01 mol/L.
- 100 000 nmol/L || Nano is a billionth: 0.1 mmol/L, the smallest of the four despite the biggest digits.
:::
