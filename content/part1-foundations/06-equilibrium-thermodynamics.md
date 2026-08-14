# Equilibrium and thermodynamics

A capped bottle of sparkling water keeps its fizz for years. Open it, and the same drink is flat by tomorrow. The liquid did not change when the cap came off — what changed is which chemical balance it was allowed to reach. This chapter is about those balances: where they sit, what shifts them, and what it costs to push a reaction against one.

## Learning objectives

By the end of this chapter you can:

1. Describe a dynamic equilibrium and explain why nothing visible changes at one.
2. Read an equilibrium constant *K* as the position of a balance.
3. Predict which way an equilibrium shifts when it is disturbed.
4. Use the sign of ΔG to say which direction of a reaction happens unaided, and connect it to *K*.
5. Explain how coupling lets a downhill reaction pay for an uphill one, and where ATP fits.

## Two-way traffic that adds up to stillness

Inside a capped bottle, CO₂ crosses the surface in both directions at once: gas molecules dissolve into the liquid, dissolved molecules escape into the gas. When the two rates are equal, the amounts on each side stop changing — while individual molecules keep crossing every moment. This is a **dynamic equilibrium**, the state chapter 5 reached for when a weak acid's dissociation "settles into a balance": the two-pool explorer there, with its endless equal trading, is the picture to keep.

Nothing about the stillness is inert. Stillness at equilibrium is two busy processes cancelling.

## The equilibrium constant

Where the balance settles is a fixed property of each reaction. For the simplest case,

$$
\mathrm{A \rightleftharpoons B}
\qquad
K = \frac{[\mathrm{B}]}{[\mathrm{A}]}\ \text{at rest}
$$

*K* — the **equilibrium constant** — does not depend on how much material there is or where it started; at a given temperature, the resting ratio always comes out the same. Start with pure A or pure B and the mixture converts its way to the same proportions:

:::{figure} figures/approach-equilibrium.svg
:alt: Amounts of A and B against time. Starting from pure A, the amount of A falls and B rises, both levelling off at one part A to two parts B. A shaded region marks equilibrium, labelled: amounts steady, exchange continues.
Starting from pure A with K = 2, the mixture converts until B outnumbers A two to one — then holds there, still trading both ways.
:::

A large *K* means the balance rests far to the right (mostly products); a small *K*, far to the left. Chapter 5's $K_\mathrm{a}$ is one of these constants — the balance point of $\mathrm{HA \rightleftharpoons H^+ + A^-}$ — which is why every acid could be trusted to have a fixed p*K*{sub}`a`.

## Pushing on an equilibrium

Disturb a mixture at equilibrium and it responds in a fixed way: **it converts material in whichever direction undoes part of the disturbance**, until the resting ratio is restored. This is Le Chatelier's principle. Push it yourself:

:::{chem-lechatelier}
:::

Add extra A and the mixture turns some of it into B; siphon off B and the mixture replaces part of what was taken. The amounts change; the ratio at rest does not. *K* is untouched by pushing — only temperature can change *K* itself.

The flat drink is this principle running to completion. With the cap off, escaped CO₂ drifts away instead of accumulating, so the "escape" side of the balance never fills — and the equilibrium chases it, converting dissolved CO₂ into lost gas until the drink is flat. An open system can hold an equilibrium permanently out of reach.

The same reasoning explains the sprint in chapter 5. Lactic acid loads the blood with H⁺; breathing harder vents CO₂ from the open end of

$$
\mathrm{CO_2 + H_2O \rightleftharpoons H^+ + HCO_3^-}
$$

and the equilibrium chases the loss leftwards, consuming H⁺ as it goes. What chapter 5 described as "draining one end" now has its proper name: a Le Chatelier shift, driven through an open system by the lungs.

## Downhill and uphill

Equilibrium answers *where* a reaction rests. The second question of this chapter is *which way it rolls to get there* — and reactions, like balls, roll downhill.

The steepness and direction of the hill is written **ΔG** ("delta G", the Gibbs energy change). A reaction with **negative ΔG** is downhill: it releases energy and happens unaided. Positive ΔG is uphill: left to itself, it does not go. Burning glucose to CO₂ and water is steeply downhill — the reaction your body runs for a living. Building a protein from small molecules is uphill.

ΔG and *K* are two measurements of the same slope. A steeply downhill reaction runs nearly to completion before balancing — a huge *K*; a gently downhill one balances midway — *K* near 1; an uphill one barely starts — *K* far below 1. Equilibrium is the bottom of the valley, and ΔG says how far above it you are standing.

## Downhill says nothing about fast

A bowl of sugar sits in open air, glucose and oxygen side by side, ΔG steeply negative — and nothing happens for years. Spontaneous, in the chemical sense, means *energetically allowed*, not *quick*. Between the sugar and its downhill run stands a barrier that ΔG does not see, and crossing it is a question of reaction *rates* — chapter 7's subject.

## Paying for uphill: coupled reactions and ATP

Uphill reactions do run in the body — proteins get built, ions get pumped. The trick is never to run one alone. **Couple** an uphill reaction to a steeper downhill one, so the pair share a step, and the combined slope is downhill overall: the big drop pays for the climb.

:::{figure} figures/energy-coupling.svg
:alt: Three energy-level diagrams. Downhill: glucose plus oxygen at a high level dropping to carbon dioxide and water, labelled happens unaided, delta G negative. Uphill: small molecules rising to protein, labelled does not happen on its own, delta G positive. Coupled: the protein climb drawn beside a larger ATP to ADP drop, labelled paired, the big drop pays for the climb — downhill overall.
An uphill reaction runs when it shares a step with a steeper downhill one. In the body, the downhill partner is usually ATP becoming ADP.
:::

The body's standard downhill partner is **ATP**, a molecule that works like a charged battery: converting ATP to ADP is a reliable, steep drop that can be coupled to almost any climb — the way a power bank, charged once from the mains, can pay for many small charges. Food's downhill energy recharges ADP back to ATP; ATP's drop then pays for the body's uphill work, molecule by molecule. Each ATP is recycled this way hundreds of times a day. How the coupling is done chemically — and why phosphate bonds suit the job — is Part III's territory.

## Why this matters for medicine

Three previews of later chapters:

- **Oxygen delivery is a travelling equilibrium.** Haemoglobin binding O₂ rests at different balance points in the lungs and in the tissues — loading where O₂ is abundant, unloading where it is scarce, Le Chatelier riding the bloodstream.
- **Metabolism is coupling, chained.** Every pathway in biochemistry is a sequence of small reactions whose slopes are arranged, via ATP, to run downhill overall.
- **Drugs bind by equilibrium.** A drug on its receptor is an A ⇌ B balance; dose sets how far it shifts. Chapters 16 and 17 build on exactly this.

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
- reaction 1 runs a hundred times faster than reaction 2 || K says where the balance sits, not how quickly it is reached — speed is chapter 7's business.
- both mixtures are half-and-half, since both reach equilibrium || Reaching equilibrium means reaching the *ratio K*, which differs ten-thousand-fold between these two.
- reaction 2 cannot happen at all || A small K means the balance rests far left, but the reaction still runs — and can be dragged forwards by coupling or an open system.
:::

:::{chem-mcq}
Burning glucose has a steeply negative ΔG, yet a bowl of sugar sits in air unchanged for years, because:
* ΔG gives the direction of the slope, not the speed down it || A barrier stands between sugar and its downhill run; crossing it is a matter of rate, not energy balance.
- the ΔG only becomes negative at body temperature || The burn is downhill at room temperature too — sugar burns readily once lit.
- sugar in a bowl is at equilibrium with the air || Equilibrium for glucose and oxygen lies overwhelmingly on the CO₂-and-water side; the bowl is far from it.
- oxygen cannot reach the sugar || Air surrounds every grain; access is not the obstacle.
:::

:::{chem-mcq}
Building proteins is uphill (ΔG positive), yet cells do it constantly, because they:
* couple the climb to the steeper downhill drop of ATP becoming ADP || Sharing a step with a bigger drop makes the pair downhill overall — the body's standard purchase.
- contain enzymes that make ΔG negative || Enzymes change speed, never the slope; an uphill reaction stays uphill with the best enzyme in the world.
- are warm enough to push reactions uphill || Warmth speeds traffic in both directions; it does not buy energy.
- build proteins slowly enough that the energy cost is negligible || Slowness spreads the cost over time; the total bill is unchanged and still must be paid.
:::
