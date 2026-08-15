<svelte:options customElement="chem-groupspot" />

<script>
  import { assetUrl } from './lib/assetUrl.js';
  // Find-the-group quiz. Loads a build-time RDKit drawing plus a JSON of
  // group click-regions from /groups/<name>.{svg,json}, inlines the SVG in
  // the shadow root, and overlays invisible hit circles. Quiz-only: the
  // prompt asks for each group in turn; every click answers with what was
  // actually found. No persistence — retry is the point.

  let { name = '' } = $props();

  let svg = $state('');
  let meta = $state(null);
  let failed = $state(false);
  let targetIdx = $state(0);
  let found = $state(new Set());
  let feedback = $state('');
  let tone = $state('idle');

  $effect(() => {
    if (!name || meta) return;
    Promise.all([
      fetch(assetUrl(`groups/${name}.svg`)).then((r) => (r.ok ? r.text() : Promise.reject(r.status))),
      fetch(assetUrl(`groups/${name}.json`)).then((r) => (r.ok ? r.json() : Promise.reject(r.status))),
    ])
      .then(([s, m]) => {
        svg = s;
        meta = m;
      })
      .catch(() => (failed = true));
  });

  const done = $derived(meta != null && found.size >= meta.groups.length);
  const target = $derived(meta && !done ? meta.groups[targetIdx] : null);

  function nextTarget(fromIdx) {
    if (!meta) return;
    for (let step = 1; step <= meta.groups.length; step++) {
      const i = (fromIdx + step) % meta.groups.length;
      if (!found.has(i)) {
        targetIdx = i;
        return;
      }
    }
  }

  function clickGroup(i) {
    if (!meta || done) return;
    const g = meta.groups[i];
    if (i === targetIdx) {
      found = new Set([...found, i]);
      feedback = `The ${g.name}: ${g.blurb}`;
      tone = 'right';
      if (found.size < meta.groups.length) nextTarget(i);
    } else if (found.has(i)) {
      feedback = `Already found — that is the ${g.name}.`;
      tone = 'wrong';
    } else {
      feedback = `Not quite — you found the ${g.name}: ${g.blurb}`;
      tone = 'wrong';
    }
  }

  function clickBackground() {
    if (!meta || done) return;
    feedback = 'Skeleton only there — carbon and hydrogen. The groups sit where other atoms appear.';
    tone = 'wrong';
  }

  function reset() {
    found = new Set();
    targetIdx = 0;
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

<div class="widget" role="group" aria-label="Find the functional groups in {meta?.label ?? name}">
  {#if failed}
    <div class="prompt">Group-spotting exercise for {name} — the structure could not be loaded.</div>
  {:else if !meta}
    <div class="prompt">Loading {name}…</div>
  {:else}
    <div class="prompt">
      {#if done}
        <strong>All {meta.groups.length} found</strong> on {meta.label}.
      {:else}
        <strong>Find the {target.name}</strong> in {meta.label}
      {/if}
      <span class="score">{found.size} of {meta.groups.length} found</span>
    </div>
    <div class="structure">
      {@html svg}
      <svg class="overlay" viewBox="0 0 {meta.w} {meta.h}" aria-hidden="false">
        <rect
          x="0"
          y="0"
          width={meta.w}
          height={meta.h}
          fill="transparent"
          onclick={clickBackground}
        />
        {#each meta.groups as g, i}
          {#if found.has(i)}
            {#each g.points as [x, y]}
              <circle cx={x} cy={y} r="15" class="hit found" />
            {/each}
          {/if}
        {/each}
        {#each meta.groups as g, i}
          {#each g.points as [x, y]}
            <circle
              cx={x}
              cy={y}
              r="15"
              class="hit"
              role="button"
              tabindex={done ? -1 : 0}
              aria-label="structure region"
              onclick={() => clickGroup(i)}
              onkeydown={keyed(() => clickGroup(i))}
            />
          {/each}
        {/each}
      </svg>
    </div>
    <div class="footer">
      <div class="feedback {tone}" aria-live="polite">
        {feedback || 'Click the part of the structure that matches the prompt.'}
      </div>
      {#if found.size > 0 || feedback}
        <button type="button" onclick={reset}>Reset</button>
      {/if}
    </div>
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
    --found-fill: rgba(34, 197, 94, 0.3);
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
    --found-fill: rgba(74, 222, 128, 0.35);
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
  .hit.found {
    fill: var(--found-fill);
    pointer-events: none;
  }
  .footer {
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    margin-top: 0.6rem;
  }
  .feedback {
    flex: 1;
    min-height: 2.6em;
    font-size: 0.88rem;
    color: var(--muted);
  }
  .feedback.right {
    color: var(--right);
  }
  .feedback.wrong {
    color: var(--wrong);
  }
  button {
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
  button:hover {
    border-color: var(--accent);
  }
</style>
