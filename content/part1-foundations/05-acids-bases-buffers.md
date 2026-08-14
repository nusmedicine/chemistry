# Water, acids, bases, and buffers

Your arterial blood holds its pH between 7.35 and 7.45 — for every heartbeat of your life. Pure water sits at 7.0, and if your blood ever matched it, you would be in intensive care. This chapter is about the chemistry that pins blood pH to that narrow band, and about why the same chemistry decides where a swallowed drug gets absorbed.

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

Two consequences follow. First, small pH differences are large concentration differences: one pH unit is a tenfold change in $[\mathrm{H^+}]$, so gastric acid at pH 1.5 (about 30 mmol/L of $\mathrm{H^+}$) is nearly a million times more acidic than blood at pH 7.4 (about 40 *nano*mol/L). Second, the scale runs backwards — more acid means a lower number. Both trip students up on ward rounds: a fall from pH 7.4 to 7.1 sounds trivial and is in fact a doubling of hydrogen ion concentration.

:::{figure} figures/ph-scale.svg
:alt: A pH number line from 0 to 14 marking gastric acid at pH 1.5 to 2, typical urine at 6, pure water at 7, arterial blood highlighted in a narrow band at 7.35 to 7.45, and pancreatic secretions at 8.3.
The pH of body fluids. Arterial blood occupies a band narrower than the dot marking it — the amber strip spans just 0.1 pH units.
:::

Water itself supplies the baseline. A tiny fraction of water molecules is always dissociated ($\mathrm{H_2O \rightleftharpoons H^+ + OH^-}$), and in pure water at 37 °C that leaves $[\mathrm{H^+}]$ near $10^{-7}$ mol/L — pH 7, the neutral point. Everything in this chapter is a tug-of-war fought in that dilute background.

## Acids donate protons; bases accept them

An acid is a proton ($\mathrm{H^+}$) donor; a base is a proton acceptor. When an acid HA gives up its proton, what remains — $\mathrm{A^-}$ — can take the proton back, so every acid is paired with a base. The two are called a **conjugate pair**: $\mathrm{HA}$ and $\mathrm{A^-}$, lactic acid and lactate, $\mathrm{NH_4^+}$ and ammonia.

Strong acids (HCl in your stomach) donate essentially every proton and are spent in one direction. The acids that matter everywhere else in physiology are **weak**: they dissociate partially, and the reaction runs in both directions at once,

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

| Acid | Conjugate base | p*K*{sub}`a` | Where you will meet it |
| --- | --- | --- | --- |
| Aspirin | aspirin anion | 3.5 | drug absorption |
| Lactic acid | lactate | 3.9 | sepsis, exercise |
| Acetic acid | acetate | 4.76 | the classic teaching example |
| Carbonic acid ($\mathrm{CO_2 + H_2O}$) | bicarbonate | 6.1 (apparent) | the blood buffer |
| Dihydrogen phosphate | hydrogen phosphate | 6.8 | intracellular and urinary buffering |
| Lidocaine-H⁺ | lidocaine | 7.9 | local anaesthesia |
| Ammonium | ammonia | 9.2 | renal acid excretion |

Notice that bases appear in this table too, wearing a disguise: for a base like lidocaine, the p*K*{sub}`a` quoted is that of its conjugate acid (the protonated form). One scale covers both.

## Henderson–Hasselbalch: one equation, most of this chapter

Take the $K_\mathrm{a}$ expression, take logarithms of both sides, and rearrange. Nothing deeper is involved:

$$
\mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}
$$

Read it as a see-saw. When the pH equals the p*K*{sub}`a`, the log term is zero and the two forms are balanced. Each pH unit above the p*K*{sub}`a` multiplies the deprotonated share tenfold; each unit below multiplies the protonated share tenfold.

:::{note} Worked example — with the usual wrong turn
**How much bicarbonate is there per dissolved CO₂ molecule in normal blood?** (pH 7.4, apparent p*K*{sub}`a` 6.1.)

$$
\log_{10}\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]} = 7.4 - 6.1 = 1.3
\qquad\Rightarrow\qquad
\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]} = 10^{1.3} \approx 20
$$

Blood carries about twenty bicarbonate ions for every dissolved CO₂.

The classic mistake is writing the ratio upside down, $10^{6.1-7.4}$, and concluding the blood is mostly CO₂. Sanity-check the direction before computing: blood pH is *above* the p*K*{sub}`a`, so the *deprotonated* form (bicarbonate) must dominate.
:::

Because most drugs are weak acids or weak bases, the same see-saw decides how ionised a drug is in each body compartment — and ionised molecules, carrying charge, cross lipid membranes poorly. Try it yourself:

:::{chem-ionisation} aspirin
:pka: 3.5
:kind: acid
:::

Set the slider to stomach pH (about 1.5) and aspirin is almost entirely un-ionised — free to diffuse across the gastric mucosa. At plasma pH the balance has swung nearly 8000-fold the other way, and the absorbed aspirin is trapped in the blood as its anion. Pharmacologists call this **ion trapping**, and chapter 17 builds on it.

The same logic runs in reverse for weak bases:

:::{chem-ionisation} lidocaine
:pka: 7.9
:kind: base
:::

At normal tissue pH (7.4), roughly a quarter of lidocaine is in its membrane-crossing neutral form. In an abscess, where inflammation drops the pH towards 6.5, that fraction falls below 4% — which is why injecting local anaesthetic into infected tissue numbs almost nothing, and why the abscess gets drained instead.

## Buffers: resisting the inevitable

Metabolism is an acid factory — CO₂, lactic acid, ketoacids, sulphuric acid from protein turnover. Yet blood pH barely moves. The reason is the **buffer**: a mixture of a weak acid and its conjugate base in the same solution.

The mechanism needs no new chemistry. Added $\mathrm{H^+}$ is absorbed by the base ($\mathrm{A^- + H^+ \rightarrow HA}$); added alkali is neutralised by the acid ($\mathrm{HA + OH^- \rightarrow A^- + H_2O}$). Either way, the disturbance is converted into a small shift in the $[\mathrm{A^-}]/[\mathrm{HA}]$ ratio — and Henderson–Hasselbalch says a small shift in that ratio is a small shift in pH.

A buffer only works while both partners are present in quantity. Once the ratio passes about 10:1 in either direction — one pH unit either side of the p*K*{sub}`a` — the minority partner is nearly exhausted and resistance collapses. Watch it happen:

:::{chem-titration} acetic acid
:pka: 4.76
:::

The flat stretch of the curve is the buffer at work: base pours in, pH creeps. The shaded band is the effective range, p*K*{sub}`a` ± 1. At the curve's flattest point — half-equivalence — pH equals p*K*{sub}`a`, which is also how p*K*{sub}`a` values are measured. Beyond the band the curve turns vertical: the buffer is spent, and each drop of base lands on an undefended solution. Drag the p*K*{sub}`a` slider and the whole geometry follows.

:::{note} Worked example — phosphate in the cell
**Intracellular pH is about 7.0 and phosphate's relevant p*K*{sub}`a` is 6.8. What is the ratio of $\mathrm{HPO_4^{2-}}$ to $\mathrm{H_2PO_4^-}$?**

$10^{7.0 - 6.8} = 10^{0.2} \approx 1.6$. The two forms are nearly balanced — phosphate sits close to its p*K*{sub}`a` at intracellular pH, which is exactly where a buffer is strongest. Phosphate is a workhorse buffer inside cells and in urine, but its plasma concentration (about 1 mmol/L) is too low for it to defend the blood.
:::

## The bicarbonate system: a mediocre buffer with excellent connections

Judged by the p*K*{sub}`a` ± 1 rule, bicarbonate should be a poor buffer for blood: its apparent p*K*{sub}`a` of 6.1 lies 1.3 units below plasma pH, and the 20:1 ratio you computed above is lopsided. Yet it is the body's principal extracellular buffer. The reason is that neither partner is trapped in the solution:

$$
\mathrm{CO_2 + H_2O \rightleftharpoons H_2CO_3 \rightleftharpoons H^+ + HCO_3^-}
$$

The acid partner is dissolved CO₂, and the lungs adjust it within minutes — breathe faster and the left-hand side drains away, pulling $\mathrm{H^+}$ into water. The base partner is bicarbonate, and the kidneys regenerate or excrete it over hours to days. A laboratory buffer is a closed bottle that can only redistribute what it holds; bicarbonate is an *open* system with a vent and a refill line. Physiology, not chemistry, is what promotes it from mediocre to superb.

This is also why the two numbers on every blood gas — $P\mathrm{CO_2}$ and $[\mathrm{HCO_3^-}]$ — are read as the respiratory and metabolic sides of one equation. Acid–base disorders and their compensation are Year 1 physiology; the chemistry above is all you need to follow them.

## Why this matters for medicine

- **Blood gas interpretation.** pH, $P\mathrm{CO_2}$ and bicarbonate are linked by Henderson–Hasselbalch; every acidosis or alkalosis you will ever classify is a movement in that equation.
- **Diabetic ketoacidosis.** Ketoacids (p*K*{sub}`a` ≈ 3.6–3.8) are fully dissociated at any body pH, so each molecule delivers a proton; bicarbonate falls as it soaks them up, and the patient breathes deeply to vent CO₂ — the open system compensating in real time.
- **Drug absorption and distribution.** Weak-acid drugs cross membranes where pH is low; weak bases where pH is high. Ion trapping concentrates basic drugs in acidic compartments (stomach, abscesses, urine).
- **Overdose management.** Alkalinising the urine traps salicylate as its anion in the tubular fluid, speeding excretion — Henderson–Hasselbalch used as a treatment.
- **Local anaesthetics in infected tissue** fail for the p*K*{sub}`a` reasons above; drainage and regional blocks exist partly because of this equation.

## Check your understanding

:::{dropdown} 1. A patient's pH falls from 7.40 to 7.10. By what factor has $[\mathrm{H^+}]$ changed?
The change is 0.3 pH units, and $10^{0.3} \approx 2$: hydrogen ion concentration has **doubled** (from about 40 to about 80 nmol/L). A "small" pH change is nothing of the sort.
:::

:::{dropdown} 2. Ibuprofen is a weak acid, p*K*{sub}`a` 4.9. Is it more ionised in gastric fluid (pH 1.5) or in the ileum (pH 7.5), and where does the un-ionised form dominate?
In gastric fluid, pH is 3.4 units *below* the p*K*{sub}`a`, so the protonated, un-ionised form dominates by about $10^{3.4}$ — over 99.9%. In the ileum, pH is 2.6 units *above* the p*K*{sub}`a`, so the ionised anion dominates by about 400:1. The un-ionised, membrane-permeant form rules the stomach. (Most absorption still happens in the small intestine — its surface area wins — but the chemistry favours the gastric side per unit area.)
:::

:::{dropdown} 3. You need a buffer to hold a bacterial culture at pH 7.4. Which p*K*{sub}`a` would you choose: 3.5, 6.1, 7.2, or 9.2?
7.2 — the closest to the target pH, keeping both partners abundant. A buffer more than one unit from its p*K*{sub}`a` has already spent most of one partner. (Bicarbonate's 6.1 works in blood only because lungs and kidneys keep restocking it; your culture flask has neither.)
:::

:::{dropdown} 4. In a ketoacidotic patient, pH is 7.1. What is the bicarbonate-to-CO₂ ratio, and how does rapid breathing help?
$10^{7.1-6.1} = 10$, down from the healthy 20:1. Rapid, deep (Kussmaul) breathing lowers dissolved CO₂; by Henderson–Hasselbalch, shrinking the denominator pushes pH back up even while bicarbonate is being consumed. The lungs are performing arithmetic on the ratio.
:::

:::{dropdown} 5. Amphetamine is a weak base, p*K*{sub}`a` 9.9. Predict the effect of acidifying the urine on its excretion.
Urinary acid protonates the amphetamine that is filtered or secreted into tubular fluid; the charged $\mathrm{BH^+}$ form cannot diffuse back across the tubular membrane and is excreted — ion trapping again. Acidifying the urine therefore speeds amphetamine clearance. (The manoeuvre is rarely used clinically — the acid load carries its own risks — but the prediction is exam-grade Henderson–Hasselbalch.)
:::
