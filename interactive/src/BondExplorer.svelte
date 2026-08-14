<svelte:options customElement="chem-bond" />

<script>
  // Pauling electronegativities for the elements used in the pair list.
  const EN = {
    H: 2.2, C: 2.55, N: 3.04, O: 3.44, P: 2.19, S: 2.58,
    Na: 0.93, Mg: 1.31, K: 0.82, Ca: 1.0, Cl: 3.16,
  };

  const PAIRS = ['H-H', 'C-H', 'C-C', 'N-H', 'C-O', 'O-H', 'Na-Cl', 'K-Cl', 'Mg-O'];

  let { pair = 'O-H' } = $props();

  let selected = $state('');
  // Fall back through prop -> default so the first render (before any click,
  // and possibly before attributes land) never sees an invalid pair.
  let current = $derived(
    PAIRS.includes(selected) ? selected : PAIRS.includes(pair) ? pair : 'O-H'
  );

  let a = $derived(current.split('-')[0]);
  let b = $derived(current.split('-')[1]);
  // hi = the harder puller, lo = the weaker one.
  let hi = $derived(EN[a] >= EN[b] ? a : b);
  let lo = $derived(EN[a] >= EN[b] ? b : a);
  let delta = $derived(Math.abs(EN[a] - EN[b]));

  // Rough classification bands (a guide, not a law).
  let kind = $derived(delta < 0.4 ? 'equal' : delta < 1.8 ? 'polar' : 'ionic');

  // Geometry: lo atom on the left, hi atom on the right, pair skewed toward hi.
  const AX = 70;
  const BX = 190;
  const CY = 62;
  const R = 26;
  let skew = $derived((Math.min(delta, 1.8) / 1.8) * 34);
  let pairX = $derived(kind === 'ionic' ? BX - 8 : (AX + BX) / 2 + skew);

  // Continuum bar: 0 to 3.3 mapped onto x = 20..240.
  const BAR_Y = 128;
  function barX(d) {
    return 20 + (Math.min(d, 3.3) / 3.3) * 220;
  }

  let caption = $derived.by(() => {
    const gap = `ΔEN = ${delta.toFixed(2)}`;
    if (kind === 'equal') {
      return `${gap} — the pull is near-equal, so the shared pair sits midway. A nonpolar bond.`;
    }
    if (kind === 'polar') {
      return `${gap} — ${hi} pulls harder, so the pair sits closer to ${hi}: ${hi} is δ−, ${lo} is δ+. A polar bond.`;
    }
    return `${gap} — the gap is wide enough that the electron leaves ${lo} altogether: ${lo}⁺ and ${hi}⁻, held by attraction between opposite charges. Ionic.`;
  });
</script>

<div class="widget" role="group" aria-label="Bond polarity explorer">
  <div class="header"><strong>Bond explorer:</strong> who gets the shared electrons?</div>

  <div class="picker">
    {#each PAIRS as p}
      <button class="pick" class:active={p === current} onclick={() => (selected = p)}>
        {p.replace('-', '–')}
      </button>
    {/each}
  </div>

  <svg viewBox="0 0 260 170" role="img" aria-label="{current}: {caption}">
    <!-- bond / atoms -->
    {#if kind !== 'ionic'}
      <line x1={AX} y1={CY} x2={BX} y2={CY} class="bond" />
    {/if}
    <circle cx={AX} cy={CY} r={R} class="atom" />
    <circle cx={BX} cy={CY} r={R} class="atom hi" />
    <text x={AX} y={CY + 5} class="sym">{lo}</text>
    <text x={BX} y={CY + 5} class="sym">{hi}</text>
    <text x={AX} y={CY - R - 8} class="en">{EN[lo].toFixed(2)}</text>
    <text x={BX} y={CY - R - 8} class="en">{EN[hi].toFixed(2)}</text>

    {#if kind === 'polar'}
      <text x={AX} y={CY + R + 18} class="delta plus">&#948;+</text>
      <text x={BX} y={CY + R + 18} class="delta minus">&#948;&#8722;</text>
    {:else if kind === 'ionic'}
      <text x={AX} y={CY + R + 18} class="charge plus">+</text>
      <text x={BX} y={CY + R + 18} class="charge minus">&#8722;</text>
    {/if}

    <!-- the shared / transferred pair -->
    <circle cx={pairX - 5} cy={CY} r="4" class="pair" />
    <circle cx={pairX + 5} cy={CY} r="4" class="pair" />

    <!-- continuum bar -->
    <rect x="20" y={BAR_Y} width={barX(0.4) - 20} height="10" class="band equal-band" />
    <rect x={barX(0.4)} y={BAR_Y} width={barX(1.8) - barX(0.4)} height="10" class="band polar-band" />
    <rect x={barX(1.8)} y={BAR_Y} width={240 - barX(1.8)} height="10" class="band ionic-band" />
    <polygon
      points="{barX(delta) - 5},{BAR_Y - 7} {barX(delta) + 5},{BAR_Y - 7} {barX(delta)},{BAR_Y - 1}"
      class="marker"
    />
    <text x={(20 + barX(0.4)) / 2} y={BAR_Y + 24} class="bandlabel">equal</text>
    <text x={(barX(0.4) + barX(1.8)) / 2} y={BAR_Y + 24} class="bandlabel">unequal (polar)</text>
    <text x={(barX(1.8) + 240) / 2} y={BAR_Y + 24} class="bandlabel">transfer (ionic)</text>
  </svg>

  <div class="caption">{caption}</div>
  <div class="fine">Band edges are a rough guide; real bonds sit on a smooth slide, not in boxes.</div>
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
    --band-equal: #e2e8f0;
    --band-polar: #bfdbfe;
    --band-ionic: #fde68a;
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
    --band-equal: #44403c;
    --band-polar: #1e3a8a;
    --band-ionic: #92400e;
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
  .picker {
    display: flex;
    flex-wrap: wrap;
    gap: 0.3rem;
    margin-bottom: 0.75rem;
  }
  .pick {
    font: inherit;
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--muted);
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 0.2rem 0.55rem;
    cursor: pointer;
  }
  .pick:hover { border-color: var(--faint); }
  .pick.active {
    color: var(--surface);
    background: var(--accent);
    border-color: var(--accent);
  }
  svg {
    width: 100%;
    height: auto;
    display: block;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
  }
  .bond {
    stroke: var(--faint);
    stroke-width: 2;
  }
  .atom {
    fill: var(--bg);
    stroke: var(--faint);
    stroke-width: 1.4;
  }
  .atom.hi { stroke: var(--accent); }
  .sym {
    text-anchor: middle;
    font-size: 15px;
    font-weight: 700;
    fill: var(--fg);
  }
  .en {
    text-anchor: middle;
    font-size: 9.5px;
    fill: var(--faint);
  }
  .delta, .charge {
    font-size: 12px;
    font-weight: 700;
    text-anchor: middle;
  }
  .delta.plus, .charge.plus { fill: var(--warm); }
  .delta.minus, .charge.minus { fill: var(--accent); }
  .pair {
    fill: var(--accent);
    stroke: var(--accent-strong);
    stroke-width: 1;
    transition: cx 400ms ease;
  }
  .band { stroke: none; }
  .equal-band { fill: var(--band-equal); }
  .polar-band { fill: var(--band-polar); }
  .ionic-band { fill: var(--band-ionic); }
  .marker { fill: var(--fg); }
  .bandlabel {
    text-anchor: middle;
    font-size: 9.5px;
    fill: var(--faint);
  }
  .caption {
    margin-top: 0.6rem;
    color: var(--muted);
    font-size: 0.9rem;
  }
  .fine {
    margin-top: 0.3rem;
    color: var(--faint);
    font-size: 0.8rem;
  }
</style>
