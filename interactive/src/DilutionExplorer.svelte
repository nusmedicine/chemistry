<svelte:options customElement="chem-dilution" />

<script>
  // Fixed amount of solute: 2.0 mmol, drawn as 24 particles.
  const N = 24;
  const AMOUNT_MMOL = 2.0;

  let volume = $state(100); // mL

  let conc = $derived(AMOUNT_MMOL / (volume / 1000)); // mmol/L

  // Beaker geometry: water fills from the bottom, height proportional to volume.
  const BX = 20;
  const BW = 150;
  const BY = 12;
  const BH = 150;
  let waterH = $derived((volume / 500) * (BH - 6));

  // Fixed relative positions (deterministic scatter) mapped into the water
  // region, so extra water visibly spreads the same particles apart.
  const seeds = Array.from({ length: N }, (_, i) => {
    const u = (Math.sin(i * 127.1) * 43758.5453) % 1;
    const v = (Math.sin(i * 311.7) * 12543.8571) % 1;
    return [Math.abs(u), Math.abs(v)];
  });

  let dots = $derived(
    seeds.map(([u, v]) => [
      BX + 10 + u * (BW - 20),
      BY + BH - 8 - v * (waterH - 14),
    ])
  );
</script>

<div class="widget" role="group" aria-label="Dilution explorer">
  <div class="header"><strong>Dilution explorer:</strong> add water, keep the particles</div>

  <label class="row">
    volume
    <input type="range" min="100" max="500" step="10" bind:value={volume} />
    <span class="val">{volume} mL</span>
  </label>

  <div class="stage">
    <svg
      viewBox="0 0 190 175"
      role="img"
      aria-label="A beaker holding {volume} millilitres of water with the same {N} solute particles spread through it; concentration {conc.toFixed(1)} millimoles per litre"
    >
      <!-- water -->
      <rect x={BX} y={BY + BH - waterH} width={BW} height={waterH} class="water" rx="3" />
      <!-- beaker outline -->
      <path
        d="M {BX} {BY} L {BX} {BY + BH} L {BX + BW} {BY + BH} L {BX + BW} {BY}"
        class="beaker"
      />
      {#each dots as [x, y]}
        <circle cx={x} cy={y} r="4" class="solute" />
      {/each}
    </svg>

    <div class="readouts">
      <div class="readout">
        <div class="label">amount of solute</div>
        <div class="value fixed">{AMOUNT_MMOL.toFixed(1)} mmol — never changes</div>
      </div>
      <div class="readout">
        <div class="label">concentration</div>
        <div class="value">{conc.toFixed(1)} mmol/L</div>
      </div>
    </div>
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
    --water: #dbeafe;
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
    --water: #1e3a5f;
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
    max-width: 30rem;
  }
  .header { margin-bottom: 0.65rem; }
  .row {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.6rem;
  }
  .row input { flex: 1; }
  .val {
    font-variant-numeric: tabular-nums;
    min-width: 4rem;
    text-align: right;
  }
  .stage {
    display: flex;
    gap: 1rem;
    align-items: center;
  }
  svg {
    width: 190px;
    flex: 0 0 auto;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
  }
  .water {
    fill: var(--water);
    transition: y 150ms ease-out, height 150ms ease-out;
  }
  .beaker {
    fill: none;
    stroke: var(--faint);
    stroke-width: 2;
  }
  .solute {
    fill: var(--accent);
    stroke: var(--accent-strong);
    stroke-width: 1;
    transition: cy 150ms ease-out;
  }
  .readouts {
    display: flex;
    flex-direction: column;
    gap: 0.8rem;
    min-width: 0;
  }
  .label {
    font-size: 0.82rem;
    color: var(--faint);
  }
  .value {
    font-weight: 600;
    color: var(--accent);
    font-variant-numeric: tabular-nums;
  }
  .value.fixed { color: var(--muted); }
</style>
