<svelte:options customElement="chem-lechatelier" />

<script>
  import { onMount } from 'svelte';

  // A ⇌ B with K = [B]/[A] = 2. Dots carry a side flag; disturbances add or
  // remove dots, then the relax loop converts one molecule at a time until
  // the ratio is back at K.
  const K = 2;
  const MAX = 54;

  let dots = $state([]);
  let nextId = 0;

  function seed() {
    dots = [];
    for (let i = 0; i < 10; i++) dots.push({ id: nextId++, b: false });
    for (let i = 0; i < 20; i++) dots.push({ id: nextId++, b: true });
  }
  seed();

  let nA = $derived(dots.filter((d) => !d.b).length);
  let nB = $derived(dots.length - nA);
  let ratio = $derived(nA === 0 ? Infinity : nB / nA);
  let settled = $derived(Math.abs(nB - K * nA) <= 1);

  function addA() {
    if (dots.length + 9 > MAX) return;
    for (let i = 0; i < 9; i++) dots.push({ id: nextId++, b: false });
  }

  function removeB() {
    let removed = 0;
    for (let i = dots.length - 1; i >= 0 && removed < 9; i--) {
      if (dots[i].b) {
        dots.splice(i, 1);
        removed++;
      }
    }
  }

  onMount(() => {
    // Relaxation: convert one molecule every 350 ms towards B/A = K.
    const relax = setInterval(() => {
      const a = dots.filter((d) => !d.b);
      const b = dots.filter((d) => d.b);
      const diff = b.length - K * a.length;
      if (diff < -1 && a.length > 0) {
        a[Math.floor(Math.random() * a.length)].b = true;
      } else if (diff > 1 && b.length > 0) {
        b[Math.floor(Math.random() * b.length)].b = false;
      }
    }, 350);
    // Dynamic exchange at rest: a one-for-one swap keeps the traffic visible.
    const swap = setInterval(() => {
      const a = dots.filter((d) => !d.b);
      const b = dots.filter((d) => d.b);
      if (a.length && b.length && Math.abs(b.length - K * a.length) <= 1) {
        a[Math.floor(Math.random() * a.length)].b = true;
        b[Math.floor(Math.random() * b.length)].b = false;
      }
    }, 1700);
    return () => {
      clearInterval(relax);
      clearInterval(swap);
    };
  });

  // Two-pool geometry, matching the ionisation explorer's visual language.
  const COLS = 9;
  const CELL = 16;
  const BOX_W = COLS * CELL + 8;
  const BOX_H = 6 * CELL + 8;
  const GAP = 64;
  const TOP = 22;
  const W = BOX_W * 2 + GAP;
  const H = TOP + BOX_H + 22;

  let placed = $derived.by(() => {
    let ai = 0;
    let bi = 0;
    return dots.map((d) => {
      const r = d.b ? bi++ : ai++;
      const bx = d.b ? BOX_W + GAP : 0;
      return {
        id: d.id,
        b: d.b,
        x: bx + 12 + (r % COLS) * CELL,
        y: TOP + 12 + Math.floor(r / COLS) * CELL,
      };
    });
  });

  let ready = $state(false);
  onMount(() => {
    requestAnimationFrame(() => requestAnimationFrame(() => (ready = true)));
  });
</script>

<div class="widget" role="group" aria-label="Le Chatelier explorer for the reaction A to B">
  <div class="header"><strong>Push the balance:</strong> A ⇌ B, and the mixture rests at B : A = 2</div>

  <div class="controls">
    <button class="ctrl" onclick={addA}>add more A</button>
    <button class="ctrl" onclick={removeB}>remove some B</button>
    <button class="ctrl" onclick={seed}>start again</button>
  </div>

  <svg
    class="pools"
    class:ready
    viewBox="0 0 {W} {H}"
    role="img"
    aria-label="Two pools: {nA} molecules of A and {nB} of B; after any disturbance the mixture converts molecules until the ratio returns to 2"
  >
    <rect x="1" y={TOP} width={BOX_W} height={BOX_H} rx="6" class="box" />
    <rect x={BOX_W + GAP} y={TOP} width={BOX_W} height={BOX_H} rx="6" class="box" />
    <text x={BOX_W / 2} y="14" class="pool-label a">A</text>
    <text x={BOX_W + GAP + BOX_W / 2} y="14" class="pool-label b">B</text>
    <text x={BOX_W + GAP / 2} y={TOP + BOX_H / 2 - 4} class="harpoons">⇌</text>

    {#each placed as d (d.id)}
      <circle
        r="5"
        class={d.b ? 'b' : 'a'}
        style="transform: translate({d.x}px, {d.y}px)"
      />
    {/each}

    <text x={BOX_W / 2} y={TOP + BOX_H + 16} class="count">{nA}</text>
    <text x={BOX_W + GAP + BOX_W / 2} y={TOP + BOX_H + 16} class="count">{nB}</text>
  </svg>

  <div class="readout">
    B : A = <span class="ratio">{ratio === Infinity ? '—' : ratio.toFixed(1)}</span>
    {#if settled}
      — at rest, and still trading both ways.
    {:else}
      — disturbed; molecules are converting until the ratio is 2 again.
    {/if}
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
    --warm: #f59e0b;
    --warm-strong: #b45309;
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
    --warm-strong: #fcd34d;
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
  .header { margin-bottom: 0.65rem; }
  .controls {
    display: flex;
    gap: 0.4rem;
    margin-bottom: 0.75rem;
    flex-wrap: wrap;
  }
  .ctrl {
    font: inherit;
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--muted);
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 0.25rem 0.7rem;
    cursor: pointer;
  }
  .ctrl:hover { border-color: var(--faint); }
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
    font-weight: 700;
  }
  .pool-label.a { fill: var(--warm-strong); }
  .pool-label.b { fill: var(--accent); }
  .harpoons {
    text-anchor: middle;
    font-size: 22px;
    fill: var(--muted);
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
  circle.a {
    fill: var(--warm);
    stroke: var(--warm-strong);
    stroke-width: 1;
  }
  circle.b {
    fill: var(--accent);
    stroke: var(--accent-strong);
    stroke-width: 1;
  }
  .pools.ready circle {
    transition: transform 600ms cubic-bezier(0.4, 0, 0.2, 1), fill 250ms, stroke 250ms;
  }
  @media (prefers-reduced-motion: reduce) {
    .pools.ready circle { transition: none; }
  }
  .readout { color: var(--muted); }
  .ratio {
    font-weight: 600;
    color: var(--accent);
    font-variant-numeric: tabular-nums;
  }
</style>
