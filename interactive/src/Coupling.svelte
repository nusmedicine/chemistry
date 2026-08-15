<svelte:options customElement="chem-coupling" />

<script>
  // A coupled pathway, stepped through: the molecules on top, the energy of the
  // whole mixture below, both moving together.
  //
  // The representation is deliberate. Drawing coupling as two arrows side by
  // side (a climb next to a bigger drop) is the form the education literature
  // ties to the idea that ATP releases energy which some other reaction then
  // collects. Hydrolysis in isolation would only warm the solution. What
  // actually happens is a phosphoryl transfer: ATP's outer phosphate lands on
  // the starting material, and that new molecule is the one that goes on to the
  // product. So the energy panel draws one continuous route through a shared
  // intermediate, the phosphate is a single object that visibly moves, water
  // and free phosphate are written into every stage, and nothing anywhere is
  // labelled "energy" as though it were a substance.
  //
  // Step state is kept as one index with advance()/back(), so an autoplay
  // timer can drive the same path later without restructuring.

  let step = $state(0);

  // Energies in kJ/mol for the whole mixture. Start and finish are fixed by
  // adding ΔG values and are safe to assert; the middle level varies from
  // reaction to reaction, which the note under the widget says outright.
  const E_START = 0;
  const E_MID = -5;
  const E_END = -15;
  const E_ALONE = 15;

  const STAGES = [
    {
      name: 'On its own',
      say: 'A climbs to B, so nothing happens. Left alone the mixture stays as it is.',
      view: 'alone',
      lit: 1,
    },
    {
      name: 'ATP joins the mixture',
      say: 'ATP carries three phosphates in a row. The outer one is the one that moves.',
      view: 'before',
      lit: 1,
    },
    {
      name: 'The phosphate is transferred',
      say: 'ATP hands its outer phosphate to A. What is left is ADP, and what A has become is a different molecule, A–P, more reactive than A was.',
      view: 'transfer',
      lit: 2,
    },
    {
      name: 'The product forms',
      say: 'Water splits the phosphate off A–P. B is left behind, along with free phosphate, and the mixture now sits below where it started.',
      view: 'product',
      lit: 3,
    },
    {
      name: 'The route, end to end',
      say: 'A + ATP + water becomes B + ADP + phosphate. The climb of +15 and the drop of −30 belong to one pathway through one shared molecule, and they add to −15.',
      view: 'summary',
      lit: 3,
    },
  ];

  let stage = $derived(STAGES[step]);
  const last = STAGES.length - 1;

  function advance() {
    if (step < last) step += 1;
  }
  function back() {
    if (step > 0) step -= 1;
  }

  // Energy panel geometry.
  const EMIN = -26;
  const EMAX = 22;
  const TOP = 14;
  const BOT = 180;
  const yOf = (e) => TOP + ((EMAX - e) * (BOT - TOP)) / (EMAX - EMIN);
  const XS = [
    [70, 170],
    [225, 325],
    [380, 480],
  ];
  const LEVELS = [E_START, E_MID, E_END];
  const LABELS = ['A + ATP + water', 'A–P + ADP + water', 'B + ADP + phosphate'];

  const BY = 34;
  const BH = 44;
</script>

{#snippet box(x, w, label, cls = '', sub = '')}
  <rect class="box {cls}" {x} y={BY} width={w} height={BH} rx="7" />
  {#if sub}
    <text class="sp" x={x + w / 2} y={BY + BH / 2 - 1}>{label}</text>
    <text class="cap" x={x + w / 2} y={BY + BH + 16}>{sub}</text>
  {:else}
    <text class="sp" x={x + w / 2} y={BY + BH / 2 + 5}>{label}</text>
  {/if}
{/snippet}

{#snippet plus(x)}
  <text class="plus" {x} y={BY + BH / 2 + 5}>+</text>
{/snippet}

{#snippet arrow(x1, x2, cls = '')}
  <path class="arrow {cls}" d="M{x1},{BY + BH / 2} L{x2},{BY + BH / 2}" />
  <path
    class="arrow {cls}"
    d="M{x2 - 7},{BY + BH / 2 - 4} L{x2},{BY + BH / 2} L{x2 - 7},{BY + BH / 2 + 4}"
  />
{/snippet}

{#snippet phosphate(x)}
  <circle class="phos" r="10" cx="0" cy="0" style="transform: translate({x}px, {BY + 12}px)" />
  <text class="phos-l" x="0" y="0" style="transform: translate({x}px, {BY + 16}px)">P</text>
{/snippet}

<div class="widget" role="group" aria-label="A coupled pathway, stepped through">
  <div class="header"><strong>A coupled pathway</strong></div>

  <div class="controls">
    <button type="button" onclick={back} disabled={step === 0}>Back</button>
    <button type="button" onclick={advance} disabled={step === last}>Next</button>
    <span class="dots" aria-hidden="true">
      {#each STAGES as _, k}
        <span class="dot" class:on={k === step}></span>
      {/each}
    </span>
  </div>

  <div class="stage">{step + 1}. {stage.name}</div>

  <svg class="mol" viewBox="0 0 520 132" role="img" aria-label="Step {step + 1}: {stage.say}">
    {#if stage.view === 'alone'}
      {@render box(120, 70, 'A')}
      {@render arrow(205, 300, 'no')}
      <text class="cap red" x="252" y={BY - 8}>does not go</text>
      <text class="cap red" x="252" y={BY + BH + 16}>uphill by 15 kJ/mol</text>
      {@render box(315, 70, 'B')}
    {:else if stage.view === 'before'}
      {@render box(70, 70, 'A')}
      {@render plus(158)}
      {@render box(176, 104, 'ATP', 'active')}
      {@render phosphate(262)}
      <text class="cap" x="228" y={BY + BH + 30}>outer phosphate</text>
    {:else if stage.view === 'transfer'}
      {@render box(70, 96, 'A–P', 'active', 'more reactive than A')}
      {@render phosphate(152)}
      {@render plus(184)}
      {@render box(202, 104, 'ADP', '', 'one phosphate shorter')}
    {:else if stage.view === 'product'}
      {@render box(28, 84, 'A–P', 'spent')}
      {@render plus(126)}
      {@render box(140, 68, 'water', 'spent')}
      {@render arrow(220, 268)}
      {@render box(282, 68, 'B', 'active')}
      {@render plus(364)}
      {@render box(378, 100, 'phosphate')}
      {@render phosphate(428)}
    {:else}
      <text class="sp" x="260" y="30">A + ATP + water → B + ADP + phosphate</text>
      <text class="cap" x="260" y="56">one pathway, with A–P shared in the middle</text>
      <text class="sp" x="260" y="92">+15 and −30 add to −15 kJ/mol</text>
      <text class="cap" x="260" y="114">the climb, the drop, and the one route that carries both</text>
    {/if}
  </svg>

  <svg class="en" viewBox="0 0 520 210" role="img" aria-label="Energy of the whole mixture along the route">
    <line class="axis" x1="40" y1="14" x2="40" y2="180" />
    <text class="elbl" x="16" y="97" transform="rotate(-90 16,97)">energy</text>

    {#if stage.view === 'alone'}
      <path class="climb" d="M{XS[0][1]},{yOf(E_START)} L{XS[2][0]},{yOf(E_ALONE)}" />
      <line class="lvl dim" x1={XS[2][0]} y1={yOf(E_ALONE)} x2={XS[2][1]} y2={yOf(E_ALONE)} />
      <text class="elbl dim" x={(XS[2][0] + XS[2][1]) / 2} y={yOf(E_ALONE) - 9}>B, out of reach</text>
      <line class="lvl" x1={XS[0][0]} y1={yOf(E_START)} x2={XS[0][1]} y2={yOf(E_START)} />
      <text class="elbl" x={(XS[0][0] + XS[0][1]) / 2} y={yOf(E_START) - 9}>A</text>
    {:else}
      {#each LEVELS as e, k}
        {#if k < stage.lit}
          {#if k > 0}
            <line
              class="link"
              x1={XS[k - 1][1]}
              y1={yOf(LEVELS[k - 1])}
              x2={XS[k][0]}
              y2={yOf(e)}
            />
          {/if}
          <line class="lvl" x1={XS[k][0]} y1={yOf(e)} x2={XS[k][1]} y2={yOf(e)} />
          <text class="elbl" x={(XS[k][0] + XS[k][1]) / 2} y={yOf(e) + (k === 0 ? -9 : 20)}>
            {LABELS[k]}
          </text>
        {/if}
      {/each}
      {#if stage.view === 'summary'}
        <line class="net" x1={XS[0][0]} y1={yOf(E_START)} x2={XS[0][0]} y2={yOf(E_END)} />
        <text class="elbl" x={XS[0][0] + 46} y={yOf(E_END) + 16}>net −15 kJ/mol</text>
      {/if}
    {/if}
  </svg>

  <div class="say">{stage.say}</div>
  <div class="limit">
    No energy is handed over as a separate thing. The phosphate moves, and the molecule it lands on
    is the one that can go on to the product. The height of the middle stage differs from reaction to
    reaction, and what holds for all of them is that the finish sits below the start.
  </div>
</div>

<style>
  :host {
    --bg: #f8fafc;
    --surface: #ffffff;
    --border: #cbd5e1;
    --fg: #0f172a;
    --muted: #334155;
    --faint: #64748b;
    --accent: #2563eb;
    --warm: #d97706;
    --red: #dc2626;
    --dim: #94a3b8;
  }
  :host([theme='dark']) {
    --bg: #292524;
    --surface: #1c1917;
    --border: #57534e;
    --fg: #e7e5e4;
    --muted: #d6d3d1;
    --faint: #a8a29e;
    --accent: #60a5fa;
    --warm: #fbbf24;
    --red: #f87171;
    --dim: #78716c;
  }
  .widget {
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1rem;
    margin: 1rem 0;
    font-family: system-ui, sans-serif;
    font-size: 0.95rem;
    background: var(--bg);
    color: var(--fg);
    max-width: 34rem;
  }
  .header { margin-bottom: 0.5rem; }
  .controls {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin: 0.6rem 0;
    flex-wrap: wrap;
  }
  .controls button {
    font: inherit;
    font-size: 0.85rem;
    padding: 0.3rem 0.75rem;
    cursor: pointer;
    border: 1px solid var(--border);
    border-radius: 6px;
    background: var(--surface);
    color: var(--muted);
  }
  .controls button:hover:not(:disabled) { border-color: var(--accent); color: var(--accent); }
  .controls button:disabled { opacity: 0.4; cursor: default; }
  .dots { display: flex; gap: 0.3rem; margin-left: auto; }
  .dot { width: 8px; height: 8px; border-radius: 50%; background: var(--border); }
  .dot.on { background: var(--accent); }
  .stage { font-weight: 600; margin: 0.2rem 0 0.4rem; }
  svg { width: 100%; height: auto; display: block; }
  .box { fill: var(--surface); stroke: var(--border); stroke-width: 1.4; }
  .box.active { stroke: var(--accent); stroke-width: 2; }
  .box.spent { fill: none; stroke: var(--dim); stroke-dasharray: 4 3; }
  .sp {
    font-size: 13px;
    font-weight: 600;
    fill: var(--fg);
    text-anchor: middle;
  }
  .plus { font-size: 14px; fill: var(--faint); text-anchor: middle; }
  .arrow { stroke: var(--muted); stroke-width: 1.6; fill: none; }
  .arrow.no { stroke: var(--red); }
  .cap { font-size: 10.5px; fill: var(--faint); text-anchor: middle; }
  .cap.red { fill: var(--red); }
  .phos {
    fill: var(--warm);
    stroke: var(--warm);
    stroke-width: 1;
    transition: transform 600ms cubic-bezier(0.4, 0, 0.2, 1);
  }
  .phos-l {
    font-size: 10px;
    font-weight: 700;
    fill: #fff;
    text-anchor: middle;
    transition: transform 600ms cubic-bezier(0.4, 0, 0.2, 1);
  }
  @media (prefers-reduced-motion: reduce) {
    .phos, .phos-l { transition: none; }
  }
  .lvl { stroke: var(--accent); stroke-width: 3; }
  .lvl.dim { stroke: var(--dim); stroke-width: 2; }
  .link { stroke: var(--accent); stroke-width: 1.4; stroke-dasharray: 2 2; }
  .climb { stroke: var(--red); stroke-width: 1.6; stroke-dasharray: 5 4; fill: none; }
  .net { stroke: var(--warm); stroke-width: 1.4; }
  .elbl { font-size: 10px; fill: var(--muted); text-anchor: middle; }
  .elbl.dim { fill: var(--faint); }
  .axis { stroke: var(--border); stroke-width: 1; }
  .say {
    margin-top: 0.6rem;
    padding: 0.55rem 0.7rem;
    border-radius: 6px;
    background: var(--surface);
    border: 1px solid var(--border);
  }
  .limit {
    color: var(--muted);
    font-size: 0.82rem;
    margin-top: 0.6rem;
    padding-left: 0.6rem;
    border-left: 2px solid var(--border);
  }
</style>
