<svelte:options customElement="chem-atom" />

<script>
  // Electron shells for elements up to calcium (2, 8, 8 filling holds here).
  const ELEMENTS = {
    H: { z: 1, name: 'hydrogen', shells: [1], note: 'one electron short of a full first shell — it shares; in water and nearly every molecule in you' },
    He: { z: 2, name: 'helium', shells: [2], note: 'first shell full — reacts with nothing; balloon gas' },
    C: { z: 6, name: 'carbon', shells: [2, 4], note: 'four outer electrons — shares four ways; the scaffold of every biomolecule' },
    N: { z: 7, name: 'nitrogen', shells: [2, 5], note: 'three short of eight — shares; in proteins and DNA' },
    O: { z: 8, name: 'oxygen', shells: [2, 6], note: 'two short of eight — shares, or takes; water, and the air you breathe' },
    Ne: { z: 10, name: 'neon', shells: [2, 8], note: 'outer shell full — inert; shop-sign gas' },
    Na: { z: 11, name: 'sodium', shells: [2, 8, 1], note: 'one spare outer electron — gives it up to become Na⁺; half of table salt, dissolved in every body fluid' },
    Mg: { z: 12, name: 'magnesium', shells: [2, 8, 2], note: 'two spare — becomes Mg²⁺; at the centre of every chlorophyll molecule, a helper in your cells' },
    P: { z: 15, name: 'phosphorus', shells: [2, 8, 5], note: 'shares; the backbone of DNA and of ATP' },
    S: { z: 16, name: 'sulphur', shells: [2, 8, 6], note: 'shares; two amino acids, and the smell of boiled eggs' },
    Cl: { z: 17, name: 'chlorine', shells: [2, 8, 7], note: 'one short of eight — takes one to become Cl⁻; the other half of table salt' },
    K: { z: 19, name: 'potassium', shells: [2, 8, 8, 1], note: 'one spare — becomes K⁺; bananas, and every nerve signal you fire' },
    Ca: { z: 20, name: 'calcium', shells: [2, 8, 8, 2], note: 'two spare — becomes Ca²⁺; bones, teeth, muscle contraction' },
  };
  const ORDER = ['H', 'He', 'C', 'N', 'O', 'Ne', 'Na', 'Mg', 'P', 'S', 'Cl', 'K', 'Ca'];

  let { element = 'C' } = $props();

  let selected = $state('');
  $effect(() => {
    if (!selected) selected = Object.hasOwn(ELEMENTS, element) ? element : 'C';
  });

  let el = $derived(ELEMENTS[selected] ?? ELEMENTS.C);

  const CX = 110;
  const CY = 110;

  let rings = $derived(el.shells.map((_, s) => 34 + s * 24));

  let electrons = $derived.by(() => {
    const out = [];
    el.shells.forEach((n, s) => {
      const r = 34 + s * 24;
      for (let i = 0; i < n; i++) {
        const a = (i / n) * 2 * Math.PI - Math.PI / 2;
        out.push({
          x: CX + r * Math.cos(a),
          y: CY + r * Math.sin(a),
          valence: s === el.shells.length - 1,
        });
      }
    });
    return out;
  });

  let valence = $derived(el.shells[el.shells.length - 1]);
</script>

<div class="widget" role="group" aria-label="Electron shell viewer">
  <div class="header"><strong>Shell viewer:</strong> the body's elements, one at a time</div>

  <div class="picker" role="tablist">
    {#each ORDER as sym}
      <button
        class="pick"
        class:active={sym === selected}
        onclick={() => (selected = sym)}
      >{sym}</button>
    {/each}
  </div>

  <div class="stage">
    <svg
      viewBox="0 0 220 220"
      role="img"
      aria-label="{el.name}: {el.shells.join(', ')} electrons per shell, {valence} in the outer shell"
    >
      {#each rings as r}
        <circle cx={CX} cy={CY} r={r} class="ring" />
      {/each}
      <circle cx={CX} cy={CY} r="22" class="nucleus" />
      <text x={CX} y={CY - 3} class="sym">{selected}</text>
      <text x={CX} y={CY + 11} class="z">{el.z}p</text>
      {#each electrons as e}
        <circle cx={e.x} cy={e.y} r="4.5" class="electron" class:valence={e.valence} />
      {/each}
    </svg>

    <div class="info">
      <div class="name">{el.name}</div>
      <div class="config">
        electrons: {el.shells.join(', ')} —
        <span class="val">{valence} in the outer shell</span>
      </div>
      <div class="note">{el.note}</div>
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
    --nucleus: #e2e8f0;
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
    --nucleus: #44403c;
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
  .stage {
    display: flex;
    gap: 1rem;
    align-items: center;
  }
  svg {
    width: 200px;
    flex: 0 0 auto;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
  }
  .ring {
    fill: none;
    stroke: var(--border);
    stroke-width: 1.2;
  }
  .nucleus {
    fill: var(--nucleus);
    stroke: var(--faint);
    stroke-width: 1;
  }
  .sym {
    text-anchor: middle;
    font-size: 15px;
    font-weight: 700;
    fill: var(--fg);
  }
  .z {
    text-anchor: middle;
    font-size: 9px;
    fill: var(--faint);
  }
  .electron {
    fill: var(--faint);
  }
  .electron.valence {
    fill: var(--accent);
    stroke: var(--accent-strong);
    stroke-width: 1;
  }
  .info { min-width: 0; }
  .name {
    font-weight: 600;
    margin-bottom: 0.2rem;
  }
  .config {
    color: var(--muted);
    font-size: 0.9rem;
    margin-bottom: 0.35rem;
  }
  .val { color: var(--accent); font-weight: 600; }
  .note {
    color: var(--muted);
    font-size: 0.88rem;
  }
  @media (max-width: 480px) {
    .stage { flex-direction: column; align-items: stretch; }
    svg { width: 100%; }
  }
</style>
