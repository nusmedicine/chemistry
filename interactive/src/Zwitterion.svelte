<svelte:options customElement="chem-zwitterion" />

<script>
  // Two-group ionisation explorer: an amino acid's carboxyl and amine each
  // follow their own Henderson–Hasselbalch curve as pH slides, so the badge
  // states, the four-form population bar, and the net charge all update
  // together. Attributes arrive as strings; coerce before maths.
  let { label = 'alanine', acid = '2.3', base = '9.7' } = $props();

  let ph = $state(7.4);

  // Fraction of amines still protonated (NH3+) and carboxyls deprotonated (COO-).
  let pA = $derived(1 / (1 + Math.pow(10, ph - Number(base))));
  let dC = $derived(1 / (1 + Math.pow(10, Number(acid) - ph)));

  let amineCharged = $derived(pA >= 0.5);
  let carbCharged = $derived(dC >= 0.5);
  let net = $derived(pA - dC);

  let species = $derived([
    { name: 'cation (NH₃⁺ and COOH), net +1', short: '+1', f: pA * (1 - dC), cls: 'pos' },
    { name: 'zwitterion (NH₃⁺ and COO⁻), net 0', short: 'zwitterion', f: pA * dC, cls: 'zwit' },
    { name: 'neutral (NH₂ and COOH), net 0', short: 'neutral', f: (1 - pA) * (1 - dC), cls: 'neu' },
    { name: 'anion (NH₂ and COO⁻), net −1', short: '−1', f: (1 - pA) * dC, cls: 'neg' },
  ]);

  let dominant = $derived(species.reduce((a, b) => (b.f > a.f ? b : a)));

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

  <div class="bar" role="img" aria-label="Population at pH {ph.toFixed(1)}: {species.map((s) => pct(s.f) + '% ' + s.name).join(', ')}">
    {#each species as s}
      {#if s.f > 0.002}
        <div class="seg {s.cls}" style="flex-grow: {Math.max(s.f, 0.02)}">
          {#if s.f > 0.12}<span>{s.short}</span>{/if}
        </div>
      {/if}
    {/each}
  </div>

  <div class="readout">
    {pct(dominant.f)}% of molecules are the <strong>{dominant.short === 'zwitterion' ? 'zwitterion' : dominant.short === 'neutral' ? 'neutral form' : dominant.short === '+1' ? 'cation' : 'anion'}</strong>;
    average charge <span class="net">{Math.abs(net) < 0.005 ? '0.00' : (net > 0 ? '+' : '−') + Math.abs(net).toFixed(2)}</span>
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
    --zwit-bg: #ccfbf1;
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
    --zwit-bg: #134e4a;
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
    max-width: 32rem;
  }
  .header { margin-bottom: 0.75rem; }
  .row {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.75rem;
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
    margin-bottom: 0.75rem;
  }
  .group {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.2rem;
  }
  .badge {
    display: inline-block;
    padding: 0.25rem 0.7rem;
    border-radius: 6px;
    font-weight: 600;
    font-size: 1.05rem;
    border: 1.5px solid;
    transition: background 300ms, color 300ms, border-color 300ms;
  }
  .badge.pos { background: var(--pos-bg); color: var(--pos); border-color: var(--pos); }
  .badge.neg { background: var(--neg-bg); color: var(--neg); border-color: var(--neg); }
  .badge.neu { background: var(--neu-bg); color: var(--muted); border-color: var(--neu); }
  .sub {
    font-size: 0.75rem;
    color: var(--faint);
    font-variant-numeric: tabular-nums;
  }
  .core {
    color: var(--muted);
    font-weight: 600;
    padding-bottom: 1.1rem;
  }
  .bar {
    display: flex;
    height: 20px;
    border-radius: 5px;
    overflow: hidden;
    border: 1px solid var(--border);
    margin-bottom: 0.6rem;
  }
  .seg {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-basis: 0;
    min-width: 0;
    transition: flex-grow 300ms;
  }
  .seg span {
    font-size: 0.7rem;
    font-weight: 600;
    white-space: nowrap;
    overflow: hidden;
  }
  .seg.pos { background: var(--pos-bg); color: var(--pos); }
  .seg.zwit { background: var(--zwit-bg); color: var(--zwit); }
  .seg.neu { background: var(--neu-bg); color: var(--muted); }
  .seg.neg { background: var(--neg-bg); color: var(--neg); }
  .readout {
    color: var(--muted);
    font-size: 0.9rem;
  }
  .net {
    font-weight: 600;
    font-variant-numeric: tabular-nums;
  }
</style>
