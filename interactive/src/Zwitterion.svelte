<svelte:options customElement="chem-zwitterion" />

<script>
  import { onMount } from 'svelte';

  // Two-group ionisation explorer in the style of IonisationExplorer: three
  // pools (cation, zwitterion, anion) with molecules migrating between them
  // as pH slides. The doubly-neutral form (NH2 + COOH) is left out of the
  // display: with the carboxyl pKa far below the amine's, its fraction never
  // exceeds ~1 in 10^7. Attributes arrive as strings; coerce before maths.
  let { label = 'alanine', acid = '2.3', base = '9.7' } = $props();

  let ph = $state(7.4);

  // Fraction of amines protonated (NH3+) and carboxyls deprotonated (COO-).
  let pA = $derived(1 / (1 + Math.pow(10, ph - Number(base))));
  let dC = $derived(1 / (1 + Math.pow(10, Number(acid) - ph)));

  let amineCharged = $derived(pA >= 0.5);
  let carbCharged = $derived(dC >= 0.5);
  let net = $derived(pA - dC);

  // The three displayed forms, renormalised without the negligible neutral.
  let fracs = $derived.by(() => {
    const cat = pA * (1 - dC);
    const zwit = pA * dC;
    const an = (1 - pA) * dC;
    const sum = cat + zwit + an || 1;
    return [cat / sum, zwit / sum, an / sum];
  });

  const N = 60;
  let targets = $derived.by(() => {
    const t0 = Math.round(N * fracs[0]);
    const t2 = Math.round(N * fracs[2]);
    return [t0, Math.max(N - t0 - t2, 0), t2];
  });

  // Per-molecule pool (0 cation, 1 zwitterion, 2 anion); reassigning entries
  // makes dots migrate rather than re-draw.
  let pool = $state(Array.from({ length: N }, () => 1));

  function indicesIn(p) {
    const out = [];
    for (let i = 0; i < N; i++) if (pool[i] === p) out.push(i);
    return out;
  }

  $effect(() => {
    const t = targets;
    const counts = [0, 0, 0];
    for (let i = 0; i < N; i++) counts[pool[i]]++;
    let guard = 0;
    while (guard++ < 3 * N) {
      const s = counts.findIndex((c, p) => c > t[p]);
      if (s === -1) break;
      // Prefer the adjacent deficit pool so migration reads as titration.
      const order = s === 0 ? [1, 2] : s === 2 ? [1, 0] : counts[0] < t[0] ? [0, 2] : [2, 0];
      const d = order.find((p) => counts[p] < t[p]);
      if (d === undefined) break;
      const c = indicesIn(s);
      pool[c[Math.floor(Math.random() * c.length)]] = d;
      counts[s]--;
      counts[d]++;
    }
  });

  // Idle two-way trading across one boundary, so the balance reads as
  // dynamic even at rest.
  let ready = $state(false);
  onMount(() => {
    requestAnimationFrame(() => requestAnimationFrame(() => (ready = true)));
    const id = setInterval(() => {
      const pairs = [
        [0, 1],
        [1, 2],
      ].filter(([a, b]) => indicesIn(a).length && indicesIn(b).length);
      if (!pairs.length) return;
      const [a, b] = pairs[Math.floor(Math.random() * pairs.length)];
      const fromA = indicesIn(a);
      const fromB = indicesIn(b);
      pool[fromA[Math.floor(Math.random() * fromA.length)]] = b;
      pool[fromB[Math.floor(Math.random() * fromB.length)]] = a;
    }, 1600);
    return () => clearInterval(id);
  });

  // Geometry: three pools of 7 x 9 cells.
  const COLS = 7;
  const ROWS = 9;
  const CELL = 13;
  const BOX_W = COLS * CELL + 8;
  const BOX_H = ROWS * CELL + 8;
  const GAP = 56;
  const TOP = 34;
  const W = BOX_W * 3 + GAP * 2;
  const H = TOP + BOX_H + 22;

  const POOL_X = [0, BOX_W + GAP, 2 * (BOX_W + GAP)];
  const POOL_LABELS = [
    ['NH₃⁺ · COOH', '+1 cation'],
    ['NH₃⁺ · COO⁻', '0 zwitterion'],
    ['NH₂ · COO⁻', '−1 anion'],
  ];
  const POOL_CLS = ['pos', 'zwit', 'neg'];

  let dots = $derived.by(() => {
    const rank = [0, 0, 0];
    return pool.map((p) => {
      const r = rank[p]++;
      return {
        x: POOL_X[p] + 11 + (r % COLS) * CELL,
        y: TOP + 11 + Math.floor(r / COLS) * CELL,
        p,
      };
    });
  });

  let counts = $derived.by(() => {
    const c = [0, 0, 0];
    for (const d of dots) c[d.p]++;
    return c;
  });

  function pct(f) {
    return (f * 100).toFixed(f * 100 >= 99.5 || f * 100 < 0.05 ? 0 : 1);
  }
</script>

<div class="widget" role="group" aria-label="Zwitterion explorer for {label}">
  <div class="header">
    <strong>Zwitterion explorer:</strong>
    {label} — carboxyl p<i>K</i><sub>a</sub> {Number(acid).toFixed(1)}, amine
    p<i>K</i><sub>a</sub> {Number(base).toFixed(1)}
  </div>

  <label class="row">
    pH
    <input type="range" min="0" max="14" step="0.1" bind:value={ph} />
    <span class="ph">{ph.toFixed(1)}</span>
  </label>

  <div class="molecule" aria-label="At pH {ph.toFixed(1)}, the amine is {amineCharged ? 'protonated, NH3 positive' : 'neutral, NH2'} and the carboxyl is {carbCharged ? 'deprotonated, COO negative' : 'neutral, COOH'}">
    <div class="group">
      <span class="badge" class:pos={amineCharged} class:neu={!amineCharged}>
        {amineCharged ? 'NH₃⁺' : 'NH₂'}
      </span>
      <span class="sub">{pct(pA)}% protonated</span>
    </div>
    <span class="core">—CH(CH₃)—</span>
    <div class="group">
      <span class="badge" class:neg={carbCharged} class:neu={!carbCharged}>
        {carbCharged ? 'COO⁻' : 'COOH'}
      </span>
      <span class="sub">{pct(dC)}% deprotonated</span>
    </div>
  </div>

  <svg
    class="pools"
    class:ready
    viewBox="0 0 {W} {H}"
    role="img"
    aria-label="Of {N} molecules at pH {ph.toFixed(1)}: {counts[0]} cations, {counts[1]} zwitterions, {counts[2]} anions; molecules continuously trade places between neighbouring forms"
  >
    {#each POOL_X as bx, p}
      <rect x={bx + 1} y={TOP} width={BOX_W} height={BOX_H} rx="6" class="box" />
      <text x={bx + BOX_W / 2} y="12" class="pool-label {POOL_CLS[p]}">{POOL_LABELS[p][0]}</text>
      <text x={bx + BOX_W / 2} y="26" class="pool-sub">{POOL_LABELS[p][1]}</text>
      <text x={bx + BOX_W / 2} y={TOP + BOX_H + 16} class="count">{counts[p]} of {N}</text>
    {/each}

    {#each [0, 1] as g}
      <text x={POOL_X[g] + BOX_W + GAP / 2} y={TOP + BOX_H / 2 - 8} class="harpoons">⇌</text>
      <text x={POOL_X[g] + BOX_W + GAP / 2} y={TOP + BOX_H / 2 + 12} class="hplus">− H⁺</text>
    {/each}

    {#each dots as d}
      <circle r="4.5" class={POOL_CLS[d.p]} style="transform: translate({d.x}px, {d.y}px)" />
    {/each}
  </svg>

  <div class="readout">
    Average charge
    <span class="net">{Math.abs(net) < 0.005 ? '0.00' : (net > 0 ? '+' : '−') + Math.abs(net).toFixed(2)}</span>
    at pH {ph.toFixed(1)} — protons leave pool by pool as the pH climbs.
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
    --pos: #d97706;
    --pos-bg: #fef3c7;
    --neg: #2563eb;
    --neg-bg: #dbeafe;
    --zwit: #0d9488;
    --neu: #64748b;
    --neu-bg: #e2e8f0;
  }
  :host([theme='dark']) {
    --bg: #292524;
    --surface: #1c1917;
    --border: #57534e;
    --fg: #e7e5e4;
    --muted: #d6d3d1;
    --faint: #a8a29e;
    --pos: #fbbf24;
    --pos-bg: #78350f;
    --neg: #60a5fa;
    --neg-bg: #1e3a8a;
    --zwit: #2dd4bf;
    --neu: #a8a29e;
    --neu-bg: #44403c;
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
    margin-bottom: 0.6rem;
  }
  .row input { flex: 1; }
  .ph {
    font-variant-numeric: tabular-nums;
    min-width: 2.5rem;
    text-align: right;
  }
  .molecule {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.4rem;
    margin-bottom: 0.6rem;
  }
  .group {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.2rem;
  }
  .badge {
    display: inline-block;
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    font-weight: 600;
    font-size: 1rem;
    border: 1.5px solid;
    transition: background 300ms, color 300ms, border-color 300ms;
  }
  .badge.pos { background: var(--pos-bg); color: var(--pos); border-color: var(--pos); }
  .badge.neg { background: var(--neg-bg); color: var(--neg); border-color: var(--neg); }
  .badge.neu { background: var(--neu-bg); color: var(--muted); border-color: var(--neu); }
  .sub {
    font-size: 0.72rem;
    color: var(--faint);
    font-variant-numeric: tabular-nums;
  }
  .core {
    color: var(--muted);
    font-weight: 600;
    padding-bottom: 1rem;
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
    font-size: 10.5px;
    font-weight: 600;
  }
  .pool-label.pos { fill: var(--pos); }
  .pool-label.zwit { fill: var(--zwit); }
  .pool-label.neg { fill: var(--neg); }
  .pool-sub {
    text-anchor: middle;
    font-size: 10px;
    fill: var(--faint);
  }
  .harpoons {
    text-anchor: middle;
    font-size: 20px;
    fill: var(--muted);
  }
  .hplus {
    text-anchor: middle;
    font-size: 10.5px;
    fill: var(--faint);
  }
  .count {
    text-anchor: middle;
    font-size: 10.5px;
    fill: var(--faint);
  }
  circle {
    cx: 0;
    cy: 0;
  }
  circle.pos { fill: var(--pos); }
  circle.zwit { fill: var(--zwit); }
  circle.neg { fill: var(--neg); }
  .pools.ready circle {
    transition: transform 700ms cubic-bezier(0.4, 0, 0.2, 1), fill 300ms;
  }
  @media (prefers-reduced-motion: reduce) {
    .pools.ready circle { transition: none; }
  }
  .readout {
    color: var(--muted);
    font-size: 0.9rem;
  }
  .net {
    font-weight: 600;
    font-variant-numeric: tabular-nums;
  }
</style>
