# Interactive widgets demo

This page exercises the Svelte-island widget pipeline (M1 spike). Each widget is a
custom element compiled from a Svelte component, loaded from a single site-wide bundle.

## Chapter bridge

Not a Svelte island — a prose directive. It renders the chapter-opening
recap under a small "From …" kicker, slightly muted, so the reader knows a
recap is ending and the chapter proper starts at the next paragraph. The
argument is the kicker label; the body is plain text (no MyST markup).

:::{chem-bridge} chapter 6
Equilibrium mapped where reactions come to rest. Two questions remain: which changes run on their own, and what decides how quickly they happen. Both answers are about energy.
:::

## Ionisation explorer

Drag the pH slider and watch the ionised fraction respond, computed with the
Henderson–Hasselbalch equation.

Aspirin, a weak acid (carboxylic acid group):

:::{chem-ionisation} aspirin
:pka: 3.5
:kind: acid
:::

Amphetamine, a weak base (primary amine):

:::{chem-ionisation} amphetamine
:pka: 9.9
:kind: base
:::

## Zwitterion explorer

Two Henderson–Hasselbalch curves at once: an amino acid's carboxyl and amine
each change state around their own pKa as the pH slides, and the widget shows
the per-group states, the four-form population bar, and the average net
charge.

:::{chem-zwitterion} alanine
:acid: 2.3
:base: 9.7
:::

## Energy profile explorer

Reaction ΔG and the activation barrier on independent sliders: move one and the
other readout holds still. The catalyst tick lowers the barrier and keeps the
uncatalysed curve as a dashed ghost, so the unchanged start and end levels stay
visible. The barrier readout gives the Maxwell–Boltzmann share of collisions
carrying enough energy, which the barrier and temperature fix on their own; no
rate, timescale or speed-up factor is quoted, because a profile does not fix
one.

:::{chem-profile}
:dg: -100
:ea: 75
:::

## Coupled pathway

Coupling stepped through, with the molecules above and the energy of the whole
mixture below. The route is drawn as one continuous path through a shared
intermediate rather than a climb beside a drop, and the phosphate is an object
that moves rather than anything labelled "energy".

:::{chem-coupling}
:::

## Steady state and equilibrium

One vessel of A and B, interconverting inside it and resting at B : A = 2. The
inflow tap supplies A, the outflow tap drains whatever reaches it, and the
molecules move like a fluid: arrivals fall in from the pipe mouth, departures
drift to the outlet, and the liquid surface tracks the count. Matched taps hold
the level while everything passes through and keep B : A below 2; mismatched
taps fill or drain the vessel; sealing shuts both taps and the mixture relaxes
to 2, then trades one-for-one.

:::{chem-steady}
:::

## Ion trapping explorer

One population of molecules shared between two compartments of equal volume,
with a membrane that only the uncharged form crosses. At steady state the
uncharged concentration is equal on both sides, so each compartment's total is
set by its own pH. Slide the urine towards alkaline and the acid accumulates
there.

:::{chem-partition} aspirin
:pka: 3.5
:kind: acid
:side: urine
:ph: 5.5
:min: 4.5
:max: 8
:::

A weak base does the opposite, concentrating wherever the pH is lowest:

:::{chem-partition} omeprazole
:pka: 4.0
:kind: base
:side: gastric juice
:ph: 1.5
:min: 1
:max: 7.4
:::

## Titration curve explorer

A weak acid–strong base titration curve computed exactly from the charge balance,
drawn with d3-scale/d3-shape inside a Svelte island. Drag the pKa slider and watch
the buffer region and equivalence point respond.

:::{chem-titration} acetic acid
:pka: 4.76
:::

With a second pKa the sample becomes a fully protonated amino acid, and the
curve grows a second buffer plateau and a second equivalence point:

:::{chem-titration} alanine
:pka: 2.3
:pka2: 9.7
:::

## 3D molecule viewer

A rotatable 3D model rendered with 3Dmol.js, which is lazy-loaded only on pages
that show a molecule. The structure file is served locally with the site.

:::{chem-mol3d} caffeine
:src: /structures/caffeine.sdf
:view: stick
:::

## Roadmap

The Part I roadmap: a syllabus spine with act headings and clickable chapter
rows (question first, title right), rendered as plain HTML inside a Svelte
island. Hovering or keyboard-focusing a row dims unrelated chapters and
explains the cross-act dependencies in the caption line; clicking a row
opens the chapter. The no-JS fallback is a plain nested list emitted by the
directive.

:::{chem-roadmap}
:::

## Group spotting

Find-the-group quiz: the prompt names a functional group, and clicking the
structure answers — the right region locks in green, a wrong one names what
was actually found. Structure and click-region data are generated at build
time by the chapter 11 figure script into `interactive/public/groups/`.

:::{chem-groupspot} aspirin
:::

## Implied-hydrogen drill

Click a carbon on a skeletal drawing, then say how many hydrogens it holds.
A right answer pins a tag where the implied hydrogens would sit; a wrong one
gets a bond-counting hint (ring corners get the ring hint), never the number.
Once every carbon is tagged the molecular formula assembles from the tags
plus the hydrogens written out on other atoms. Same machinery as group
spotting: structure and hit points baked by the chapter 10 figure script into
`interactive/public/hydrogens/` (ibuprofen, citric-acid, isopropanol).

:::{chem-hydrogens} citric-acid
:::

## Enantiomer superposition

Two pre-aligned models in one SDF (the chapter 12 figure script aligns
D-alanine onto L-alanine at the chiral centre and three substituent anchors,
locally with RDKit). Tabs show each twin alone or both superimposed, with
the mismatched pair highlighted; the camera is centred on the chiral centre
so rotation pivots there.

:::{chem-superpose} L-alanine|D-alanine
:src: /structures/alanine-pair.sdf
:center: 1
:hl: 9
:zoom: 1.4
:::

If JavaScript is unavailable, the widgets above do not render; the equation and a
static titration figure will accompany real chapter uses of these widgets.
