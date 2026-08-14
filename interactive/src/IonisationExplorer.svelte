<svelte:options customElement="chem-ionisation" />

<script>
  import { onMount } from 'svelte';

  // Attributes arrive as strings from HTML; coerce before maths.
  let { pka = '4.76', label = 'a weak acid', kind = 'acid', start = '' } = $props();

  // Default to starting at the pKa: level pools make the two-way exchange visible.
  let ph = $state(NaN);
  $effect(() => {
    if (Number.isNaN(ph)) ph = Number(start) || Number(pka) || 7.4;
  });

  // Henderson–Hasselbalch:
  //   acid:  fraction ionised (A⁻)  = 1 / (1 + 10^(pKa − pH))
  //   base:  fraction ionised (BH⁺) = 1 / (1 + 10^(pH − pKa))
  let frac = $derived.by(() => {
    if (Number.isNaN(ph)) return 0;
    return kind === 'base'
      ? 1 / (1 + Math.pow(10, ph - Number(pka)))
      : 1 / (1 + Math.pow(10, Number(pka) - ph));
  });

  const N = 60;
  let target = $derived(Math.round(N * frac));

  let neutralName = $derived(kind === 'base' ? 'B' : 'HA');
  let ionisedName = $derived(kind === 'base' ? 'BH⁺' : 'A⁻');

  // Per-molecule state; flipping entries makes dots migrate between pools.
  let ion = $state(Array.from({ length: N }, () => false));

  function indicesWhere(value) {
    const out = [];
    for (let i = 0; i < N; i++) if (ion[i] === value) out.push(i);
    return out;
  }

  // Reconcile the population with the slider: flip randomly chosen molecules
  // until the count matches, so a pH change reads as migration, not re-drawing.
  $effect(() => {
    const t = target;
    let count = 0;
    for (let i = 0; i < N; i++) if (ion[i]) count++;
    while (count < t) {
      const c = indicesWhere(false);
      ion[c[Math.floor(Math.random() * c.length)]] = true;
      count++;
    }
    while (count > t) {
      const c = indicesWhere(true);
      ion[c[Math.floor(Math.random() * c.length)]] = false;
      count--;
    }
  });

  // Dynamic balance: even at a fixed pH, molecules keep trading places —
  // one dissociates while another re-associates, so the counts hold steady
  // while individuals keep moving.
  let ready = $state(false);
  onMount(() => {
    requestAnimationFrame(() => requestAnimationFrame(() => (ready = true)));
    const id = setInterval(() => {
      const ions = indicesWhere(true);
      const neus = indicesWhere(false);
      if (ions.length && neus.length) {
        ion[ions[Math.floor(Math.random() * ions.length)]] = false;
        ion[neus[Math.floor(Math.random() * neus.length)]] = true;
      }
    }, 1600);
    return () => clearInterval(id);
  });

  // Geometry: two pools of 10 x 6 cells, dots positioned by rank within
  // their pool so departures cause a small, organic reshuffle.
  const COLS = 10;
  const CELL = 16;
  const ROWS = 6;
  const BOX_W = COLS * CELL + 8;
  const BOX_H = ROWS * CELL + 8;
  const GAP = 72;
  const TOP = 22;
  const W = BOX_W * 2 + GAP;
  const H = TOP + BOX_H + 22;

  let dots = $derived.by(() => {
    let li = 0;
    let ri = 0;
    return ion.map((isIon) => {
      const r = isIon ? ri++ : li++;
      const bx = isIon ? BOX_W + GAP : 0;
      return {
        x: bx + 12 + (r % COLS) * CELL,
        y: TOP + 12 + Math.floor(r / COLS) * CELL,
        ion: isIon,
      };
    });
  });

  let nIonised = $derived(dots.filter((d) => d.ion).length);
</script>

<div class="widget" role="group" aria-label="Ionisation explorer for {label}">
  <div class="header">
    <strong>Ionisation explorer:</strong>
    {label} (p<i>K</i><sub>a</sub> = {Number(pka).toFixed(2)})
  </div>

  <label class="row">
    pH
    <input type="range" min="0" max="14" step="0.1" bind:value={ph} />
    <span class="ph">{Number.isNaN(ph) ? '' : ph.toFixed(1)}</span>
  </label>

  <svg
    class="pools"
    class:ready
    viewBox="0 0 {W} {H}"
    role="img"
    aria-label="Of {N} molecules, {N - nIonised} are {neutralName} and {nIonised} are {ionisedName} at pH {ph.toFixed(1)}; molecules continuously trade places between the two forms"
  >
    <rect x="1" y={TOP} width={BOX_W} height={BOX_H} rx="6" class="box" />
    <rect x={BOX_W + GAP} y={TOP} width={BOX_W} height={BOX_H} rx="6" class="box" />

    <text x={BOX_W / 2} y="14" class="pool-label neutral">{neutralName}</text>
    <text x={BOX_W + GAP + BOX_W / 2} y="14" class="pool-label ion">
      {#if kind === 'base'}{ionisedName}{:else}{ionisedName} + H⁺{/if}
    </text>

    <text x={BOX_W + GAP / 2} y={TOP + BOX_H / 2 - 4} class="harpoons">⇌</text>
    {#if kind === 'base'}
      <text x={BOX_W + GAP / 2} y={TOP + BOX_H / 2 + 16} class="hplus">+ H⁺</text>
    {/if}

    {#each dots as d}
      <circle
        r="5"
        class={d.ion ? 'ion' : 'neutral'}
        style="transform: translate({d.x}px, {d.y}px)"
      />
    {/each}

    <text x={BOX_W / 2} y={TOP + BOX_H + 16} class="count">{N - nIonised} of {N}</text>
    <text x={BOX_W + GAP + BOX_W / 2} y={TOP + BOX_H + 16} class="count">{nIonised} of {N}</text>
  </svg>

  <div class="readout">
    <span class="pct">{(frac * 100).toFixed(1)}%</span> ionised at pH {ph.toFixed(1)}
    {#if kind === 'base'}(protonated, BH⁺){:else}(deprotonated, A⁻){/if}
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
  .pool-label {
    text-anchor: middle;
    font-size: 12px;
    font-weight: 600;
    fill: var(--muted);
  }
  .pool-label.ion { fill: var(--accent); }
  .harpoons {
    text-anchor: middle;
    font-size: 22px;
    fill: var(--muted);
  }
  .hplus {
    text-anchor: middle;
    font-size: 11px;
    fill: var(--faint);
  }
  .count {
    text-anchor: middle;
    font-size: 11px;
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
</style>
