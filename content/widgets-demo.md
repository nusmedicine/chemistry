# Interactive widgets demo

This page exercises the Svelte-island widget pipeline (M1 spike). Each widget is a
custom element compiled from a Svelte component, loaded from a single site-wide bundle.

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

## Titration curve explorer

A weak acid–strong base titration curve computed exactly from the charge balance,
drawn with d3-scale/d3-shape inside a Svelte island. Drag the pKa slider and watch
the buffer region and equivalence point respond.

:::{chem-titration} acetic acid
:pka: 4.76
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

If JavaScript is unavailable, the widgets above do not render; the equation and a
static titration figure will accompany real chapter uses of these widgets.
