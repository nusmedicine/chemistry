# Water, acids, bases, and buffers

Your arterial blood holds its pH between 7.35 and 7.45 — through sleep, sprints, and every meal you have ever eaten. Pure water sits at 7.0, and if your blood ever matched it, you would be in intensive care. This chapter is about the chemistry that pins blood pH to that narrow band, and about why the same chemistry decides where a swallowed aspirin gets absorbed.

## Learning objectives

By the end of this chapter you can:

1. Convert between pH and hydrogen ion concentration, and explain what one pH unit means.
2. Identify conjugate acid–base pairs and distinguish strong from weak acids.
3. Use p*K*{sub}`a` to compare acids and predict whether a molecule is ionised at a given pH.
4. Apply the Henderson–Hasselbalch equation to buffers and to drug ionisation.
5. Explain how a buffer resists pH change, over what range it works, and why the bicarbonate system outperforms its p*K*{sub}`a`.

## The pH scale hides enormous numbers

Hydrogen ion concentrations in the body span about six orders of magnitude, so chemists compress them onto a logarithm:

$$
\mathrm{pH} = -\log_{10}[\mathrm{H^+}]
$$

Two consequences follow. First, small pH differences are large concentration differences: one pH unit is a tenfold change in $[\mathrm{H^+}]$, so stomach acid at pH 1.5 (about 30 mmol/L of $\mathrm{H^+}$) is nearly a million times more acidic than blood at pH 7.4 (about 40 *nano*mol/L). Second, the scale runs backwards — more acid means a lower number. A fall from pH 7.4 to 7.1 sounds small; it is a doubling of hydrogen ion concentration.

:::{figure} figures/ph-scale.svg
:alt: A pH number line from 0 to 14 marking gastric acid at pH 1.5 to 2, typical urine at 6, pure water at 7, arterial blood highlighted in a narrow band at 7.35 to 7.45, and pancreatic secretions at 8.3.
The pH of body fluids. Arterial blood occupies the amber strip — a band spanning just 0.1 pH units.
:::

Water itself supplies the baseline. A tiny fraction of water molecules is always dissociated ($\mathrm{H_2O \rightleftharpoons H^+ + OH^-}$), and in pure water that leaves $[\mathrm{H^+}]$ near $10^{-7}$ mol/L — pH 7, the neutral point. Every acid–base event in the body happens against that dilute background.

## Acids donate protons; bases accept them

An acid is a proton ($\mathrm{H^+}$) donor; a base is a proton acceptor. When an acid HA gives up its proton, what remains — $\mathrm{A^-}$ — can take the proton back, so every acid is paired with a base. The two are called a **conjugate pair**: $\mathrm{HA}$ and $\mathrm{A^-}$, lactic acid and lactate, $\mathrm{NH_4^+}$ and ammonia.

Strong acids (the HCl in your stomach) donate essentially every proton and are spent in one direction. The acids that matter everywhere else in physiology are **weak**: they dissociate partially, and the reaction runs in both directions at once,

$$
\mathrm{HA \rightleftharpoons H^+ + A^-}
$$

settling into a dynamic balance in which the forward and reverse rates are equal. Chapter 6 treats this idea — equilibrium — properly; here you need only the fact that the balance point is a fixed, measurable property of each acid. It is written as an equilibrium constant:

$$
K_\mathrm{a} = \frac{[\mathrm{H^+}][\mathrm{A^-}]}{[\mathrm{HA}]}
$$

A large $K_\mathrm{a}$ means the acid readily lets go of its proton.

## pKa is the acid's fingerprint

$K_\mathrm{a}$ values are as unwieldy as $[\mathrm{H^+}]$ values, so they get the same treatment: p*K*{sub}`a` $= -\log_{10} K_\mathrm{a}$. The lower the p*K*{sub}`a`, the stronger the acid. More usefully, **p*K*{sub}`a` is the pH at which the acid is exactly half dissociated** — half HA, half $\mathrm{A^-}$. Below that pH, protons are abundant and the acid stays protonated; above it, the acid gives its proton up.

| Acid | Conjugate base | p*K*{sub}`a` | Where you meet it |
| --- | --- | --- | --- |
| Aspirin | aspirin anion | 3.5 | the medicine cabinet |
| Lactic acid | lactate | 3.9 | burning muscles in a sprint |
| Acetic acid | acetate | 4.76 | vinegar |
| Carbonic acid ($\mathrm{CO_2 + H_2O}$) | bicarbonate | 6.1 (apparent) | fizzy drinks — and blood |
| Dihydrogen phosphate | hydrogen phosphate | 6.8 | inside cells; urine |
| Lidocaine-H⁺ | lidocaine | 7.9 | the dentist's injection |
| Ammonium | ammonia | 9.2 | urine |

Bases appear in this table too: for a base like lidocaine, the p*K*{sub}`a` quoted is that of its conjugate acid, the protonated form. One scale covers both.

## Henderson–Hasselbalch: one equation, most of this chapter

Take the $K_\mathrm{a}$ expression, take logarithms of both sides, and rearrange. Nothing deeper is involved:

$$
\mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}
$$

The equation is a see-saw with the p*K*{sub}`a` at its pivot. When pH equals p*K*{sub}`a`, the log term is zero and the two forms are balanced. Each pH unit above the p*K*{sub}`a` multiplies the deprotonated share tenfold; each unit below multiplies the protonated share tenfold.

:::{note} Worked example: bicarbonate in blood
**How much bicarbonate is there per dissolved CO₂ molecule in normal blood?** (pH 7.4, apparent p*K*{sub}`a` 6.1.)

$$
\log_{10}\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]} = 7.4 - 6.1 = 1.3
\qquad\Rightarrow\qquad
\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]} = 10^{1.3} \approx 20
$$

Blood carries about twenty bicarbonate ions for every dissolved CO₂.

A common error is writing the ratio upside down, $10^{6.1-7.4}$, which concludes that blood is mostly CO₂. Check the direction before computing: blood pH is *above* the p*K*{sub}`a`, so the *deprotonated* form (bicarbonate) must dominate.
:::

Most drugs are weak acids or weak bases, so the same see-saw decides how ionised a drug is in each body compartment — and ionised molecules, carrying charge, cross lipid membranes poorly. Aspirin, a weak acid:

:::{chem-ionisation} aspirin
:pka: 3.5
:kind: acid
:::

At stomach pH (about 1.5) aspirin is almost entirely un-ionised — free to diffuse across the stomach lining. At blood pH the balance has swung nearly 8000-fold the other way, and the absorbed aspirin is held in the blood as its anion. This one-way valve is called **ion trapping**. Your kidneys run the same valve deliberately: ammonia ($\mathrm{NH_3}$) diffuses into acidic urine, picks up a proton to become $\mathrm{NH_4^+}$, and the charged form cannot diffuse back — so the acid your body needs to dispose of leaves in the urine. Chapter 17 returns to ion trapping for drugs.

The see-saw runs in reverse for weak bases:

:::{chem-ionisation} lidocaine
:pka: 7.9
:kind: base
:::

At normal tissue pH (7.4), roughly a quarter of lidocaine — the dentist's local anaesthetic — is in its membrane-crossing neutral form. In infected tissue, where inflammation drops the pH towards 6.5, that fraction falls below 4%: the injection numbs almost nothing, and the infection is drained instead.

## Buffers: resisting the inevitable

Metabolism is an acid factory — CO₂ from every cell, lactic acid from exercising muscle, ketoacids between meals. Yet blood pH barely moves. The reason is the **buffer**: a mixture of a weak acid and its conjugate base in the same solution.

The mechanism needs no new chemistry. Added $\mathrm{H^+}$ is absorbed by the base ($\mathrm{A^- + H^+ \rightarrow HA}$); added alkali is neutralised by the acid ($\mathrm{HA + OH^- \rightarrow A^- + H_2O}$). Either way, the disturbance is converted into a small shift in the $[\mathrm{A^-}]/[\mathrm{HA}]$ ratio — and Henderson–Hasselbalch says a small shift in that ratio is a small shift in pH.

A buffer only works while both partners are present in quantity. Once the ratio passes about 10:1 in either direction — one pH unit either side of the p*K*{sub}`a` — the minority partner is nearly exhausted and resistance collapses:

:::{chem-titration} acetic acid
:pka: 4.76
:::

The flat stretch of the curve is the buffer at work: base pours in, pH creeps. The shaded band is the effective range, p*K*{sub}`a` ± 1. At the curve's flattest point — half-equivalence — pH equals p*K*{sub}`a`. Beyond the band the curve turns vertical: the buffer is spent, and each drop of base lands on an undefended solution. Dragging the p*K*{sub}`a` slider moves the whole geometry with it.

:::{note} Worked example: phosphate inside cells
**Intracellular pH is about 7.0 and phosphate's relevant p*K*{sub}`a` is 6.8. What is the ratio of $\mathrm{HPO_4^{2-}}$ to $\mathrm{H_2PO_4^-}$?**

$10^{7.0 - 6.8} = 10^{0.2} \approx 1.6$. The two forms are nearly balanced — phosphate sits close to its p*K*{sub}`a` at intracellular pH, which is where a buffer is strongest. Phosphate does real buffering work inside cells and in urine, but its plasma concentration (about 1 mmol/L) is too low to defend the blood.
:::

## The bicarbonate system: a mediocre buffer with excellent connections

By the p*K*{sub}`a` ± 1 rule, bicarbonate should be a poor buffer for blood: its apparent p*K*{sub}`a` of 6.1 lies 1.3 units below plasma pH, and the 20:1 ratio you computed above is lopsided. It is nonetheless the body's principal extracellular buffer, because neither partner is trapped in the solution:

$$
\mathrm{CO_2 + H_2O \rightleftharpoons H_2CO_3 \rightleftharpoons H^+ + HCO_3^-}
$$

This is the same reaction that gives soda water its sharp taste; in blood it runs under management. The acid partner is dissolved CO₂, and your lungs adjust it within seconds — climb a flight of stairs and you breathe harder, draining the left-hand side and pulling $\mathrm{H^+}$ back into water. The base partner is bicarbonate, and your kidneys regenerate or excrete it over hours to days. A buffer in a stoppered flask can only redistribute what it holds; bicarbonate is an *open* system with a vent and a refill line. That plumbing, not the chemistry alone, is what makes it work at pH 7.4.

The two numbers on a blood gas report — $P\mathrm{CO_2}$ and $[\mathrm{HCO_3^-}]$ — are the two sides of this equation, read as the respiratory and metabolic contributions to pH.

## Why this matters for medicine

- **Holding blood pH steady.** Lungs (fast, CO₂) and kidneys (slow, bicarbonate and ammonium) defend the 7.35–7.45 band; every acid–base disturbance you will meet is a movement in the Henderson–Hasselbalch equation.
- **Exercise.** A sprint floods the blood with lactic acid; bicarbonate absorbs the protons and the extra CO₂ leaves through faster breathing — homeostasis doing arithmetic on a ratio.
- **Stomach acid and antacids.** The stomach holds pH near 1.5 with a strong acid; an antacid tablet is a weak base neutralising part of it — the same conjugate-pair chemistry in a chewable form.
- **Where medicines are absorbed.** Weak-acid drugs such as aspirin and ibuprofen cross membranes where pH is low; weak bases where pH is high. Ion trapping holds each on the far side.
- **Why a dental injection can fail near an infection.** Local anaesthetics are weak bases; infected tissue is acidic, so the membrane-crossing neutral form nearly vanishes.

## Check your understanding

**1. A pH fall from 7.40 to 7.10 means the hydrogen ion concentration has:**

- **A.** roughly halved
- **B.** roughly doubled
- **C.** increased tenfold
- **D.** barely changed, because blood is buffered

:::{dropdown} Answer
**B.** The change is 0.3 pH units and $10^{0.3} \approx 2$, so $[\mathrm{H^+}]$ has doubled (from about 40 to about 80 nmol/L). A tempts by reading the falling number as falling acidity — the scale runs backwards. C would need a full pH unit. D confuses the buffer's job (slowing the change) with the meaning of the measurement: by the time pH reads 7.10, the doubling has happened.
:::

**2. Aspirin has p*K*{sub}`a` 3.5. In stomach fluid at pH 1.5, most aspirin molecules are:**

- **A.** ionised, so they stay in the stomach fluid
- **B.** un-ionised, so they can diffuse across the stomach lining
- **C.** half ionised and half not
- **D.** fully dissociated, like a strong acid

:::{dropdown} Answer
**B.** Stomach pH is two units *below* the p*K*{sub}`a`, so the protonated, uncharged form outnumbers the anion by about 100:1 — and uncharged molecules cross lipid membranes. A has the see-saw direction reversed. C only holds when pH equals p*K*{sub}`a`. D describes HCl, not a weak acid: weak acids never fully dissociate.
:::

**3. You want a buffer to hold a solution at pH 7.4. The best choice has a p*K*{sub}`a` of:**

- **A.** 3.5
- **B.** 6.1
- **C.** 7.2
- **D.** 9.2

:::{dropdown} Answer
**C.** A buffer is strongest with both partners abundant, which happens within about one unit of its p*K*{sub}`a` — and 7.2 sits closest to 7.4. B tempts because bicarbonate (p*K*{sub}`a` 6.1) buffers blood at this pH, but it manages that only because lungs and kidneys keep restocking it; a solution in a flask has no such plumbing. A and D are so far from 7.4 that one partner is essentially used up before the buffer starts.
:::

**4. You sprint for a bus, lactic acid enters your blood, and you breathe harder. The faster breathing helps because it:**

- **A.** blows off CO₂, pulling the bicarbonate equation towards CO₂ and consuming H⁺
- **B.** removes lactic acid directly in the exhaled air
- **C.** brings in extra oxygen, which neutralises the acid
- **D.** makes the kidneys excrete acid faster

:::{dropdown} Answer
**A.** Venting CO₂ drains one end of $\mathrm{CO_2 + H_2O \rightleftharpoons H^+ + HCO_3^-}$, so the reaction runs leftward and consumes protons — pH recovers within seconds. B fails because lactic acid is not volatile; only CO₂ leaves by breath. C confuses oxygen's job (making energy) with acid–base chemistry; oxygen neutralises nothing. D is a real mechanism but the wrong timescale — kidneys take hours to days, and the bus is gone by then.
:::

**5. Urine is acidic (pH around 5–6). Ammonia ($\mathrm{NH_3}$, p*K*{sub}`a` of $\mathrm{NH_4^+}$ = 9.2) that diffuses into it is:**

- **A.** protonated to $\mathrm{NH_4^+}$ and trapped, then excreted
- **B.** unchanged, because ammonia is not an acid or a base
- **C.** able to diffuse back into the blood freely
- **D.** converted into urea by the acid

:::{dropdown} Answer
**A.** Urine pH is far below 9.2, so almost every ammonia molecule picks up a proton — and the charged $\mathrm{NH_4^+}$ cannot cross membranes back into the blood. This is ion trapping working for you: each trapped $\mathrm{NH_4^+}$ carries away a proton. B is wrong because ammonia is a base (a proton acceptor). C describes the *neutral* form only. D belongs to the liver — urea is made there, not by urine chemistry.
:::
