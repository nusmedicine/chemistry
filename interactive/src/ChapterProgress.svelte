<svelte:options customElement="chem-progress" />

<script>
  import { onMount } from 'svelte';
  import { storageKey, loadState, clearState, CHANGE_EVENT } from './lib/mcqStorage.js';

  // Reads the page's MCQ placeholder divs (light DOM), so it works no matter
  // where on the page it sits or in what order widgets mount.
  let total = $state(0);
  let solved = $state(0);
  let states = $state([]);

  function pageQuestionData() {
    return [...document.querySelectorAll('div.chem-widget.chem-mcq')]
      .map((d) => [...d.classList].find((c) => c.startsWith('data=')))
      .filter(Boolean)
      .map((t) => decodeURIComponent(t.slice(5)));
  }

  function scan() {
    const all = pageQuestionData();
    total = all.length;
    states = all.map((data) => {
      const s = loadState(storageKey(data));
      return !!(s && s.solved);
    });
    solved = states.filter(Boolean).length;
  }

  function resetAll() {
    for (const data of pageQuestionData()) clearState(storageKey(data));
  }

  onMount(() => {
    scan();
    window.addEventListener(CHANGE_EVENT, scan);
    return () => window.removeEventListener(CHANGE_EVENT, scan);
  });
</script>

{#if total > 0}
  <div class="widget" role="status" aria-label="{solved} of {total} questions answered correctly">
    <span class="dots" aria-hidden="true">
      {#each states as done}
        <span class="dot" class:done></span>
      {/each}
    </span>
    <span class="count">
      {solved} of {total} correct{#if solved === total} — all done{/if}
    </span>
    {#if solved > 0}
      <button class="reset" onclick={resetAll}>Reset all</button>
    {/if}
  </div>
{/if}

<style>
  :host {
    --bg: #f8fafc;
    --surface: #ffffff;
    --border: #cbd5e1;
    --fg: #0f172a;
    --faint: #64748b;
    --ok: #16a34a;
  }
  :host([theme='dark']) {
    --bg: #292524;
    --surface: #1c1917;
    --border: #57534e;
    --fg: #e7e5e4;
    --faint: #a8a29e;
    --ok: #4ade80;
  }
  .widget {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 0.55rem 1rem;
    margin: 1rem 0;
    font-family: system-ui, sans-serif;
    font-size: 0.9rem;
    background: var(--bg);
    color: var(--fg);
  }
  .dots {
    display: inline-flex;
    gap: 0.35rem;
  }
  .dot {
    width: 0.65rem;
    height: 0.65rem;
    border-radius: 50%;
    background: var(--surface);
    border: 1.5px solid var(--faint);
  }
  .dot.done {
    background: var(--ok);
    border-color: var(--ok);
  }
  .count {
    flex: 1;
    color: var(--fg);
  }
  .reset {
    font: inherit;
    font-size: 0.85rem;
    color: var(--faint);
    background: none;
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 0.15rem 0.6rem;
    cursor: pointer;
  }
  .reset:hover {
    color: var(--fg);
    border-color: var(--faint);
  }
</style>
