<svelte:options customElement="chem-mcq" />

<script>
  // `data` is URL-decoded by the upgrader in main.js and holds JSON:
  //   { q: string, options: [{ text, why, correct }] }
  let { data = '' } = $props();

  let parsed = $derived.by(() => {
    try {
      const obj = JSON.parse(data);
      if (obj && obj.q && Array.isArray(obj.options)) return obj;
    } catch {
      /* fall through */
    }
    return null;
  });

  // Feedback state per option index: 'right' | 'wrong' | undefined.
  let tried = $state({});
  let solved = $state(false);

  function choose(i) {
    if (solved) return;
    const opt = parsed.options[i];
    tried = { ...tried, [i]: opt.correct ? 'right' : 'wrong' };
    if (opt.correct) solved = true;
  }
</script>

{#if parsed}
  <div class="widget" role="group" aria-label="Practice question">
    <div class="q">{parsed.q}</div>
    <div class="options">
      {#each parsed.options as opt, i}
        <button
          class="option"
          class:right={tried[i] === 'right'}
          class:wrong={tried[i] === 'wrong'}
          class:muted={solved && tried[i] !== 'right'}
          disabled={solved && tried[i] !== 'right'}
          onclick={() => choose(i)}
        >
          <span class="mark" aria-hidden="true">
            {#if tried[i] === 'right'}✓{:else if tried[i] === 'wrong'}✗{/if}
          </span>
          <span class="text">
            {opt.text}
            {#if tried[i]}
              <span class="why" role="status">{opt.why}</span>
            {/if}
          </span>
        </button>
      {/each}
    </div>
    {#if solved}
      <div class="done">Correct.</div>
    {:else if Object.keys(tried).length > 0}
      <div class="hint">Not yet — try another option.</div>
    {/if}
  </div>
{/if}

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
  }
  .q {
    font-weight: 600;
    margin-bottom: 0.75rem;
  }
  .options {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
  }
  .option {
    display: flex;
    gap: 0.5rem;
    align-items: baseline;
    width: 100%;
    text-align: left;
    font: inherit;
    color: inherit;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 0.55rem 0.75rem;
    cursor: pointer;
    transition: border-color 120ms, background 120ms;
  }
  .option:hover:not(:disabled) {
    border-color: #64748b;
  }
  .option.right {
    border-color: #16a34a;
    background: #f0fdf4;
  }
  .option.wrong {
    border-color: #dc2626;
    background: #fef2f2;
  }
  .option.muted {
    opacity: 0.55;
    cursor: default;
  }
  .mark {
    min-width: 1rem;
    font-weight: 700;
  }
  .option.right .mark { color: #16a34a; }
  .option.wrong .mark { color: #dc2626; }
  .text { flex: 1; }
  .why {
    display: block;
    margin-top: 0.3rem;
    font-size: 0.88rem;
    font-weight: 400;
    color: #475569;
  }
  .done {
    margin-top: 0.6rem;
    color: #16a34a;
    font-weight: 600;
  }
  .hint {
    margin-top: 0.6rem;
    color: #64748b;
    font-size: 0.88rem;
  }
</style>
