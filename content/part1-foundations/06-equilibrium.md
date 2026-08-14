# Equilibrium

A capped bottle of sparkling water keeps its fizz for years. Open it, and the same drink is flat by tomorrow. The liquid did not change when the cap came off — what changed is which chemical balance it was allowed to reach. This chapter is about those balances: what they are, where they sit, and what happens when they are pushed.

Chapter 4 introduced reversible reactions, running forwards and backwards at once; chapter 5 gave concentration as the measure of how much is present. This chapter combines the two: a reversible reaction left alone settles at a fixed ratio of concentrations, and defends that ratio when disturbed.

## Learning objectives

By the end of this chapter you can:

1. Describe a dynamic equilibrium and explain why nothing visible changes at one.
2. Read an equilibrium constant *K* as the position of a balance.
3. Predict which way an equilibrium shifts when it is disturbed.
4. Explain why an open system can keep an equilibrium permanently out of reach.

## Two-way traffic that adds up to stillness

Most reactions run in both directions at once. Inside a capped bottle, CO₂ crosses the liquid surface both ways every moment: gas molecules dissolve into the drink, dissolved molecules escape into the headspace. When the two rates are equal, the amounts on each side stop changing — while individual molecules keep crossing constantly. This is a **dynamic equilibrium**.

Nothing about the stillness is inert. Stillness at equilibrium is two busy processes cancelling.

## The equilibrium constant

Where the balance settles is a fixed property of each reaction. For the simplest case,

$$
\mathrm{A \rightleftharpoons B}
\qquad
K = \frac{[\mathrm{B}]}{[\mathrm{A}]}\ \text{at rest}
$$

The square brackets mean concentration in mol/L — chapter 5's unit, now doing its main job. *K* — the **equilibrium constant** — does not depend on how much material there is or where it started; at a given temperature, the resting ratio always comes out the same. Start with pure A or pure B and the mixture converts its way to the same proportions:

:::{figure} figures/approach-equilibrium.svg
:alt: Amounts of A and B against time. Starting from pure A, the amount of A falls and B rises, both levelling off at one part A to two parts B. A shaded region marks equilibrium, labelled: amounts steady, exchange continues.
Starting from pure A with K = 2, the mixture converts until B outnumbers A two to one — then holds there, still trading both ways.
:::

A large *K* means the balance rests far to the right (mostly products); a small *K*, far to the left. Every reversible reaction carries its own *K*, measured once and tabulated forever. The most medically important family of these constants belongs to acids, and chapter 7 is built on them.

## Pushing on an equilibrium

Disturb a mixture at equilibrium and it responds in a fixed way: **it converts material in whichever direction undoes part of the disturbance**, until the resting ratio is restored. This is Le Chatelier's principle. Push it yourself:

:::{chem-lechatelier}
:::

Add extra A and the mixture turns some of it into B; siphon off B and the mixture replaces part of what was taken. The amounts change; the ratio at rest does not. *K* is untouched by pushing — only temperature can change *K* itself.

The flat drink is this principle running to completion. With the cap off, escaped CO₂ drifts away instead of accumulating above the liquid, so the return traffic never builds up — and the equilibrium chases the loss, converting dissolved CO₂ into lost gas until the drink is flat. **An open system can hold an equilibrium permanently out of reach**, and the reaction keeps running towards a balance it never meets. The body, it will turn out, uses exactly this trick on purpose.

## Why this matters for medicine

Three previews of later chapters:

- **Blood pH is a guarded equilibrium.** The body's most closely defended number is set by acid–base balances — chapter 7 applies this chapter's tools to them directly.
- **Oxygen delivery is a travelling equilibrium.** Haemoglobin binding O₂ rests at different balance points in the lungs and in the tissues — loading where O₂ is abundant, unloading where it is scarce, Le Chatelier riding the bloodstream.
- **Drugs bind by equilibrium.** A drug on its receptor is an A ⇌ B balance; dose sets how far it shifts. Chapters 17 and 18 build on exactly this.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
A sealed bottle of sparkling water has sat untouched for a month. At the liquid surface:
* CO₂ is dissolving and escaping at equal rates || Equilibrium is two-way traffic in balance — the amounts are steady precisely because both directions keep running.
- all movement stopped once equilibrium was reached || Molecules never stop; only the *net* change is zero.
- CO₂ is slowly escaping, which is why bottles eventually go flat || A sealed bottle is a closed system; nothing accumulates or drains, so the balance holds indefinitely.
- CO₂ is slowly dissolving until the liquid is saturated || Saturation was reached long ago; a month is far past the settling time.
:::

:::{chem-mcq}
A mixture of A ⇌ B rests at its equilibrium ratio. You add extra A. The mixture will:
* convert some of the added A into B until the resting ratio is restored || The disturbance is partly undone — amounts change, but the ratio at rest returns to the same K.
- convert B into A, since there is now more A || That would push the ratio further from its resting point, not back towards it.
- stay exactly as it is — equilibrium means no further change || Equilibrium is a ratio, not a truce; disturb the ratio and conversion resumes until it is restored.
- change its equilibrium constant to match the new amounts || K is fixed at a given temperature; amounts adjust to K, never the reverse.
:::

:::{chem-mcq}
Reaction 1 has K = 100; reaction 2 has K = 0.01. At rest:
* reaction 1's mixture is mostly products; reaction 2's is mostly starting material || K is the resting ratio of products to reactants: 100 to 1 one way, 1 to 100 the other.
- reaction 1 runs a hundred times faster than reaction 2 || K says where the balance sits, not how quickly it is reached — speed is chapter 8's business.
- both mixtures are half-and-half, since both reach equilibrium || Reaching equilibrium means reaching the *ratio K*, which differs ten-thousand-fold between these two.
- reaction 2 cannot happen at all || A small K means the balance rests far left, but the reaction still runs — and can be dragged forwards by an open system.
:::

:::{chem-mcq}
An opened bottle goes flat, and stays flat, because:
* escaped CO₂ drifts away, so the balance is chased but never reached || The return traffic can never build up in open air; the equilibrium pulls dissolved CO₂ out until none is left.
- the equilibrium constant falls to zero in open air || K is a property of the reaction and temperature, not of the container.
- CO₂ reacts with the oxygen in air || CO₂ is already fully burnt carbon; air leaves it untouched.
- the drink warms up, and warm liquids hold no gas || Warmth shifts the balance somewhat, but a sealed warm bottle still keeps its fizz — the open top is the difference.
:::

:::{chem-mcq}
Which of these can change a reaction's equilibrium constant K?
* a change in temperature || K is fixed *at a given temperature* — heating or cooling moves the balance point itself.
- adding more starting material || The amounts shift until the same resting ratio returns; K is untouched.
- continuously removing a product || That drags the reaction forwards, chasing K — but the constant being chased never moves.
- stirring the mixture vigorously || Stirring speeds mixing; the balance point is indifferent to it.
:::
