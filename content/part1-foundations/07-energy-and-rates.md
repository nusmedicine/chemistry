# Reaction energy and rates

:::{chem-bridge} chapter 6
Equilibrium mapped where reactions come to rest. Two questions remain: which changes run on their own, and what decides how quickly they happen. Both answers lie in reaction energy, this chapter's subject.
:::

## Learning objectives

By the end of this chapter you can:

1. Use the sign of ΔG to say which direction of a reaction happens unaided, and connect it to *K*.
2. Explain why a spontaneous reaction can still be immeasurably slow.
3. Describe activation energy and how temperature and catalysts change reaction rates.
4. Explain how coupling lets a downhill reaction drive an uphill one, and where ATP fits.

## Downhill and uphill

Equilibrium says *where* a reaction rests. The first question is *which way it rolls to get there*, and reactions, like balls, roll downhill.

The steepness and direction of the hill is written **ΔG** ("delta G", the Gibbs energy change). A reaction with **negative ΔG** is downhill: it happens unaided. Positive ΔG is uphill: left to itself, it does not go. Downhill is not the same test as giving out heat. The instant cold pack draws heat in and still runs, because ΔG also counts how far a reaction spreads its molecules out, and the pack gains enough of that spreading to outweigh the heat it takes. Burning glucose to CO₂ and water is steeply downhill, the reaction your body runs for a living. Building a protein from small molecules is uphill.

ΔG and *K* are two measurements of the same slope. A steeply downhill reaction runs nearly to completion before balancing, so its *K* is huge. A gently downhill one balances midway (*K* near 1), and an uphill one barely starts (*K* far below 1). Equilibrium is the bottom of the valley, and ΔG says how far above it you are standing.

:::{note} Worked example: what ΔG promises, and what it doesn't
**Burning glucose has a steeply negative ΔG. What does that say about the resting mixture, and about how quickly it is reached?**

A steeply negative ΔG means an enormous *K*: at rest, virtually every glucose molecule has become CO₂ and water. That is the destination of every bowl of sugar on a kitchen counter.

What ΔG does *not* say is when. The bowl sits for years without measurably moving towards that resting mixture. Reading a negative ΔG (or a huge *K*) as a prediction of speed is the mistake to avoid, since the destination and the pace are set by different things.
:::

## The barrier: activation energy

The sugar bowl sits in the very oxygen it could burn in: glucose and oxygen side by side, ΔG steeply negative, and nothing happens for years. Touch a flame to the sugar and it burns fiercely. Spontaneous, in the chemical sense, means *energetically allowed*, not *quick*. Between the sugar and its downhill run stands a barrier that ΔG does not see.

A lit gas hob is methane (CH₄, the natural gas piped to the kitchen) burning in oxygen, and the burn is steeply downhill, like the sugar's. Yet gas can pour over the burner all day without lighting, and nothing happens until the igniter clicks a spark into it. After that one spark, the flame keeps itself alight for as long as the gas flows.

The spark is needed because no reaction goes straight downhill. Partway between reactants and products, the molecules pass through a half-rearranged stage: old bonds must loosen before the new ones have finished forming, and loosening bonds takes energy even when the completed reaction releases far more. Plotted against progress, the energy of the route climbs before it falls. The height of the climb, measured from the reactants, is the **activation energy**. Every reaction has one, downhill reactions included.

:::{figure} figures/reaction-profile.svg
:alt: Energy against progress of reaction for burning glucose. The curve starts at the level of glucose plus oxygen, climbs over a hump, then falls to well below its starting level at carbon dioxide and water. The climb from the starting level to the top of the hump is labelled activation energy; the overall fall from start to finish is labelled delta G.
The route from glucose to CO₂ climbs before it drops. ΔG measures start against finish, while the activation energy is the hump in between, and ΔG does not see it.
:::

Collisions supply that energy. Molecules are in constant motion, and they collide constantly, but most collisions are too gentle to change anything. Only a collision carrying at least the activation energy pushes the colliding molecules over the hump, and the rest bounce apart unchanged.

Energies of this size are quoted in **kilojoules per mole** (kJ/mol), and the share of collisions able to clear a barrier collapses as the barrier grows. At body temperature about one collision in two thousand carries 20 kJ/mol, while a barrier of 75 kJ/mol is cleared by roughly one in 4 × 10¹². How often such crossings happen is the reaction's **rate**, the amount of reactant becoming product per second, and it depends on that share as well as on how often the molecules meet and how they are turned when they do.

Burning sugar has a high activation energy, and at room temperature almost no collision in the bowl covers it, so a steeply downhill reaction runs at no measurable rate. A flame changes the arithmetic locally: it heats one patch of sugar until collisions there do clear the barrier, and the energy those first reactions release heats the next patch. After ignition the burning supplies its own activation energy, which is why fires spread.

## Two ways to change the pace

A reaction runs faster when more collisions clear the barrier, and there are two ways to arrange that: heat the mixture, or lower the barrier itself.

Temperature sets the pace because it sets the collisions. Warmer molecules move faster: they collide somewhat more often, and a much larger fraction of the collisions carries enough energy to cross the barrier. A working rule: near room temperature, a 10 °C rise roughly doubles the rate of many reactions. A refrigerator runs the rule in reverse: at 4 °C instead of a Singapore kitchen's 30 °C, the reactions that spoil food run several-fold slower. That slowdown is what a fridge is for. Your body holds itself at 37 °C for the matching reason: rates depend on temperature, and the body needs its rates dependable.

The hydrogen peroxide (H₂O₂) sold in pharmacies as a wound rinse keeps for months in its brown bottle, decomposing into water and oxygen only slowly. Dabbed on a grazed knee, it foams white within seconds. The reaction is the same in both places, and so is its ΔG. What the knee adds is a different route.

The route-changer is a **catalyst**: a substance that speeds a reaction by providing an alternative route with a lower activation energy, and comes out of the reaction unchanged. With a lower barrier, ordinary collisions that once fell short now clear it, so crossings multiply. And because the catalyst is not consumed, one catalyst molecule serves over and over: the protein in your cells that foams the peroxide, **catalase**, splits millions of peroxide molecules each second and emerges intact every time.

:::{figure} figures/catalysed-profile.svg
:alt: Two energy curves from hydrogen peroxide to water plus oxygen. The curve without catalase climbs over a high hump, while the curve with catalase climbs over a much lower hump. Both curves start and finish at the same levels, so the delta G drop is identical and only the barrier height differs.
A catalyst offers the same drop over a lower pass. Start and finish are untouched, so ΔG and the equilibrium are unchanged.
:::

A catalyst changes the route, never the destination. Reactants and products sit at the same energies as before, so ΔG is untouched, and so is the equilibrium, because *K* is a property of start and finish, not of the path between. The lowered barrier is lower from both sides: forward and reverse reactions speed up by the same factor, so equilibrium arrives sooner and sits where it always did.

The two quantities move independently, and the explorer below separates them. Drag the drop and the collision share holds still. Drag the barrier and the drop holds still. Tick the catalyst and the barrier falls while the ΔG measure stays exactly where it was:

:::{chem-profile}
:dg: -100
:ea: 75
:::

The body's catalysts are **enzymes**: proteins, each shaped to catalyse one particular reaction and little else, and catalase is one of them. The speed-ups are enormous, turning years into milliseconds, and the selectivity is what turns speed into control. A cell holds hundreds of possible downhill reactions, nearly all of them stalled behind their barriers. Which ones run, and how fast, is decided by which enzymes are present and active: glucose keeps for years in a jar, while the same glucose entering a cell is dismantled within seconds, one enzyme-guided step at a time. The dismantling was energetically allowed all along, and enzymes settle when it happens.

## Coupled reactions and ATP

Uphill reactions do run in the body, with proteins built and ions pumped, but never alone. **Couple** an uphill reaction to a steeper downhill one, so the pair share a step, and the combined slope is downhill overall: the drop outweighs the climb.

Sharing a step is meant literally. The downhill reaction does not release energy into the surroundings for the uphill one to collect, since energy loose in a solution only warms it. What passes between them is a **phosphate group**, and the body's standard supplier of one is **ATP**, a molecule carrying three phosphates in a row. Its outer phosphate leaves (what remains is **ADP**, one phosphate shorter), lands on the starting material, and the molecule that results, the shared **intermediate**, is the one that goes on to the product. Step through the route:

:::{chem-coupling}
:::

ATP is the body's standard downhill partner: handing over that phosphate is a reliable, steep drop available to almost any climb, the way one power bank, charged from the mains, can recharge many devices. Food's downhill energy recharges ADP back to ATP, and ATP's drop then drives the body's uphill work, molecule by molecule. Each ATP is recycled this way hundreds of times a day. Why phosphate suits the job, and which enzymes carry out the transfer, is chemistry for later chapters.

## Where this leads

- **Metabolism.** Every pathway in biochemistry is a sequence of small reactions whose slopes are arranged, via ATP, to run downhill overall.
- **Drugs that block enzymes.** Almost everything your body does quickly, it does because an enzyme lowers a barrier, and a large share of drugs work by blocking one.
- **Kinetic stability keeps you intact.** Nearly every molecule in your body is thermodynamically unstable in oxygen, and activation barriers are why you are not on fire.

## Check your understanding

:::{chem-progress}
:::

:::{chem-mcq}
Burning glucose has a steeply negative ΔG, yet a bowl of sugar sits in air unchanged for years, because:
* ΔG gives the direction of the slope, not the speed down it || A barrier stands between sugar and its downhill run. Crossing it is a matter of rate, not energy balance.
- the ΔG only becomes negative at body temperature || The burn is downhill at room temperature too, and sugar burns readily once lit.
- sugar in a bowl is at equilibrium with the air || Equilibrium for glucose and oxygen lies overwhelmingly on the CO₂-and-water side, and the bowl is far from it.
- oxygen cannot reach the sugar || Air surrounds every grain of an open bowl.
:::

:::{chem-mcq}
Food spoils several-fold slower in a fridge at 4 °C than on a counter at 30 °C, because cooling:
- makes the spoilage reactions uphill || Cooling barely moves ΔG. The reactions stay downhill in the fridge and simply run slower.
- removes the oxygen the reactions need || A fridge is full of ordinary air, and nothing has been removed.
* leaves far fewer collisions energetic enough to cross the activation barrier || Colder collisions are gentler, so far fewer clear the barrier each second, and the rate falls with them.
- destroys the catalysts in the food || Nothing is destroyed, and warming the food back up resumes spoilage at full speed.
:::

:::{chem-mcq}
A reaction A ⇌ B has settled at equilibrium. An enzyme that catalyses it is now added. The amounts of A and B:
- shift towards B, since the enzyme speeds the forward reaction || The lowered barrier is lower from both sides, so forward and reverse speed up by the same factor.
- shift towards A, as the enzyme pushes the reaction backwards || A catalyst has no direction of its own, and it speeds whatever traffic exists, both ways.
* stay where they are, since a catalyst does not move an equilibrium || K depends on the energies of start and finish, and the enzyme changed neither. It only lowered the pass between them.
- oscillate until the enzyme is used up || A catalyst is not consumed, and equilibrium amounts hold steady, not swing.
:::

:::{chem-mcq}
Glucose keeps for years in a jar, yet the same glucose is dismantled within seconds of entering a cell, because the cell:
- is warmer than the jar || 37 °C against a 30 °C room is enough to roughly double a rate, not to turn years into seconds.
* supplies enzymes that lower the barrier of each step of the dismantling || The chemistry was downhill all along, and enzymes make the allowed reaction fast, one selected step at a time.
- makes the reaction more downhill, with a more negative ΔG || Enzymes never change ΔG, and the slope in the cell is the slope in the jar.
- dissolves the glucose in water || Dissolving wets the molecules without rearranging them, and jarred glucose syrup keeps for years too.
:::

:::{chem-mcq}
Building proteins is uphill (ΔG positive), yet cells do it constantly, because they:
* couple the climb to the steeper downhill drop of ATP becoming ADP || Sharing a step with a bigger drop makes the pair downhill overall, the body's standard arrangement.
- contain enzymes that make ΔG negative || Enzymes change speed, never the slope. An uphill reaction stays uphill with the best enzyme in the world.
- are warm enough to push reactions uphill || Warmth speeds traffic in both directions. It does not supply the missing energy.
- build proteins slowly enough that the energy cost is negligible || Slowness does not change the total energy needed, and uphill is uphill at any speed.
:::
