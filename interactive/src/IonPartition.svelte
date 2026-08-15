<svelte:options customElement="chem-partition" />

<script>
  import { onMount } from 'svelte';

  // Ion trapping across a membrane, in the idiom of IonisationExplorer: two
  // compartments of equal volume holding one population of molecules, with a
  // membrane between them that only the uncharged form crosses. One
  // compartment's pH is fixed (blood plasma); the other is on the slider.
  // Attributes arrive as strings; coerce before maths.
  let {
    label = 'a weak acid',
    pka = '3.5',
    kind = 'acid',
    side = 'urine',
    home = 'blood plasma',
    homeph = '7.4',
    ph = '',
    min = '1',
    max = '8',
  } = $props();

  const N = 60;
  // Pools: 0 home-neutral, 1 home-ionised, 2 side-neutral, 3 side-ionised.
  const HOME_NEU = 0;
  const HOME_ION = 1;
  const SIDE_NEU = 2;
  const SIDE_ION = 3;

  let sidePh = $state(NaN);
  $effect(() => {
    if (Number.isNaN(sidePh)) sidePh = Number(ph) || Number(homeph) || 7.4;
  });

  let homePh = $derived(Number(homeph) || 7.4);

  // Fraction of the molecules in a compartment that carry a charge.
  function ionFrac(p) {
    const k = Number(pka);
    return kind === 'base'
      ? 1 / (1 + Math.pow(10, p - k))
      : 1 / (1 + Math.pow(10, k - p));
  }

  // Total ÷ uncharged. At steady state the uncharged concentration is equal on
  // both sides, so each compartment's total is its own capacity — this ratio is
  // the whole of ion trapping.
  function capacity(p) {
    const k = Number(pka);
    return kind === 'base'
      ? 1 + Math.pow(10, k - p)
      : 1 + Math.pow(10, p - k);
  }

  let ratio = $derived(capacity(sidePh) / capacity(homePh));
  let fracSide = $derived(ratio / (1 + ratio));

  let targets = $derived.by(() => {
    if (Number.isNaN(sidePh)) return [N, 0, 0, 0];
    const nSide = Math.round(N * fracSide);
    const nHome = N - nSide;
    const sIon = Math.round(nSide * ionFrac(sidePh));
    const hIon = Math.round(nHome * ionFrac(homePh));
    return [nHome - hIon, hIon, nSide - sIon, sIon];
  });

  let pool = $state(Array.from({ length: N }, () => HOME_NEU));
  // Molecules mid-crossing are drawn uncharged for the length of the
  // transition: whatever their state either side, they cross as the neutral
  // form, and that is the rule the widget exists to show.
  let crossing = $state([]);
  let clearTimer;

  function indicesIn(p) {
    const out = [];
    for (let i = 0; i < N; i++) if (pool[i] === p) out.push(i);
    return out;
  }

  function isSide(p) {
    return p >= SIDE_NEU;
  }

  $effect(() => {
    const t = targets;
    const counts = [0, 0, 0, 0];
    for (let i = 0; i < N; i++) counts[pool[i]]++;
    const crossed = [];
    let guard = 0;
    while (guard++ < 4 * N) {
      const s = counts.findIndex((c, p) => c > t[p]);
      if (s === -1) break;
      const d = counts.findIndex((c, p) => c < t[p]);
      if (d === -1) break;
      const c = indicesIn(s);
      const id = c[Math.floor(Math.random() * c.length)];
      pool[id] = d;
      if (isSide(s) !== isSide(d)) crossed.push(id);
      counts[s]--;
      counts[d]++;
    }
    if (crossed.length) {
      crossing = crossed;
      clearTimeout(clearTimer);
      clearTimer = setTimeout(() => (crossing = []), 760);
    }
  });

  // Two-way traffic at rest: molecules keep swapping across the membrane while
  // others gain or lose a proton in place, so the populations hold steady while
  // individuals keep moving. A molecule reaching the membrane has to shed or
  // gain its charge to cross, so both travellers are drawn uncharged in
  // transit — at drug pKas the uncharged form is a fraction of a percent of the
  // population at any instant, far too few to see, but it is the whole of the
  // traffic.
  let ready = $state(false);
  onMount(() => {
    requestAnimationFrame(() => requestAnimationFrame(() => (ready = true)));
    let tick = 0;
    const id = setInterval(() => {
      // Two crossings for every proton swap: the membrane is the subject here.
      if (tick++ % 3 !== 2) {
        const a = [...indicesIn(HOME_NEU), ...indicesIn(HOME_ION)];
        const b = [...indicesIn(SIDE_NEU), ...indicesIn(SIDE_ION)];
        if (a.length && b.length) {
          // Exchange compartments while preserving each compartment's charged
          // and uncharged counts.
          const i = a[Math.floor(Math.random() * a.length)];
          const j = b[Math.floor(Math.random() * b.length)];
          const wasHome = pool[i];
          pool[i] = pool[j];
          pool[j] = wasHome;
          crossing = [i, j];
          clearTimeout(clearTimer);
          clearTimer = setTimeout(() => (crossing = []), 760);
        }
      } else {
        const pairs = [
          [HOME_NEU, HOME_ION],
          [SIDE_NEU, SIDE_ION],
        ].filter(([x, y]) => indicesIn(x).length && indicesIn(y).length);
        if (!pairs.length) return;
        const [x, y] = pairs[Math.floor(Math.random() * pairs.length)];
        const a = indicesIn(x);
        const b = indicesIn(y);
        pool[a[Math.floor(Math.random() * a.length)]] = y;
        pool[b[Math.floor(Math.random() * b.length)]] = x;
      }
    }, 1600);
    return () => {
      clearInterval(id);
      clearTimeout(clearTimer);
    };
  });

  // Geometry: two compartments of 6 x 10 cells (either can hold the lot),
  // filled from the bottom so accumulation reads as a rising level.
  const COLS = 6;
  const ROWS = 10;
  const CELL = 14;
  const BOX_W = COLS * CELL + 8;
  const BOX_H = ROWS * CELL + 8;
  const MEM = 34;
  const PAD = 7;
  const MEM_X = BOX_W + PAD;
  const SIDE_X = BOX_W + PAD * 2 + MEM;
  const TOP = 30;
  const W = SIDE_X + BOX_W;
  const H = TOP + BOX_H + 28;

  let dots = $derived.by(() => {
    // Charged molecules rank first, so each compartment shows its ionised
    // share as the filled part of the level.
    const rank = [0, 0];
    const order = [HOME_ION, HOME_NEU, SIDE_ION, SIDE_NEU];
    const place = new Array(N);
    for (const p of order) {
      for (const i of indicesIn(p)) {
        const box = isSide(p) ? 1 : 0;
        const r = rank[box]++;
        place[i] = {
          x: (box ? SIDE_X : 0) + 11 + (r % COLS) * CELL,
          y: TOP + BOX_H - 11 - Math.floor(r / COLS) * CELL,
          ion: p === HOME_ION || p === SIDE_ION,
          id: i,
        };
      }
    }
    return place;
  });

  let counts = $derived.by(() => {
    const c = [0, 0, 0, 0];
    for (let i = 0; i < N; i++) c[pool[i]]++;
    return c;
  });

  let nHome = $derived(counts[HOME_NEU] + counts[HOME_ION]);
  let nSide = $derived(counts[SIDE_NEU] + counts[SIDE_ION]);

  let neutralName = $derived(kind === 'base' ? 'B' : 'HA');

  function fmt(x) {
    if (x >= 1000) {
      const e = Math.pow(10, Math.floor(Math.log10(x)) - 1);
      return String(Math.round(x / e) * e);
    }
    if (x >= 100) return String(Math.round(x / 10) * 10);
    if (x >= 10) return String(Math.round(x));
    return x.toFixed(1);
  }

  // What each compartment holds uncharged. This is the quantity the membrane
  // equalises, so it is what the two compartments should be compared on: the
  // side with the smaller uncharged share must hold more of the drug in total.
  function neutralText(p) {
    const cap = capacity(p);
    if (cap < 3) return `${(100 / cap).toFixed(0)}% uncharged`;
    return `1 in ${fmt(cap)} uncharged`;
  }

  let ratioText = $derived(ratio >= 1 ? `${fmt(ratio)}×` : `1/${fmt(1 / ratio)}`);
</script>

<div class="widget" role="group" aria-label="Ion trapping explorer for {label}">
  <div class="header">
    <strong>Ion trapping:</strong>
    {label} (p<i>K</i><sub>a</sub> = {Number(pka).toFixed(1)}, weak {kind})
  </div>

  <label class="row">
    {side} pH
    <input type="range" {min} {max} step="0.1" bind:value={sidePh} />
    <span class="ph">{Number.isNaN(sidePh) ? '' : sidePh.toFixed(1)}</span>
  </label>

  <svg
    class="pools"
    class:ready
    viewBox="0 0 {W} {H}"
    role="img"
    aria-label="Of {N} molecules, {nHome} are in {home} at pH {homePh.toFixed(1)} and {nSide} are in {side} at pH {Number.isNaN(sidePh) ? '' : sidePh.toFixed(1)}; only uncharged molecules cross the membrane between them"
  >
    <defs>
      <pattern id="mem" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
        <line x1="0" y1="0" x2="0" y2="6" class="hatch" />
      </pattern>
    </defs>

    <rect x="1" y={TOP} width={BOX_W} height={BOX_H} rx="6" class="box" />
    <rect x={SIDE_X} y={TOP} width={BOX_W} height={BOX_H} rx="6" class="box" />
    <rect x={MEM_X} y={TOP} width={MEM} height={BOX_H} rx="3" class="membrane" />

    <text x={BOX_W / 2} y="12" class="pool-label">{home}</text>
    <text x={BOX_W / 2} y="24" class="pool-sub">pH {homePh.toFixed(1)}</text>
    <text x={SIDE_X + BOX_W / 2} y="12" class="pool-label">{side}</text>
    <text x={SIDE_X + BOX_W / 2} y="24" class="pool-sub">
      pH {Number.isNaN(sidePh) ? '' : sidePh.toFixed(1)}
    </text>

    <text
      class="mem-label"
      transform="translate({MEM_X + MEM / 2},{TOP + BOX_H / 2}) rotate(-90)"
    >
      {neutralName} only
    </text>

    {#each dots as d (d.id)}
      <circle
        r="4.5"
        class={d.ion && !crossing.includes(d.id) ? 'ion' : 'neutral'}
        style="transform: translate({d.x}px, {d.y}px)"
      />
    {/each}

    <text x={BOX_W / 2} y={TOP + BOX_H + 14} class="count">{nHome} of {N}</text>
    <text x={BOX_W / 2} y={TOP + BOX_H + 25} class="count">{neutralText(homePh)}</text>
    <text x={SIDE_X + BOX_W / 2} y={TOP + BOX_H + 14} class="count">{nSide} of {N}</text>
    <text x={SIDE_X + BOX_W / 2} y={TOP + BOX_H + 25} class="count">
      {Number.isNaN(sidePh) ? '' : neutralText(sidePh)}
    </text>
  </svg>

  <div class="readout">
    <span class="pct">{ratioText}</span>
    the concentration in {side} that it has in {home}
  </div>
  <div class="note">
    Equal volumes on both sides. Filled dots carry the charge, and the uncharged
    form is the only one that crosses.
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
    --wall: #e2e8f0;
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
    --wall: #44403c;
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
    max-width: 32rem;
  }
  .header { margin-bottom: 0.75rem; }
  .row {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.5rem;
  }
  .row input { flex: 1; }
  .ph {
    font-variant-numeric: tabular-nums;
    min-width: 2.5rem;
    text-align: right;
  }
  .pools {
    width: 100%;
    height: auto;
    display: block;
  }
  .box {
    fill: var(--surface);
    stroke: var(--border);
    stroke-width: 1;
  }
  .membrane {
    fill: url(#mem);
    stroke: var(--border);
    stroke-width: 1;
  }
  .hatch {
    stroke: var(--wall);
    stroke-width: 3;
  }
  /* The viewBox scales up by roughly half again at the widget's full width,
     so these sizes read a step smaller than the surrounding prose. */
  .pool-label {
    text-anchor: middle;
    font-size: 9.5px;
    font-weight: 600;
    fill: var(--muted);
  }
  .pool-sub {
    text-anchor: middle;
    font-size: 8.5px;
    fill: var(--faint);
  }
  .mem-label {
    text-anchor: middle;
    font-size: 8.5px;
    font-weight: 600;
    fill: var(--faint);
  }
  .count {
    text-anchor: middle;
    font-size: 8.5px;
    fill: var(--faint);
  }
  circle {
    cx: 0;
    cy: 0;
  }
  circle.neutral {
    fill: var(--surface);
    stroke: var(--faint);
    stroke-width: 1.2;
  }
  circle.ion {
    fill: var(--accent);
    stroke: var(--accent-strong);
    stroke-width: 1;
  }
  .pools.ready circle {
    transition: transform 700ms cubic-bezier(0.4, 0, 0.2, 1), fill 300ms, stroke 300ms;
  }
  @media (prefers-reduced-motion: reduce) {
    .pools.ready circle { transition: none; }
  }
  .readout { color: var(--muted); }
  .pct {
    font-weight: 600;
    color: var(--accent);
    font-variant-numeric: tabular-nums;
  }
  .note {
    color: var(--faint);
    font-size: 0.8rem;
    margin-top: 0.35rem;
  }
</style>
