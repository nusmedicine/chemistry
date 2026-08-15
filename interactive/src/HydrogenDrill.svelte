<svelte:options customElement="chem-hydrogens" />

<script>
  import { assetUrl } from './lib/assetUrl.js';
  // Implied-hydrogen drill on a skeletal formula. Loads a build-time RDKit
  // drawing plus a JSON of carbon positions, hydrogen counts and tag
  // directions from /hydrogens/<name>.{svg,json} (baked by
  // scripts/figures/ch10_frameworks.py), inlines the SVG in the shadow root
  // and overlays invisible hit circles on every carbon, the same machinery as
  // the group-spotting quiz. Click a carbon, choose 0-3; a right answer pins
  // an H tag where the implied hydrogens would sit; a wrong one gets a
  // bond-counting hint (ring corners get the ring hint), never the number.
  // When every carbon is tagged the molecular formula is assembled from the
  // tags plus the hydrogens written out on other atoms. No persistence.

  let { name = '' } = $props();

  let svg = $state('');
  let meta = $state(null);
  let failed = $state(false);
  let sel = $state(-1);
  let done = $state(new Set());
  let feedback = $state('');
  let tone = $state('idle');

  $effect(() => {
    if (!name || meta) return;
    Promise.all([
      fetch(assetUrl(`hydrogens/${name}.svg`)).then((r) => (r.ok ? r.text() : Promise.reject(r.status))),
      fetch(assetUrl(`hydrogens/${name}.json`)).then((r) => (r.ok ? r.json() : Promise.reject(r.status))),
    ])
      .then(([s, m]) => {
        svg = s;
        meta = m;
      })
      .catch(() => (failed = true));
  });

  const SUB = ['₀', '₁', '₂', '₃'];
  const total = $derived(meta ? meta.carbons.length : 0);
  const finished = $derived(meta != null && done.size >= total);
  const hOnCarbon = $derived(meta ? meta.carbons.reduce((s, c) => s + c.h, 0) : 0);

  function tagText(h) {
    return h === 0 ? '0' : 'H' + (h > 1 ? SUB[h] : '');
  }

  function pickCarbon(i) {
    if (!meta || finished) return;
    if (done.has(i)) {
      feedback = 'That one is tagged already.';
      tone = 'idle';
      return;
    }
    sel = i;
    feedback = 'Now choose the number below.';
    tone = 'idle';
  }

  function answer(h) {
    if (!meta || sel < 0) return;
    const c = meta.carbons[sel];
    const drawn = 4 - c.h;
    if (h === c.h) {
      done = new Set([...done, sel]);
      feedback =
        c.h === 0
          ? 'Yes. All four of that carbon’s bonds are drawn, so it holds no hydrogen.'
          : `Yes. ${drawn} drawn ${drawn === 1 ? 'bond' : 'bonds'} at that carbon, so it fills up with ${c.h} hydrogen${c.h > 1 ? 's' : ''}.`;
      tone = 'right';
      sel = -1;
    } else {
      feedback = c.ring
        ? `Not ${h}. Count the drawn bonds again: the ring alone uses three of that carbon’s four${c.h === 0 ? ', and the bond leading out of the ring is the fourth' : ''}.`
        : `Not ${h}. Count the drawn bonds at that carbon again, with a double bond counting as two, and fill up to four.`;
      tone = 'wrong';
    }
  }

  function reset() {
    sel = -1;
    done = new Set();
    feedback = '';
    tone = 'idle';
  }

  function keyed(fn) {
    return (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        fn();
      }
    };
  }
</script>

<div class="widget" role="group" aria-label="Implied-hydrogen drill on {meta?.label ?? name}">
  {#if failed}
    <div class="prompt">Hydrogen drill for {name} — the structure could not be loaded.</div>
  {:else if !meta}
    <div class="prompt">Loading {name}…</div>
  {:else}
    <div class="prompt">
      <span>
        {#if finished}
          <strong>All {total} carbons tagged</strong> on {meta.label}.
        {:else if sel < 0}
          <strong>Click a carbon</strong> in {meta.label}
        {:else}
          <strong>How many hydrogens</strong> on the marked carbon?
        {/if}
      </span>
      <span class="score">{done.size} of {total} carbons</span>
    </div>
    <div class="structure">
      {@html svg}
      <svg class="overlay" viewBox="0 0 {meta.w} {meta.h}" aria-hidden="false">
        {#each meta.carbons as c, i}
          <circle
            cx={c.x}
            cy={c.y}
            r="14"
            class="hit"
            class:sel={i === sel}
            class:done={done.has(i)}
            role="button"
            tabindex={done.has(i) || finished ? -1 : 0}
            aria-label="carbon {i + 1}{done.has(i) ? `, ${c.h} hydrogens` : ''}"
            onclick={() => pickCarbon(i)}
            onkeydown={keyed(() => pickCarbon(i))}
          />
        {/each}
        {#each meta.carbons as c, i}
          {#if done.has(i)}
            <rect class="tagbg" x={c.x + c.ux * 19 - 11} y={c.y + c.uy * 19 - 9} width="22" height="15" rx="4" />
            <text class="tag" x={c.x + c.ux * 19} y={c.y + c.uy * 19 + 3.5}>{tagText(c.h)}</text>
          {/if}
        {/each}
      </svg>
    </div>
    <div class="choices">
      <span class="lbl">hydrogens on that carbon:</span>
      {#each [0, 1, 2, 3] as h}
        <button type="button" disabled={sel < 0 || finished} onclick={() => answer(h)}>{h}</button>
      {/each}
    </div>
    <div class="footer">
      <div class="feedback {tone}" aria-live="polite">
        {feedback || 'Click any corner or line end, then choose how many hydrogens it holds.'}
      </div>
      {#if done.size > 0 || tone !== 'idle'}
        <button type="button" class="reset" onclick={reset}>Reset</button>
      {/if}
    </div>
    {#if finished}
      <div class="summary">
        Hydrogens on carbon: <strong>{hOnCarbon}</strong>, plus <strong>{meta.heteroH}</strong> written out on
        other atoms, so {hOnCarbon + meta.heteroH} in all. Molecular formula <strong>{meta.formula}</strong>.
      </div>
    {/if}
  {/if}
</div>

<style>
  :host {
    --bg: #f8fafc;
    --surface: #ffffff;
    --border: #cbd5e1;
    --fg: #0f172a;
    --muted: #64748b;
    --accent: #2563eb;
    --right: #15803d;
    --wrong: #b45309;
    --tag: #15803d;
    --sel: rgba(37, 99, 235, 0.18);
  }
  :host([theme='dark']) {
    --bg: #1c1917;
    --surface: #292524;
    --border: #57534e;
    --fg: #e7e5e4;
    --muted: #a8a29e;
    --accent: #60a5fa;
    --right: #4ade80;
    --wrong: #fbbf24;
    --tag: #15803d;
    --sel: rgba(96, 165, 250, 0.25);
  }
  .widget {
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1rem;
    margin: 1rem 0;
    background: var(--bg);
    color: var(--fg);
    font-family: system-ui, sans-serif;
    font-size: 0.95rem;
    max-width: 30rem;
  }
  .prompt {
    display: flex;
    align-items: baseline;
    gap: 0.75rem;
    margin-bottom: 0.6rem;
  }
  .score {
    margin-left: auto;
    color: var(--muted);
    font-size: 0.85rem;
    white-space: nowrap;
  }
  /* The RDKit drawing is black-on-white; the panel stays white in both themes,
     so the tags are drawn in fixed colours against it. */
  .structure {
    position: relative;
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 6px;
    overflow: hidden;
  }
  .structure :global(svg) {
    display: block;
    width: 100%;
    height: auto;
  }
  .overlay {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
  }
  .hit {
    fill: transparent;
    cursor: pointer;
    outline: none;
  }
  .hit:focus-visible {
    stroke: var(--accent);
    stroke-width: 2;
  }
  .hit.sel { fill: var(--sel); }
  .hit.done { cursor: default; }
  .tagbg { fill: #ffffff; stroke: var(--tag); stroke-width: 1.2; }
  .tag {
    font: 700 12px system-ui, sans-serif;
    fill: var(--tag);
    text-anchor: middle;
    pointer-events: none;
  }
  .choices {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    margin-top: 0.6rem;
    flex-wrap: wrap;
  }
  .choices .lbl { font-size: 0.88rem; color: var(--muted); margin-right: 0.2rem; }
  .choices button {
    min-width: 2.4rem;
    font: inherit;
    font-size: 0.9rem;
    font-weight: 600;
    padding: 0.3rem 0.6rem;
    border: 1px solid var(--border);
    border-radius: 6px;
    background: var(--surface);
    color: var(--fg);
    cursor: pointer;
  }
  .choices button:hover:not(:disabled) { border-color: var(--accent); color: var(--accent); }
  .choices button:disabled { opacity: 0.4; cursor: default; }
  .footer {
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    margin-top: 0.5rem;
  }
  .feedback {
    flex: 1;
    min-height: 2.6em;
    font-size: 0.88rem;
    color: var(--muted);
  }
  .feedback.right { color: var(--right); }
  .feedback.wrong { color: var(--wrong); }
  .reset {
    flex: none;
    border: 1px solid var(--border);
    border-radius: 6px;
    background: var(--surface);
    color: var(--fg);
    font: inherit;
    font-size: 0.85rem;
    padding: 0.25rem 0.7rem;
    cursor: pointer;
  }
  .reset:hover { border-color: var(--accent); }
  .summary { margin-top: 0.5rem; font-size: 0.9rem; }
</style>
