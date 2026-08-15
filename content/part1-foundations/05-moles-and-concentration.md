# Amount of substance and concentration

:::{chem-bridge} chapter 4
Chemical equations count in molecules, two of these giving one of those. A real flask holds far too many to count one at a time, so chemistry needs a unit that counts in bulk. That unit is the mole, and this chapter builds it into the concentrations on every blood report.
:::

## Learning objectives

By the end of this chapter you can:

1. Explain why chemistry counts molecules rather than weighing them, and what a mole is.
2. Calculate molar mass from a formula and convert between grams and moles.
3. Read and use the prefixes milli, micro and nano.
4. Calculate concentration in mol/L, and work out the effect of a dilution.
5. Convert between mmol/L and mass-based units such as mg/dL.

## Counting versus weighing

Reactions happen molecule to molecule. When glucose is burned for energy, each glucose molecule meets six oxygen molecules, a fixed count written into the reaction itself. So the useful measure of "how much" is *how many*.

But molecules differ in mass, so equal masses hide unequal counts. A gram of water contains ten times as many molecules as a gram of glucose, because a glucose molecule, C₆H₁₂O₆, weighs ten times as much as a water molecule, H₂O. The mole connects the two.

## The mole

A **mole** is a count, the way a dozen is a count: a dozen is 12 of anything, and a mole is 6.022 × 10²³ of anything, a 6 followed by twenty-three more digits: molecules, ions, atoms. The number is chosen to make mass numbers do double duty: one atom of carbon-12 has mass number 12, and one mole of carbon-12 weighs exactly 12 g. The number printed under each symbol on the periodic table is the element's **relative atomic mass**, its mass number averaged over the isotopes found in nature (which is why chlorine's reads 35.5 rather than a whole number), and that number read in grams contains one mole of atoms.

The **molar mass** of a molecule follows by addition. Water, H₂O: 1 + 1 + 16 = 18 g per mole. Glucose, C₆H₁₂O₆: (6 × 12) + (12 × 1) + (6 × 16) = 180 g per mole. Sodium chloride: 23 + 35.5 = 58.5 g per mole of NaCl, one Na⁺ counted with one Cl⁻.

:::{note} Worked example: from grams to moles
**How many moles of water are in 9 g?**

$$
\text{moles} = \frac{\text{mass}}{\text{molar mass}} = \frac{9\ \text{g}}{18\ \text{g/mol}} = 0.5\ \text{mol}
$$

The same count of glucose molecules, 0.5 mol, weighs 90 g, because the unit tracks the count and not the mass.

Dividing the wrong way, as 18 ÷ 9 = 2, looks just as tidy. Check with sense: 9 g is *half* of one mole's worth (18 g), so the answer must be 0.5, not 2.
:::

:::{note} Powers of ten, quickly
Body chemistry happens at small concentrations, and three prefixes cover them:

| Prefix | Meaning | Written |
| --- | --- | --- |
| milli (m) | one thousandth | 10⁻³ |
| micro (µ) | one millionth | 10⁻⁶ |
| nano (n) | one billionth | 10⁻⁹ |

Each step down is a thousand-fold: 1 mol = 1000 mmol = 1 000 000 µmol. Large powers read the same way: 10²¹ is a 1 followed by 21 zeros.
:::

## Concentration: amount per volume

Dissolve a spoonful of sugar in a cup of tea or in a bathtub and the *amount* of sugar is identical, while the experiences are not. What the tongue detects, and what every molecule in the body responds to, is **concentration**: amount per volume.

$$
\text{concentration (mol/L)} = \frac{\text{moles of solute}}{\text{litres of solution}}
$$

A solution holding 1 mol per litre is written 1 mol/L. The dissolved substance is the **solute**. The liquid it dissolves in is the **solvent**.

Adding water changes nothing about the solute except how spread out it is:

:::{chem-dilution}
:::

The amount stays put while the concentration falls in exact proportion to the volume rise. That proportion is the dilution rule, concentration × volume = amount, before and after:

$$
C_1 V_1 = C_2 V_2
$$

:::{note} Worked example: cordial
**A cordial concentrate contains 0.80 mol/L of sugar. The label says one part concentrate to four parts water, so 100 mL is made up to 500 mL. What is the drink's concentration?**

$$
C_2 = \frac{C_1 V_1}{V_2} = \frac{0.80 \times 100}{500} = 0.16\ \text{mol/L}
$$

Watch the volumes: $V_2$ is the final 500 mL the solute ends up spread through, not the 400 mL of water that was added.
:::

## mmol/L, the blood report's unit

Blood is a solution, and its solutes sit at very different concentrations, spanning six powers of ten:

:::{figure} figures/blood-scale.svg
:alt: A logarithmic number line of concentrations in blood from one nanomole per litre to one mole per litre. Marked points: hydrogen ions at 40 nanomoles per litre, iron at 18 micromoles per litre, calcium at 2.4 millimoles per litre, glucose at 5 millimoles per litre, and sodium at 140 millimoles per litre.
A litre of blood, counted. Most working solutes sit in the mmol/L band, which is why laboratories report in it, while hydrogen ions sit more than six orders below sodium.
:::

Sodium at 140 mmol/L, glucose around 5, calcium 2.4: the mmol/L band is where most of the body's solutes live, so **mmol/L is the working unit of every blood report in Singapore**. A glucose meter that reads 5.5 is reporting 5.5 mmol/L without printing the unit, a count of about 3 × 10²¹ molecules in every litre of blood. Converting is a factor of a thousand each way: 0.005 mol/L = 5 mmol/L = 5000 µmol/L.

Hydrogen ions sit at a lonely 40 *nano*moles per litre, more than six orders below sodium. A concentration that small gets a scale of its own later in the part.

## Counting hiding inside mass units

Some laboratories abroad report glucose in **mg/dL**, milligrams per decilitre (a tenth of a litre). Mass-based and count-based units describe the same blood, and molar mass is the bridge between them.

:::{note} Worked example: the same glucose, two units
**An American paper reports fasting glucose of 90 mg/dL. What is that in mmol/L?**

Per litre: 90 mg/dL × 10 = 900 mg/L. Count it with glucose's molar mass (180 g/mol, so 180 mg/mmol):

$$
\frac{900\ \text{mg/L}}{180\ \text{mg/mmol}} = 5\ \text{mmol/L}
$$

The same healthy fasting value, in the unit your meter uses.
:::

The same conversion makes a glucose meter reading tangible: 5.5 mmol/L × 180 mg/mmol ≈ 1 g of glucose per litre, about a fifth of a teaspoon of sugar dissolved in each litre of your blood.

## Where this leads

- **Lab reports.** Sodium, potassium, glucose and creatinine all arrive in mmol/L or µmol/L. Reading them is reading concentrations, and mistaking units is a real category of clinical error.
- **From dose to effect.** A tablet is quoted in mg, but the body meets molecules, and molar mass links the label to the action (chapter 19).
- **pH needs the nano scale.** Chapter 8 takes the 40 nmol/L point on the figure and compresses the whole hydrogen-ion axis into one number, once chapter 6 has put square brackets to work in the equilibrium constant.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
18 g of water and 18 g of glucose sit side by side. Which contains more molecules?
- the glucose, since bigger molecules mean more substance || Bigger molecules mean *fewer* per gram, and size and count pull in opposite directions.
* the water, since lighter molecules pack in more || 18 g is a full mole of water (6 × 10²³ molecules) but only a tenth of a mole of glucose.
- equal numbers, since the masses are equal || Equal mass only means equal count when the molecules weigh the same, and these differ ten-fold.
- undecidable without knowing the two volumes || Counting molecules in a solid or liquid needs mass and molar mass, not volume.
:::

:::{chem-mcq}
Glucose's molar mass is 180 g/mol. How many moles are in 45 g of glucose?
- 4 mol || That divides the numbers upside down (180 ÷ 45). 45 g cannot hold four moles when one mole weighs 180 g.
- 8100 mol || Multiplying instead of dividing gives units of g²/mol, which is not a count.
* 0.25 mol || 45 g is a quarter of one mole's worth: 45 ÷ 180 = 0.25.
- 0.25 g || Grams measure mass, and moles were the question. The number is right but the unit undoes it.
:::

:::{chem-mcq}
You top up 100 mL of a 20 mmol/L solution with water to a final 400 mL. Afterwards:
* the amount of solute is unchanged and the concentration is 5 mmol/L || Nothing was added but water: the same 2 mmol now spread through four times the volume, so a quarter of the concentration.
- both the amount and the concentration fall || Water adds no solute and removes none, so only the spreading changes.
- the concentration is unchanged, since water does not affect solute || Concentration is amount *per volume*, so changing the volume changes it by definition.
- the concentration is 6.7 mmol/L || That divides by the added 300 mL, and the solute is spread through the full 400 mL.
:::

:::{chem-mcq}
One paracetamol tablet contains 500 mg of the drug, and paracetamol's molar mass is about 150 g/mol. In the counting unit, one tablet holds roughly:
- 0.3 mmol || That divides the numbers upside down (150 ÷ 500). 500 mg is several times 150 mg, so it must be several mmol.
- 75 000 mmol || Multiplying mass by molar mass compounds the units instead of cancelling them.
- 3.3 mol || A mole of paracetamol would weigh 150 g, three hundred tablets' worth. The prefix matters.
* 3.3 mmol || 500 mg ÷ 150 mg/mmol ≈ 3.3 mmol, a count of molecules rather than a mass.
:::

:::{chem-mcq}
Which of these is the highest concentration?
* 1 mol/L || The other three come to 100 mmol/L, 10 mmol/L and 0.1 mmol/L once the prefixes are unwound, all of them smaller.
- 100 mmol/L || 0.1 mol/L: a tenth of the leading option.
- 10 000 µmol/L || Micro is a millionth: this is 10 mmol/L, or 0.01 mol/L.
- 100 000 nmol/L || Nano is a billionth: 0.1 mmol/L, the smallest of the four despite the biggest digits.
:::
