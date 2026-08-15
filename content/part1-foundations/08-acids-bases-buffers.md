# Acids, bases, and buffers

:::{chem-bridge} chapters 6 and 7
Where reversible reactions rest, and how quickly they get there, are both settled questions now. Those tools meet the reaction medicine cares most about: a proton leaving one molecule and joining another. The constants acquire special names along the way, but every one of them is an equilibrium constant, and acids, bases and buffers are this chapter's subject.
:::

## Learning objectives

By the end of this chapter you can:

1. Convert between pH and hydrogen ion concentration, and explain what one pH unit means.
2. Identify conjugate acid–base pairs and distinguish strong from weak acids.
3. Use p*K*{sub}`a` to compare acids and predict which form of a molecule dominates at a given pH.
4. Apply the Henderson–Hasselbalch equation to a mixture of an acid and its conjugate base.
5. Explain how a buffer resists pH change, over what range it works, and why the bicarbonate system outperforms its p*K*{sub}`a`.

## The pH scale

Hydrogen ion concentrations in familiar liquids span about six orders of magnitude, so chemists compress them onto a logarithm:

$$
\mathrm{pH} = -\log_{10}[\mathrm{H^+}]
$$

Two consequences follow. First, small pH differences are large concentration differences: one pH unit is a tenfold change in $[\mathrm{H^+}]$, so stomach acid at pH 1.5 (about 30 mmol/L of $\mathrm{H^+}$) is nearly a million times more acidic than blood at pH 7.4 (about 40 *nano*mol/L, more than a million times below the sodium on the same blood report). Second, the scale runs backwards, so more acid means a lower number. A fall from pH 7.4 to 7.1 sounds small. It is a doubling of hydrogen ion concentration.

:::{figure} figures/ph-scale.svg
:alt: A pH number line from 0 to 14 marking gastric acid at pH 1.5 to 2, typical urine at 6, pure water at 7, arterial blood highlighted in a narrow band at 7.35 to 7.45, and pancreatic secretions at 8.3.
The pH of body fluids. Arterial blood occupies the amber strip, a band spanning just 0.1 pH units.
:::

Water itself supplies the baseline. A tiny fraction of water molecules is always split into ions, **dissociated** ($\mathrm{H_2O \rightleftharpoons H^+ + OH^-}$), and in pure water that leaves $[\mathrm{H^+}]$ near $10^{-7}$ mol/L: pH 7, the neutral point. Every acid–base event in the body happens against that dilute background.

## Proton donors and acceptors

An acid is a proton ($\mathrm{H^+}$) donor; a base is a proton acceptor. A hydrogen ion is a bare proton, so the two names are one particle. When an acid HA donates its proton, what remains, $\mathrm{A^-}$, can take the proton back, so every acid is paired with a base. The two are called a **conjugate pair**: acetic acid and acetate, $\mathrm{NH_4^+}$ and ammonia.

Strong acids, like the HCl in your stomach, donate essentially every proton, and the reaction runs to completion. Most acids are **weak**: they dissociate partially, and the reaction runs in both directions at once,

$$
\mathrm{HA \rightleftharpoons H^+ + A^-}
$$

settling into a dynamic equilibrium: both directions running, the amounts holding steady. The balance point is a fixed property of each acid, written as its own equilibrium constant:

$$
K_\mathrm{a} = \frac{[\mathrm{H^+}][\mathrm{A^-}]}{[\mathrm{HA}]}
$$

A large $K_\mathrm{a}$ means the acid donates its proton readily.

## pKa is the acid's fingerprint

$K_\mathrm{a}$ values are as unwieldy as $[\mathrm{H^+}]$ values, so they get the same treatment: p*K*{sub}`a` $= -\log_{10} K_\mathrm{a}$. The lower the p*K*{sub}`a`, the stronger the acid. More usefully, **p*K*{sub}`a` is the pH at which the acid is exactly half dissociated**: half HA, half $\mathrm{A^-}$. Below that pH, protons are abundant and most molecules keep theirs: they are **protonated**. Above it, most have passed theirs on: **deprotonated**.

| Acid | Conjugate base | p*K*{sub}`a` | Where you meet it |
| --- | --- | --- | --- |
| Lactic acid | lactate | 3.9 | burning muscles in a sprint |
| Acetic acid | acetate | 4.76 | vinegar |
| Carbonic acid ($\mathrm{CO_2 + H_2O}$) | bicarbonate | 6.1 (apparent) | fizzy drinks, and blood |
| Dihydrogen phosphate | hydrogen phosphate | 6.8 | inside every cell |
| Ammonium | ammonia | 9.2 | household cleaner |

Bases appear in this table too: for a base like ammonia, the p*K*{sub}`a` quoted is that of its conjugate acid, the protonated form ($\mathrm{NH_4^+}$). One scale covers both.

## The Henderson–Hasselbalch equation

Take the $K_\mathrm{a}$ expression, take logarithms of both sides, and rearrange:

$$
\mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}
$$

The equation is a see-saw with the p*K*{sub}`a` at its pivot. When pH equals p*K*{sub}`a`, the log term is zero and the two forms are balanced. Each pH unit above the p*K*{sub}`a` multiplies the deprotonated share tenfold, and each unit below multiplies the protonated share tenfold.

The explorer below is a dynamic equilibrium drawn as two pools, with pH in charge of the balance point. Every circle is one molecule, and the pools are the two forms. Drag the pH and the equilibrium shifts, and hold still and the equal two-way exchange carries on:

:::{chem-ionisation} acetic acid (vinegar)
:pka: 4.76
:kind: acid
:::

The slider opens at the p*K*{sub}`a`, where the pools are level. Slide down to vinegar's own pH, about 2.5, and nearly every molecule takes its proton back. Slide up to pH 7 and the population flips: acetate outnumbers acetic acid by more than 100 to 1. The molecules have not changed. Only the proton supply around them has.

The same explorer set up for a base, the ammonia in household cleaner:

:::{chem-ionisation} ammonia
:pka: 9.2
:kind: base
:::

In the **alkaline** cleaning solution (pH about 11, alkaline meaning above 7 because a base holds it there), ammonia stays as neutral $\mathrm{NH_3}$. At pH 7.4 almost every molecule has picked up a proton to become $\mathrm{NH_4^+}$. Charged and uncharged forms behave differently: charged molecules cannot cross the oily interior of a cell membrane. The drug chapter follows that difference into how medicines move through the body.

## How buffers work

Your body produces acid continuously, CO₂ from every cell and lactic acid from working muscle. Yet arterial pH holds between 7.35 and 7.45 through sleep, sprints, and every meal you have ever eaten. If it ever matched pure water's 7.0, you would be in intensive care. The reason it never does is the **buffer**: a mixture of a weak acid and its conjugate base in the same solution.

Added $\mathrm{H^+}$ is absorbed by the base ($\mathrm{A^- + H^+ \rightleftharpoons HA}$), and added alkali is neutralised by the acid ($\mathrm{HA + OH^- \rightleftharpoons A^- + H_2O}$). This is the Le Chatelier response doing useful work: the disturbance is converted into a small shift in the $[\mathrm{A^-}]/[\mathrm{HA}]$ ratio, and Henderson–Hasselbalch says a small shift in that ratio is a small shift in pH.

A buffer only works while both partners are present in quantity. Once the ratio passes about 10:1 in either direction, one pH unit either side of the p*K*{sub}`a`, the minority partner is nearly exhausted and resistance collapses. Add strong base to a weak acid a drop at a time, plotting pH against the amount added in a **titration**, and that working range appears as a shape:

:::{chem-titration} acetic acid
:pka: 4.76
:::

The flat stretch of the curve is the buffer at work: base pours in, pH creeps. The shaded band is the effective range, p*K*{sub}`a` ± 1. At the curve's flattest point, **half-equivalence**, where half the acid has been converted to its conjugate base, pH equals p*K*{sub}`a`. Beyond the band the curve turns vertical: the buffer is exhausted, and the pH leaps through the **equivalence point**, where the added base has consumed the acid entirely. Dragging the p*K*{sub}`a` slider moves the whole geometry with it.

:::{note} Worked example: phosphate inside cells
**The fluid inside cells has pH about 7.0, and phosphate's relevant p*K*{sub}`a` is 6.8. What is the ratio of $\mathrm{HPO_4^{2-}}$ to $\mathrm{H_2PO_4^-}$?**

$10^{7.0 - 6.8} = 10^{0.2} \approx 1.6$. The two forms are nearly balanced, since phosphate sits close to its p*K*{sub}`a` at this pH, which is where a buffer is strongest. Phosphate is one of the main buffers inside cells.
:::

## Blood's buffer: bicarbonate, mediocre alone, with excellent connections

By the p*K*{sub}`a` ± 1 rule, bicarbonate should be a poor buffer for blood: its apparent p*K*{sub}`a` of 6.1 lies 1.3 units below pH 7.4. It is nonetheless the body's principal extracellular buffer, because neither partner is trapped in the solution:

$$
\mathrm{CO_2 + H_2O \rightleftharpoons H_2CO_3 \rightleftharpoons H^+ + HCO_3^-}
$$

:::{note} Worked example: bicarbonate in blood
**Blood has pH 7.4, and the carbonic acid–bicarbonate pair has an apparent p*K*{sub}`a` of 6.1. How much bicarbonate is there per dissolved CO₂?**

$$
\log_{10}\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]} = 7.4 - 6.1 = 1.3
\qquad\Rightarrow\qquad
\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]} = 10^{1.3} \approx 20
$$

Blood holds about twenty bicarbonate ions for every dissolved CO₂, a lopsided ratio and exactly what the p*K*{sub}`a` ± 1 rule warns about.

Writing the ratio upside down, $10^{6.1-7.4}$, concludes that blood is mostly CO₂. Check the direction before computing: blood pH is *above* the p*K*{sub}`a`, so the *deprotonated* form (bicarbonate) must dominate.
:::

This is the same reaction that gives soda water its sharp taste, and in blood both of its ends are adjustable. The acid partner is dissolved CO₂, and your lungs adjust it within seconds. Climb a flight of stairs and you breathe harder, venting CO₂, and the balance shifts leftwards to replace the loss, consuming $\mathrm{H^+}$ as it goes: a Le Chatelier shift driven by the lungs. The base partner is bicarbonate, and your kidneys top it up or shed it over hours. A buffer in a stoppered flask can only redistribute what it holds. Bicarbonate is an *open* system with a vent and a refill line, the uncapped bottle from the equilibrium chapter put to work. That plumbing, not the chemistry alone, is what holds pH at 7.4.

## Where this leads

- **Holding blood pH steady.** Lungs and kidneys work the two ends of the bicarbonate equation, and the clinical reading of that balance waits for your physiology course.
- **Antacids.** A tablet that settles an acid stomach is a weak base meeting a strong acid, conjugate-pair chemistry in chewable form.
- **Where medicines are absorbed.** Charged molecules cross membranes poorly, and this chapter's see-saw sets the charge. Chapter 19 turns that into pharmacology.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
A pH fall from 7.40 to 7.10 means the hydrogen ion concentration has:
- roughly halved || The scale runs backwards: a lower pH means more acid, not less.
* roughly doubled || 0.3 pH units is a factor of 10^0.3 ≈ 2, taking it from about 40 to about 80 nmol/L.
- increased tenfold || A tenfold change needs a full pH unit, not 0.3 of one.
- stayed the same, since both values are near 7 || Nearness on the pH scale hides big concentration changes, which is what a logarithm does.
:::

:::{chem-mcq}
Vinegar's acetic acid has pKa 4.76. In a solution at pH 7, most of the molecules are:
* acetate, the deprotonated form || pH is more than two units above the pKa, so the deprotonated form outnumbers the acid by over 100 to 1.
- acetic acid, holding their protons || That is the picture below the pKa, where protons are abundant.
- an even mixture of both || The even split happens only at pH = pKa, which is 4.76 here.
- neither, since acetic acid is destroyed above its pKa || Nothing is destroyed, and the molecule simply hands over a proton and can take it back.
:::

:::{chem-mcq}
Acid X has pKa 3 and acid Y has pKa 8. Which statement is right?
* X is the stronger acid, giving up its proton at a lower pH || Lower pKa means a larger Ka: X is half-dissociated already at pH 3, while Y stays mostly protonated until pH 8.
- Y is the stronger acid, since bigger numbers mean stronger || pKa is a negative logarithm, so the scale runs backwards, like pH itself.
- They are equally strong, just active at different pH || Strength is what pKa measures, and these two differ a hundred-thousand-fold in Ka.
- X is stronger only in strong solutions || Concentration changes how much acid there is, not how readily each molecule donates.
:::

:::{chem-mcq}
You want a buffer to hold a solution at pH 7.4. The best pKa to pick is:
- 3.5 || More than three units away, so the protonated partner would be all but gone at pH 7.4.
- 6.1 || Bicarbonate manages at this pKa in blood, but only because lungs and kidneys keep restocking it. A solution in a flask has no such help.
* 7.2 || Closest to the target pH, so both partners stay abundant and the buffer resists pushes in either direction.
- 9.2 || Nearly two units away, so the deprotonated partner would dominate 60-fold before you even start.
:::

:::{chem-mcq}
You sprint for a bus. Lactic acid enters your blood, and within seconds you are breathing harder. The faster breathing helps because it:
* vents CO₂, pulling the bicarbonate equilibrium towards CO₂ and consuming H⁺ || Draining one end of CO₂ + H₂O ⇌ H⁺ + HCO₃⁻ makes the reaction run left, mopping up the added protons.
- blows the lactic acid out in your breath || Lactic acid is not a gas, and only CO₂ leaves by the lungs.
- brings in extra oxygen, which neutralises the acid || Oxygen is for energy production, and it neither donates nor accepts protons here.
- cools the blood, slowing acid production || The relief comes from the equilibrium shift, not from cooling.
:::
