<svelte:options customElement="chem-titration" />

<script>
  import { scaleLinear } from 'd3-scale';
  import { line } from 'd3-shape';

  // Weak acid (conc `ca` M, volume `va` mL) titrated with strong base (conc `cb` M).
  // With `pka2` set, the sample is instead a fully protonated amino acid
  // (H2A+, supplied as its salt) with two ionisable groups: the curve then
  // shows two buffer plateaus and two equivalence points.
  let { pka = '4.76', pka2 = '', label = 'a weak acid', ca = '0.1', cb = '0.1', va = '25' } = $props();

  let diprotic = $derived(pka2 !== '');

  let pkaNow = $state(NaN);
  let pka2Now = $state(NaN);
  $effect(() => {
    if (Number.isNaN(pkaNow)) pkaNow = Number(pka) || 4.76;
    if (Number.isNaN(pka2Now)) pka2Now = Number(pka2) || 9.7;
  });
  // NaN-safe values for maths and SVG geometry: the state above fills in only
  // after the first effect tick, one render after mount.
  let pk1 = $derived(Number.isNaN(pkaNow) ? Number(pka) || 4.76 : pkaNow);
  let pk2 = $derived(Number.isNaN(pka2Now) ? Number(pka2) || 9.7 : pka2Now);

  const Kw = 1e-14;

  // Exact pH via charge balance, solved by bisection in log space.
  // Monoprotic:  [H+] + [Na+] = [OH-] + [A-]
  // Diprotic (H2A+ from its chloride salt):
  //   [H+] + [Na+] + [H2A+] = [OH-] + [A-] + [Cl-],  [Cl-] = total sample
  function phAt(vb, pkaVal, pka2Val, caN, cbN, vaN, dip) {
    const Ka = Math.pow(10, -pkaVal);
    const vt = vaN + vb;
    const acid = (caN * vaN) / vt;
    const base = (cbN * vb) / vt;
    let f;
    if (dip) {
      const Ka2 = Math.pow(10, -pka2Val);
      f = (h) => {
        const D = h * h + h * Ka + Ka * Ka2;
        const a0 = (h * h) / D;
        const a2 = (Ka * Ka2) / D;
        return h + base + acid * a0 - Kw / h - acid * a2 - acid;
      };
    } else {
      f = (h) => h + base - Kw / h - (acid * Ka) / (Ka + h);
    }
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
  // Volume of base at the (first) equivalence point; plot past the last one.
  let veq = $derived((caN * vaN) / cbN);
  let vmax = $derived(diprotic ? 2.5 * veq : 2 * veq);

  let x = $derived(scaleLinear().domain([0, vmax]).range([M.left, W - M.right]));
  let y = $derived(scaleLinear().domain([0, 14]).range([H - M.bottom, M.top]));

  let points = $derived.by(() => {
    const pts = [];
    const n = 240;
    for (let i = 0; i <= n; i++) {
      const vb = (vmax * i) / n;
      pts.push([vb, phAt(vb, pk1, pk2, caN, cbN, vaN, diprotic)]);
    }
    return pts;
  });

  let path = $derived(
    line()
      .x((p) => x(p[0]))
      .y((p) => y(p[1]))(points)
  );

  // Half-equivalence: pH = pKa, the centre of the buffer region.
  let halfEq = $derived([x(veq / 2), y(pk1)]);
</script>

<div class="widget" role="group" aria-label="Titration curve explorer for {label}">
  <div class="header">
    <strong>Titration curve:</strong>
    {#if diprotic}
      {label}, fully protonated ({caN} M, {vaN} mL), titrated with strong base ({cbN} M)
    {:else}
      {label} ({caN} M, {vaN} mL) titrated with strong base ({cbN} M)
    {/if}
  </div>

  {#if diprotic}
    <label class="row">
      <span>carboxyl p<i>K</i><sub>a</sub></span>
      <input type="range" min="1" max="6" step="0.1" bind:value={pkaNow} />
      <span class="val">{pk1.toFixed(1)}</span>
    </label>
    <label class="row">
      <span>amine p<i>K</i><sub>a</sub></span>
      <input type="range" min="7" max="12" step="0.1" bind:value={pka2Now} />
      <span class="val">{pk2.toFixed(1)}</span>
    </label>
  {:else}
    <label class="row">
      <span>p<i>K</i><sub>a</sub></span>
      <input type="range" min="2" max="10" step="0.1" bind:value={pkaNow} />
      <span class="val">{pk1.toFixed(1)}</span>
    </label>
  {/if}

  <svg viewBox="0 0 {W} {H}" role="img" aria-label="pH against volume of base added{diprotic ? ', with two buffer plateaus' : ''}">
    <!-- buffer region(s): pKa ± 1 -->
    <rect
      x={M.left}
      y={y(Math.min(pk1 + 1, 14))}
      width={x(veq) - M.left}
      height={Math.abs(y(Math.max(pk1 - 1, 0)) - y(Math.min(pk1 + 1, 14)))}
      class="buffer"
    />
    {#if diprotic}
      <rect
        x={x(veq)}
        y={y(Math.min(pk2 + 1, 14))}
        width={x(2 * veq) - x(veq)}
        height={Math.abs(y(Math.max(pk2 - 1, 0)) - y(Math.min(pk2 + 1, 14)))}
        class="buffer"
      />
    {/if}

    {#each y.ticks(7) as t}
      <line x1={M.left} x2={W - M.right} y1={y(t)} y2={y(t)} class="grid" />
      <text x={M.left - 8} y={y(t)} class="tick ytick">{t}</text>
    {/each}
    {#each x.ticks(6) as t}
      <text x={x(t)} y={H - M.bottom + 18} class="tick xtick">{t}</text>
    {/each}

    <path d={path} class="curve" />

    <!-- equivalence point(s) -->
    <line x1={x(veq)} x2={x(veq)} y1={y(0)} y2={y(14)} class="eq" />
    <text x={x(veq) + 6} y={M.top + 10} class="note">{diprotic ? 'all zwitterion' : 'equivalence'}</text>
    {#if diprotic}
      <line x1={x(2 * veq)} x2={x(2 * veq)} y1={y(0)} y2={y(14)} class="eq" />
      <text x={x(2 * veq) + 6} y={M.top + 10} class="note">all anion</text>
    {/if}

    <!-- half-equivalence marker(s): pH = pKa -->
    <circle cx={halfEq[0]} cy={halfEq[1]} r="4" class="dot" />
    <text x={halfEq[0] + 8} y={halfEq[1] - 8} class="note">pH = p<tspan font-style="italic">K</tspan><tspan baseline-shift="sub" font-size="70%">a</tspan>{#if diprotic}<tspan baseline-shift="sub" font-size="70%">1</tspan>{/if}</text>
    {#if diprotic}
      <circle cx={x(1.5 * veq)} cy={y(pk2)} r="4" class="dot" />
      <text x={x(1.5 * veq) + 8} y={y(pk2) - 8} class="note">pH = p<tspan font-style="italic">K</tspan><tspan baseline-shift="sub" font-size="70%">a2</tspan></text>
    {/if}

    <text x={(M.left + W - M.right) / 2} y={H - 6} class="axis-label">volume of base added (mL)</text>
    <text x={12} y={(M.top + H - M.bottom) / 2} class="axis-label" transform="rotate(-90, 12, {(M.top + H - M.bottom) / 2})">pH</text>
  </svg>

  <div class="readout">
    {#if diprotic}
      Two shaded bands, one per group (p<i>K</i><sub>a</sub> ± 1): the molecule buffers near
      {pk1.toFixed(1)} and again near {pk2.toFixed(1)}, and hardly at all on the steep
      climb between them.
    {:else}
      Shaded band: effective buffer region (p<i>K</i><sub>a</sub> ± 1). The curve is flattest at
      half-equivalence, where pH = p<i>K</i><sub>a</sub> = {pk1.toFixed(1)}.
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
    --grid: #e2e8f0;
    --band: #fde68a;
    --band-opacity: 0.45;
    --dot: #dc2626;
  }
  :host([theme='dark']) {
    --bg: #292524;
    --surface: #1c1917;
    --border: #57534e;
    --fg: #e7e5e4;
    --muted: #d6d3d1;
    --faint: #a8a29e;
    --accent: #60a5fa;
    --grid: #44403c;
    --band: #b45309;
    --band-opacity: 0.35;
    --dot: #f87171;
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
    background: var(--surface);
    border-radius: 4px;
  }
  .grid {
    stroke: var(--grid);
    stroke-width: 1;
  }
  .curve {
    fill: none;
    stroke: var(--accent);
    stroke-width: 2.5;
  }
  .buffer {
    fill: var(--band);
    opacity: var(--band-opacity);
  }
  .eq {
    stroke: var(--faint);
    stroke-dasharray: 4 3;
  }
  .dot {
    fill: var(--dot);
  }
  .tick {
    fill: var(--faint);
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
    fill: var(--faint);
    font-size: 11px;
  }
  .axis-label {
    fill: var(--muted);
    font-size: 12px;
    text-anchor: middle;
  }
  .readout {
    margin-top: 0.5rem;
    color: var(--muted);
    font-size: 0.88rem;
  }
</style>
