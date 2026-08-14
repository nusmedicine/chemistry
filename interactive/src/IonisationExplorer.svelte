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
  .bar {
    height: 0.6rem;
    border-radius: 999px;
    background: #e2e8f0;
    margin: 0.75rem 0 0.5rem;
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
