# Equilibrium

:::{chem-bridge} chapters 4 and 5
Reversible reactions run forwards and backwards at once, and concentration measures how much of each substance is present. Put together, the two raise a question: where does a reaction that runs both ways end up? That resting point is equilibrium, this chapter's subject.
:::

## Learning objectives

By the end of this chapter you can:

1. Describe a dynamic equilibrium and explain why nothing visible changes at one.
2. Read an equilibrium constant *K* as the position of a balance, and use it to find a resting concentration.
3. Predict which way an equilibrium shifts when it is disturbed.
4. Explain why an open system can keep an equilibrium permanently out of reach.

## Two-way traffic that adds up to stillness

A capped bottle of sparkling water keeps its fizz for years, yet the same drink, uncapped, is flat by tomorrow. Nothing in the liquid changed when the cap came off. What changed is which balance the drink was allowed to reach.

Inside the capped bottle, CO₂ crosses the liquid surface both ways every moment: gas molecules dissolve into the drink, dissolved molecules escape into the headspace. When the two rates are equal, the amounts on each side stop changing, while individual molecules keep crossing constantly. This is a **dynamic equilibrium**, and the apparent stillness is two busy processes cancelling.

## The equilibrium constant

Where the balance settles is a fixed property of each reaction. For the simplest case,

$$
\mathrm{A \rightleftharpoons B}
\qquad
K = \frac{[\mathrm{B}]}{[\mathrm{A}]}\ \text{at rest}
$$

The square brackets mean concentration, in whatever unit both are measured in, since only their ratio enters. *K*, the **equilibrium constant**, does not depend on how much material there is or where it started. At a given temperature, the resting ratio always comes out the same. Start with pure A or pure B and the mixture converts its way to the same proportions:

:::{figure} figures/approach-equilibrium.svg
:alt: Amounts of A and B against time. Starting from pure A, the amount of A falls and B rises, both levelling off at one part A to two parts B. A shaded region marks equilibrium, labelled: amounts steady, exchange continues.
Starting from pure A with K = 2, the mixture converts until B outnumbers A two to one, then holds there, still trading both ways.
:::

A large *K* means the balance rests far to the right (mostly products), and a small *K* far to the left. Every reversible reaction has its own *K*, measured once and tabulated forever. The most medically important family of these constants belongs to acids, and the acid–base chapter is built on them.

:::{note} Worked example: reading K
**A reaction A ⇌ B has K = 2. A mixture at rest contains [A] = 3 mmol/L. What is [B]?**

At rest, $[\mathrm{B}] = K \times [\mathrm{A}] = 2 \times 3 = 6$ mmol/L.

Two things K did *not* say. It says nothing about totals, since a resting mixture with [A] = 50 and [B] = 100 mmol/L satisfies the same K. And it is not an amount: reading K = 2 as "2 mmol/L of B" mistakes a unit-free ratio for a concentration.
:::

## Pushing on an equilibrium

Disturb a mixture at equilibrium and it responds in a fixed way: **it converts material in whichever direction undoes part of the disturbance**, until the resting ratio is restored. This is Le Chatelier's principle. Push it yourself:

:::{chem-lechatelier}
:::

Add extra A and the mixture turns some of it into B. Siphon off B and the mixture replaces part of what was taken. The amounts change; the ratio at rest does not. *K* is untouched by pushing, and only temperature can change it.

The flat drink is this principle running to completion. With the cap off, escaped CO₂ drifts away instead of accumulating above the liquid, so the return traffic never builds up. The mixture keeps converting dissolved CO₂ into lost gas, undoing a loss that never stops, until the drink is flat. **An open system can hold an equilibrium permanently out of reach**, and the reaction keeps running towards a balance it never meets. The body holds one of its own balances permanently open on purpose, and the acid–base chapter shows how.

## Where this leads

- **Blood pH.** The body's most tightly held number is set by acid–base balances, and chapter 8 applies these tools to them directly.
- **Oxygen delivery.** Haemoglobin binding O₂ rests at different balance points in the lungs and in the tissues, loading where O₂ is abundant and unloading where it is scarce: Le Chatelier riding the bloodstream, which physiology takes up.
- **Drugs bind by equilibrium.** A drug on its receptor is an A ⇌ B balance, and dose sets how far it shifts. Chapters 18 and 19 start there.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
A sealed bottle of sparkling water has sat untouched for a month. At the liquid surface:
- all movement stopped once equilibrium was reached || Molecules never stop, and only the *net* change is zero.
* CO₂ is dissolving and escaping at equal rates || Equilibrium is two-way traffic in balance, and the amounts are steady precisely because both directions keep running.
- CO₂ is slowly escaping, so the bottle will go flat || A sealed bottle is a closed system, so nothing accumulates or drains and the balance holds indefinitely.
- CO₂ is dissolving until the liquid is saturated || Saturation was reached long ago, and a month is far past the settling time.
:::

:::{chem-mcq}
A mixture of A ⇌ B rests at its equilibrium ratio. You add extra A. The mixture will:
* convert some of the added A into B until the resting ratio is restored || The disturbance is partly undone, since amounts change but the ratio at rest returns to the same K.
- convert B into A, since there is now more A || That would push the ratio further from its resting point, not back towards it.
- stay exactly as it is, since equilibrium means no further change || Equilibrium is a ratio, not a truce. Disturb it and conversion resumes until the ratio is restored.
- change its equilibrium constant to match the new amounts || K is fixed at a given temperature, and amounts adjust to K rather than the reverse.
:::

:::{chem-mcq}
A reaction A ⇌ B rests with [A] = 2 mmol/L and [B] = 6 mmol/L. Its equilibrium constant is:
- 12 || That multiplies the two concentrations, and K is the ratio of B to A.
- 4 || That subtracts them, and K compares by division rather than difference.
* 3 || K = [B]/[A] = 6 ÷ 2, so B outnumbers A three to one at rest. It is a ratio with no units, and any amount of resting mixture gives the same 3.
- 0.33 || That is [A]/[B], upside down. Products go on top.
:::

:::{chem-mcq}
An opened bottle goes flat, and stays flat, because:
- the equilibrium constant falls to zero in open air || K is a property of the reaction and temperature, not of the container.
- CO₂ reacts with the oxygen of the air || CO₂ is already fully burnt carbon, and air leaves it untouched.
- the drink warms up, and warm liquids hold no gas || Warmth shifts the balance somewhat, but a sealed warm bottle still keeps its fizz, so the open top is the difference.
* escaped CO₂ drifts away, so the balance is never reached || Return traffic cannot build up in open air, and conversion keeps draining dissolved CO₂ until none is left.
:::

:::{chem-mcq}
Which of these can change a reaction's equilibrium constant K?
* a change in temperature || K is fixed *at a given temperature*, and heating or cooling moves the balance point itself.
- adding more starting material || The amounts shift until the same resting ratio returns, and K is untouched.
- continuously removing a product || That drags the reaction forwards towards a balance it never reaches, and the constant itself never moves.
- stirring the mixture vigorously || Stirring speeds mixing, and the balance point is indifferent to it.
:::
