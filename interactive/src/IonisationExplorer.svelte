<svelte:options customElement="chem-ionisation" />

<script>
  // Attributes arrive as strings from HTML; coerce before maths.
  let { pka = '4.76', label = 'a weak acid', kind = 'acid' } = $props();

  let ph = $state(7.4);

  // Henderson–Hasselbalch:
  //   acid:  % ionised (A⁻)  = 100 / (1 + 10^(pKa − pH))
  //   base:  % ionised (BH⁺) = 100 / (1 + 10^(pH − pKa))
  let ionised = $derived(
    kind === 'base'
      ? 100 / (1 + Math.pow(10, ph - Number(pka)))
      : 100 / (1 + Math.pow(10, Number(pka) - ph))
  );

  let nIonised = $derived(Math.round(ionised));

  // Species names for the equation and legend.
  let neutralName = $derived(kind === 'base' ? 'B' : 'HA');
  let ionisedName = $derived(kind === 'base' ? 'BH⁺' : 'A⁻');

  // 100 molecules, 20 per row. Ionised ones fill from the right so the
  // population drains across the equation's arrow as pH changes.
  const COLS = 20;
  const ROWS = 5;
  let dots = $derived(
    Array.from({ length: COLS * ROWS }, (_, i) => ({
      x: 6 + (i % COLS) * 10,
      y: 6 + Math.floor(i / COLS) * 10,
      ion: i >= COLS * ROWS - nIonised,
    }))
  );
</script>

<div class="widget" role="group" aria-label="Ionisation explorer for {label}">
  <div class="header">
    <strong>Ionisation explorer:</strong>
    {label} (p<i>K</i><sub>a</sub> = {Number(pka).toFixed(2)})
  </div>

  <label class="row">
    pH
    <input type="range" min="0" max="14" step="0.1" bind:value={ph} />
    <span class="ph">{ph.toFixed(1)}</span>
  </label>

  <div class="equation" aria-hidden="true">
    {#if kind === 'base'}
      <span class="species neutral">B</span>
      <span> + H⁺ </span>
      <span class="arrow">⇌</span>
      <span class="species ion">BH⁺</span>
    {:else}
      <span class="species neutral">HA</span>
      <span class="arrow">⇌</span>
      <span> H⁺ + </span>
      <span class="species ion">A⁻</span>
    {/if}
  </div>

  <svg
    class="population"
    viewBox="0 0 {COLS * 10 + 2} {ROWS * 10 + 2}"
    role="img"
    aria-label="Of 100 molecules, {nIonised} are {ionisedName} and {100 - nIonised} are {neutralName} at pH {ph.toFixed(1)}"
  >
    {#each dots as d}
      <circle cx={d.x} cy={d.y} r="3.6" class={d.ion ? 'ion' : 'neutral'} />
    {/each}
  </svg>

  <div class="legend">
    <span><span class="swatch neutral"></span>{neutralName} (un-ionised): <strong>{100 - nIonised}</strong></span>
    <span><span class="swatch ion"></span>{ionisedName} (ionised): <strong>{nIonised}</strong></span>
  </div>

  <div class="bar" aria-hidden="true">
    <div class="fill" style="width: {ionised}%"></div>
  </div>

  <div class="readout">
    <span class="pct">{ionised.toFixed(1)}%</span> ionised at pH {ph.toFixed(1)}
    {#if kind === 'base'}(protonated, BH⁺){:else}(deprotonated, A⁻){/if}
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
    max-width: 32rem;
  }
  .header { margin-bottom: 0.75rem; }
  .row {
    display: flex;
    align-items: center;
    gap: 0.75rem;
  }
  .row input { flex: 1; }
  .ph {
    font-variant-numeric: tabular-nums;
    min-width: 2.5rem;
    text-align: right;
  }
  .equation {
    text-align: center;
    font-size: 1.1rem;
    margin: 0.75rem 0 0.5rem;
    color: #334155;
  }
  .equation .arrow { margin: 0 0.4rem; }
  .species.neutral { color: #475569; font-weight: 600; }
  .species.ion { color: #1d4ed8; font-weight: 600; }
  .population {
    width: 100%;
    height: auto;
    display: block;
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 4px;
  }
  circle.neutral {
    fill: #ffffff;
    stroke: #94a3b8;
    stroke-width: 1;
    transition: fill 150ms, stroke 150ms;
  }
  circle.ion {
    fill: #2563eb;
    stroke: #1d4ed8;
    stroke-width: 1;
    transition: fill 150ms, stroke 150ms;
  }
  .legend {
    display: flex;
    gap: 1.25rem;
    margin: 0.5rem 0;
    font-size: 0.88rem;
    color: #334155;
  }
  .swatch {
    display: inline-block;
    width: 0.7rem;
    height: 0.7rem;
    border-radius: 50%;
    margin-right: 0.35rem;
    vertical-align: -0.05rem;
  }
  .swatch.neutral { background: #ffffff; border: 1px solid #94a3b8; }
  .swatch.ion { background: #2563eb; }
  .bar {
    height: 0.6rem;
    border-radius: 999px;
    background: #e2e8f0;
    margin: 0.25rem 0 0.5rem;
    overflow: hidden;
  }
  .fill {
    height: 100%;
    background: #2563eb;
    transition: width 120ms ease-out;
  }
  .readout { color: #334155; }
  .pct {
    font-weight: 600;
    color: #1d4ed8;
    font-variant-numeric: tabular-nums;
  }
</style>
