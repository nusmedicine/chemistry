<svelte:options customElement="chem-titration" />

<script>
  import { scaleLinear } from 'd3-scale';
  import { line } from 'd3-shape';

  // Weak acid (conc `ca` M, volume `va` mL) titrated with strong base (conc `cb` M).
  let { pka = '4.76', label = 'a weak acid', ca = '0.1', cb = '0.1', va = '25' } = $props();

  let pkaNow = $state(NaN);
  $effect(() => {
    if (Number.isNaN(pkaNow)) pkaNow = Number(pka) || 4.76;
  });

  const Kw = 1e-14;

  // Exact pH via charge balance, solved by bisection in log space:
  //   [H+] + [Na+] = [OH-] + [A-]
  function phAt(vb, pkaVal, caN, cbN, vaN) {
    const Ka = Math.pow(10, -pkaVal);
    const vt = vaN + vb;
    const acid = (caN * vaN) / vt;
    const base = (cbN * vb) / vt;
    const f = (h) => h + base - Kw / h - (acid * Ka) / (Ka + h);
    let lo = 1e-14;
    let hi = 1;
    for (let i = 0; i < 100; i++) {
      const mid = Math.sqrt(lo * hi);
      if (f(mid) > 0) hi = mid;
      else lo = mid;
    }
    return -Math.log10(Math.sqrt(lo * hi));
  }

  const W = 480;
  const H = 300;
  const M = { top: 16, right: 16, bottom: 42, left: 44 };

  let caN = $derived(Number(ca) || 0.1);
  let cbN = $derived(Number(cb) || 0.1);
  let vaN = $derived(Number(va) || 25);
  // Volume of base at the equivalence point; plot to 2x that.
  let veq = $derived((caN * vaN) / cbN);
  let vmax = $derived(2 * veq);

  let x = $derived(scaleLinear().domain([0, vmax]).range([M.left, W - M.right]));
  let y = $derived(scaleLinear().domain([0, 14]).range([H - M.bottom, M.top]));

  let points = $derived.by(() => {
    const pts = [];
    const n = 240;
    for (let i = 0; i <= n; i++) {
      const vb = (vmax * i) / n;
      pts.push([vb, phAt(vb, pkaNow, caN, cbN, vaN)]);
    }
    return pts;
  });

  let path = $derived(
    line()
      .x((p) => x(p[0]))
      .y((p) => y(p[1]))(points)
  );

  // Half-equivalence: pH = pKa, the centre of the buffer region.
  let halfEq = $derived([x(veq / 2), y(pkaNow)]);
</script>

<div class="widget" role="group" aria-label="Titration curve explorer for {label}">
  <div class="header">
    <strong>Titration curve:</strong>
    {label} ({caN} M, {vaN} mL) titrated with strong base ({cbN} M)
  </div>

  <label class="row">
    <span>p<i>K</i><sub>a</sub></span>
    <input type="range" min="2" max="10" step="0.1" bind:value={pkaNow} />
    <span class="val">{pkaNow.toFixed(1)}</span>
  </label>

  <svg viewBox="0 0 {W} {H}" role="img" aria-label="pH against volume of base added">
    <!-- buffer region: pKa ± 1 -->
    <rect
      x={M.left}
      y={y(Math.min(pkaNow + 1, 14))}
      width={x(veq) - M.left}
      height={Math.abs(y(Math.max(pkaNow - 1, 0)) - y(Math.min(pkaNow + 1, 14)))}
      class="buffer"
    />

    {#each y.ticks(7) as t}
      <line x1={M.left} x2={W - M.right} y1={y(t)} y2={y(t)} class="grid" />
      <text x={M.left - 8} y={y(t)} class="tick ytick">{t}</text>
    {/each}
    {#each x.ticks(6) as t}
      <text x={x(t)} y={H - M.bottom + 18} class="tick xtick">{t}</text>
    {/each}

    <path d={path} class="curve" />

    <!-- equivalence point -->
    <line x1={x(veq)} x2={x(veq)} y1={y(0)} y2={y(14)} class="eq" />
    <text x={x(veq) + 6} y={M.top + 10} class="note">equivalence</text>

    <!-- half-equivalence marker: pH = pKa -->
    <circle cx={halfEq[0]} cy={halfEq[1]} r="4" class="dot" />
    <text x={halfEq[0] + 8} y={halfEq[1] - 8} class="note">pH = p<tspan font-style="italic">K</tspan><tspan baseline-shift="sub" font-size="70%">a</tspan></text>

    <text x={(M.left + W - M.right) / 2} y={H - 6} class="axis-label">volume of base added (mL)</text>
    <text x={12} y={(M.top + H - M.bottom) / 2} class="axis-label" transform="rotate(-90, 12, {(M.top + H - M.bottom) / 2})">pH</text>
  </svg>

  <div class="readout">
    Shaded band: effective buffer region (p<i>K</i><sub>a</sub> ± 1). The curve is flattest at
    half-equivalence, where pH = p<i>K</i><sub>a</sub> = {pkaNow.toFixed(1)}.
  </div>
</div>

<style>
  .widget {
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 1rem;
    margin: 1rem 0;
    font-family: system-ui, sans-serif;
    font-size: 0.95rem;
    background: #f8fafc;
    color: #0f172a;
    max-width: 34rem;
  }
  .header {
    margin-bottom: 0.75rem;
  }
  .row {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.5rem;
  }
  .row input {
    flex: 1;
  }
  .val {
    font-variant-numeric: tabular-nums;
    min-width: 2.2rem;
    text-align: right;
  }
  svg {
    width: 100%;
    height: auto;
    display: block;
    background: #ffffff;
    border-radius: 4px;
  }
  .grid {
    stroke: #e2e8f0;
    stroke-width: 1;
  }
  .curve {
    fill: none;
    stroke: #2563eb;
    stroke-width: 2.5;
  }
  .buffer {
    fill: #fde68a;
    opacity: 0.45;
  }
  .eq {
    stroke: #94a3b8;
    stroke-dasharray: 4 3;
  }
  .dot {
    fill: #dc2626;
  }
  .tick {
    fill: #64748b;
    font-size: 11px;
  }
  .ytick {
    text-anchor: end;
    dominant-baseline: middle;
  }
  .xtick {
    text-anchor: middle;
  }
  .note {
    fill: #475569;
    font-size: 11px;
  }
  .axis-label {
    fill: #334155;
    font-size: 12px;
    text-anchor: middle;
  }
  .readout {
    margin-top: 0.5rem;
    color: #334155;
    font-size: 0.88rem;
  }
</style>
