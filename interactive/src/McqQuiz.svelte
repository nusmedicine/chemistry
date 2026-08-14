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

  // Progress persists per question across visits; the key hashes the full
  // payload, so editing a question invalidates its stored answers.
  function hash(s) {
    let h = 5381;
    for (let i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0;
    return h.toString(36);
  }
  let storageKey = $derived(
    parsed ? `chem-mcq:${location.pathname}:${hash(data)}` : null
  );

  // Feedback state per option index: 'right' | 'wrong' | undefined.
  let tried = $state({});
  let solved = $state(false);

  $effect(() => {
    if (!storageKey) return;
    try {
      const raw = localStorage.getItem(storageKey);
      if (raw) {
        const saved = JSON.parse(raw);
        tried = saved.tried ?? {};
        solved = !!saved.solved;
      }
    } catch {
      /* storage unavailable (private mode etc.) — quiz still works, unsaved */
    }
  });

  function save() {
    try {
      localStorage.setItem(storageKey, JSON.stringify({ tried, solved }));
    } catch {
      /* ignore */
    }
  }

  function choose(i) {
    if (solved) return;
    const opt = parsed.options[i];
    tried = { ...tried, [i]: opt.correct ? 'right' : 'wrong' };
    if (opt.correct) solved = true;
    save();
  }

  function reset() {
    tried = {};
    solved = false;
    try {
      localStorage.removeItem(storageKey);
    } catch {
      /* ignore */
    }
  }

  let anyTried = $derived(Object.keys(tried).length > 0);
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
    <div class="footer">
      <span class="status">
        {#if solved}
          <span class="done">Correct.</span>
        {:else if anyTried}
          <span class="hint">Not yet — try another option.</span>
        {/if}
      </span>
      {#if anyTried}
        <button class="reset" onclick={reset}>Reset</button>
      {/if}
    </div>
  </div>
{/if}

<style>
  :host {
    --bg: #f8fafc;
    --surface: #ffffff;
    --border: #cbd5e1;
    --fg: #0f172a;
    --muted: #475569;
    --faint: #64748b;
    --ok: #16a34a;
    --ok-bg: rgba(22, 163, 74, 0.1);
    --bad: #dc2626;
    --bad-bg: rgba(220, 38, 38, 0.08);
  }
  :host([theme='dark']) {
    --bg: #292524;
    --surface: #1c1917;
    --border: #57534e;
    --fg: #e7e5e4;
    --muted: #d6d3d1;
    --faint: #a8a29e;
    --ok: #4ade80;
    --ok-bg: rgba(74, 222, 128, 0.12);
    --bad: #f87171;
    --bad-bg: rgba(248, 113, 113, 0.12);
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
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 0.55rem 0.75rem;
    cursor: pointer;
    transition: border-color 120ms, background 120ms;
  }
  .option:hover:not(:disabled) {
    border-color: var(--faint);
  }
  .option.right {
    border-color: var(--ok);
    background: var(--ok-bg);
  }
  .option.wrong {
    border-color: var(--bad);
    background: var(--bad-bg);
  }
  .option.muted {
    opacity: 0.55;
    cursor: default;
  }
  .mark {
    min-width: 1rem;
    font-weight: 700;
  }
  .option.right .mark { color: var(--ok); }
  .option.wrong .mark { color: var(--bad); }
  .text { flex: 1; }
  .why {
    display: block;
    margin-top: 0.3rem;
    font-size: 0.88rem;
    font-weight: 400;
    color: var(--muted);
  }
  .footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 0.6rem;
    min-height: 1.2rem;
  }
  .done {
    color: var(--ok);
    font-weight: 600;
  }
  .hint {
    color: var(--faint);
    font-size: 0.88rem;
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
