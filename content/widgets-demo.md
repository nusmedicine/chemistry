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

If JavaScript is unavailable, the widgets above do not render; the equation and a
static titration figure will accompany real chapter uses of this widget.
