<svelte:options customElement="chem-profile" />

<script>
  // Energy-profile explorer: ΔG and the activation barrier on independent
  // sliders, so the reader can move one and watch the other readout hold still.
  //
  // The widget never quotes a speed, a timescale, or a speed-up factor. A
  // profile does not fix a rate: the rate constant is the Maxwell-Boltzmann
  // share of collisions carrying at least the barrier, exp(-Ea/RT), multiplied
  // by a pre-exponential factor covering how often molecules meet and how they
  // are oriented, and no energy diagram shows that factor. The share alone is
  // computable from barrier and temperature, so the share alone is reported.
  // A catalyst opens a different route, which changes that factor too, so its
  // lower barrier is deliberately not converted into a rate comparison.
  let {
    label = '',
    dg = '-100',
    ea = '75',
    min = '5',
    max = '160',
  } = $props();

  const R = 8.314e-3; // kJ per mol per K
  const T = 310; // body temperature, K
  const CAT_FACTOR = 0.15;

  let deltaG = $state(NaN);
  let barrier = $state(NaN);
  let catalyst = $state(false);

  $effect(() => {
    if (Number.isNaN(deltaG)) deltaG = Number(dg);
    if (Number.isNaN(barrier)) barrier = Number(ea);
  });

  let shownBarrier = $derived(
    catalyst ? Math.max(Number(min), Math.round(barrier * CAT_FACTOR)) : barrier,
  );
  let allowed = $derived(deltaG < 0);
  let easy = $derived(shownBarrier <= 60);

  const SUP = ['⁰', '¹', '²', '³', '⁴', '⁵', '⁶', '⁷', '⁸', '⁹'];

  function sup(n) {
    return String(n)
      .split('')
      .map((d) => SUP[Number(d)])
      .join('');
  }

  function sgn(v) {
    return (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v);
  }

  // exp(-Ea/RT): the share of collisions carrying at least the barrier.
  function shareText(e) {
    const f = Math.exp(-e / (R * T));
    if (f >= 0.02) return `${(f * 100).toFixed(0)}% of collisions carry enough energy`;
    const n = 1 / f;
    const exp = Math.floor(Math.log10(n));
    if (exp < 4) {
      return `about 1 collision in ${Math.round(n / 10) * 10} carries enough energy`;
    }
    return `about 1 collision in ${Math.round(n / Math.pow(10, exp))} × 10${sup(exp)} carries enough energy`;
  }

  let verdict = $derived.by(() => {
    if (allowed && easy) return 'Downhill, and a workable share of collisions clear the barrier.';
    if (allowed)
      return 'Downhill, and hardly any collision gets over. A negative ΔG says the reaction is allowed, never that it is quick.';
    if (easy)
      return 'Uphill. A low barrier is no help, since it eases both directions and the reaction still will not go on its own.';
    return 'Uphill, with a high barrier as well. It needs coupling to a larger drop before speed is even the question.';
  });

  // Presets anchored to the chapter's own examples.
  const PRESETS = [
    { name: 'hydrogen peroxide, alone', dg: -100, ea: 75, cat: false },
    { name: 'hydrogen peroxide + catalase', dg: -100, ea: 75, cat: true },
    { name: 'building a protein', dg: 15, ea: 80, cat: false },
  ];

  function applyPreset(p) {
    deltaG = p.dg;
    barrier = p.ea;
    catalyst = p.cat;
  }

  // Geometry. A fixed energy window keeps the barrier's apparent height
  // steady while ΔG moves, which is the comparison the widget exists for.
  const X0 = 46;
  const X1 = 504;
  const Y0 = 262;
  const Y1 = 16;
  const EMIN = -260;
  const EMAX = 175;
  const yOf = (e) => Y1 + ((EMAX - e) * (Y0 - Y1)) / (EMAX - EMIN);
  const px = (t) => X0 + t * (X1 - X0);
  const smooth = (t) => t * t * (3 - 2 * t);
  const xR = 0.1;
  const xP = 0.45;
  const xF = 0.92;

  function path(g, e) {
    const pts = [[px(0.02), yOf(0)]];
    for (let i = 0; i <= 40; i++) {
      const t = i / 40;
      pts.push([px(xR + t * (xP - xR)), yOf(smooth(t) * e)]);
    }
    for (let i = 1; i <= 40; i++) {
      const t = i / 40;
      pts.push([px(xP + t * (xF - xP)), yOf(e + smooth(t) * (g - e))]);
    }
    pts.push([px(0.99), yOf(g)]);
    return 'M' + pts.map((p) => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(' L');
  }

  let xa = $derived(px(xP) + 14);
  let xd = px(0.955);
</script>

<div class="widget" role="group" aria-label="Energy profile explorer{label ? ` for ${label}` : ''}">
  <div class="header"><strong>Energy profile explorer</strong>{label ? `: ${label}` : ''}</div>

  <label class="row">
    <span class="name">reaction ΔG</span>
    <input type="range" min="-250" max="150" step="5" bind:value={deltaG} />
    <span class="val">{Number.isNaN(deltaG) ? '' : sgn(deltaG)} kJ/mol</span>
  </label>
  <label class="row">
    <span class="name">barrier height</span>
    <input type="range" {min} {max} step="1" bind:value={barrier} />
    <span class="val">{Number.isNaN(barrier) ? '' : barrier} kJ/mol</span>
  </label>

  <label class="cat">
    <input type="checkbox" bind:checked={catalyst} />
    add a catalyst
    {#if catalyst}
      <span class="note">barrier {barrier} → {shownBarrier} kJ/mol, ΔG unchanged</span>
    {/if}
  </label>

  <div class="presets">
    {#each PRESETS as p}
      <button type="button" onclick={() => applyPreset(p)}>{p.name}</button>
    {/each}
  </div>

  <svg
    viewBox="0 0 520 300"
    role="img"
    aria-label="Energy against progress of reaction. ΔG is {Number.isNaN(deltaG) ? '' : sgn(deltaG)} kJ per mole, so the reaction is {allowed ? 'energetically allowed' : 'not allowed on its own'}. The barrier is {shownBarrier} kJ per mole, and {shareText(shownBarrier)} at body temperature."
  >
    <line class="axis" x1="46" y1="16" x2="46" y2="262" />
    <line class="axis" x1="46" y1="262" x2="504" y2="262" />
    <text class="lbl" x="8" y="140" transform="rotate(-90 14,140)">energy</text>
    <text class="lbl mid" x="275" y="280">progress of reaction</text>

    {#if !Number.isNaN(deltaG) && !Number.isNaN(barrier)}
      <line class="level" x1={px(0.02)} y1={yOf(0)} x2={px(xP)} y2={yOf(0)} />
      <line class="level" x1={px(xP)} y1={yOf(deltaG)} x2={px(0.99)} y2={yOf(deltaG)} />

      {#if catalyst}
        <path class="curve ghost" d={path(deltaG, barrier)} />
      {/if}
      <path class="curve" d={path(deltaG, shownBarrier)} />

      <line class="measure" x1={xa} y1={yOf(0)} x2={xa} y2={yOf(shownBarrier)} />
      <line class="measure" x1={xa - 4} y1={yOf(shownBarrier)} x2={xa + 4} y2={yOf(shownBarrier)} />
      <line class="measure" x1={xa - 4} y1={yOf(0)} x2={xa + 4} y2={yOf(0)} />
      <text class="lbl warm mid" x={px(xP)} y={yOf(shownBarrier) - 9}>barrier {shownBarrier}</text>

      <line class="measure dg" x1={xd} y1={yOf(0)} x2={xd} y2={yOf(deltaG)} />
      <line class="measure dg" x1={xd - 4} y1={yOf(deltaG)} x2={xd + 4} y2={yOf(deltaG)} />
      <line class="measure dg" x1={xd - 4} y1={yOf(0)} x2={xd + 4} y2={yOf(0)} />
      <text class="lbl dg end" x={xd - 8} y={(yOf(0) + yOf(deltaG)) / 2}>ΔG {sgn(deltaG)}</text>

      <text class="lbl strong" x={px(0.02)} y={yOf(0) - 8}>reactants</text>
      <text class="lbl strong end" x={px(0.99)} y={yOf(deltaG) + (deltaG > 0 ? -8 : 16)}>products</text>
    {/if}
  </svg>

  <div class="readouts">
    <div class="readout">
      ΔG <b>{Number.isNaN(deltaG) ? '' : sgn(deltaG)} kJ/mol</b>, {allowed
        ? 'energetically allowed'
        : 'not allowed on its own'}
    </div>
    <div class="readout">barrier <b>{shownBarrier} kJ/mol</b>, {shareText(shownBarrier)}</div>
  </div>

  <div class="verdict">{verdict}</div>
  <div class="limit">
    Shares are counted at body temperature. How long the reaction actually takes is not on this
    diagram, because that also depends on how often the molecules meet and how they are turned when
    they do. A catalyst opens a different route, so its lower barrier cannot be read off as a speed.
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
    --accent-strong: #1d4ed8;
    --warm: #d97706;
    --ghost: #94a3b8;
  }
  :host([theme='dark']) {
    --bg: #292524;
    --surface: #1c1917;
    --border: #57534e;
    --fg: #e7e5e4;
    --muted: #d6d3d1;
    --faint: #a8a29e;
    --accent: #60a5fa;
    --accent-strong: #93c5fd;
    --warm: #fbbf24;
    --ghost: #78716c;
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
  .header { margin-bottom: 0.75rem; }
  .row {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.5rem;
  }
  .row .name { flex: 0 0 8.5rem; color: var(--muted); }
  .row input { flex: 1; }
  .val {
    font-variant-numeric: tabular-nums;
    min-width: 6.2rem;
    text-align: right;
    color: var(--muted);
  }
  .cat {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin: 0.5rem 0 0.2rem;
    color: var(--muted);
  }
  .cat .note { color: var(--faint); font-size: 0.8rem; }
  .presets {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    margin: 0.6rem 0 0.2rem;
  }
  .presets button {
    font: inherit;
    font-size: 0.8rem;
    padding: 0.25rem 0.6rem;
    cursor: pointer;
    border: 1px solid var(--border);
    border-radius: 999px;
    background: var(--surface);
    color: var(--muted);
  }
  .presets button:hover { border-color: var(--accent); color: var(--accent); }
  svg {
    width: 100%;
    height: auto;
    display: block;
    margin: 0.5rem 0;
  }
  .axis { stroke: var(--border); stroke-width: 1; }
  .curve { fill: none; stroke: var(--accent); stroke-width: 2.5; }
  .curve.ghost { stroke: var(--ghost); stroke-width: 1.6; stroke-dasharray: 5 4; }
  .level { stroke: var(--border); stroke-width: 1; stroke-dasharray: 3 3; }
  .measure { stroke: var(--warm); stroke-width: 1.4; }
  .measure.dg { stroke: var(--accent-strong); }
  .lbl { font-size: 10px; fill: var(--faint); }
  .lbl.mid { text-anchor: middle; }
  .lbl.end { text-anchor: end; }
  .lbl.strong { fill: var(--muted); font-weight: 600; }
  .lbl.warm { fill: var(--warm); font-weight: 600; }
  .lbl.dg { fill: var(--accent-strong); font-weight: 600; }
  .readouts {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.4rem 1rem;
    margin-top: 0.4rem;
  }
  .readout { color: var(--muted); font-size: 0.88rem; }
  .readout b { color: var(--fg); }
  .verdict {
    margin-top: 0.7rem;
    padding: 0.55rem 0.7rem;
    border-radius: 6px;
    background: var(--surface);
    border: 1px solid var(--border);
    color: var(--fg);
  }
  .limit {
    color: var(--muted);
    font-size: 0.82rem;
    margin-top: 0.6rem;
    padding-left: 0.6rem;
    border-left: 2px solid var(--border);
  }
  @media (max-width: 30rem) {
    .readouts { grid-template-columns: 1fr; }
    .row .name { flex-basis: 6.5rem; }
  }
</style>
