<svelte:options customElement="chem-superpose" />

<script>
  import { onMount } from 'svelte';
  import { assetUrl } from './lib/assetUrl.js';

  // Enantiomer superposition viewer. Loads one SDF holding two records —
  // the second pre-aligned onto the first at the chiral centre and three
  // substituent anchors (see the ch12 figure script) — and offers three
  // views: each twin alone, and both superimposed with the mismatched
  // fourth-substituent pair highlighted. The camera is centred on the
  // chiral centre, so every rotation pivots there. `theme` is stamped by
  // the upgrader.
  let {
    src = '',
    labels = 'A|B',
    center = '0',
    hl = '',
    height = '340',
    zoom = '1',
    theme = 'light',
  } = $props();

  let container;
  let status = $state('loading');
  let error = $state('');
  let viewer = $state(null);
  let models = [];
  let mode = $state('a');

  const BG = { light: '#f8fafc', dark: '#1c1917' };
  const TINT = '#d97706';
  const HL_A = '#16a34a';
  const HL_B = '#d97706';

  const names = $derived(labels.split('|'));

  const CAPTIONS = $derived({
    a: `${names[0]} — drag to rotate about the chiral centre. The green sphere marks the fourth substituent: watch where it sits.`,
    b: `${names[1]} — the mirror form. The same substituent, now amber, sits on the opposite side.`,
    both: 'The best possible match: three groups lie together, and the highlighted pair points opposite ways. No rotation fixes it.',
  });

  let spinning = $state(false);
  function toggleSpin() {
    spinning = !spinning;
    if (viewer) viewer.spin(spinning ? 'y' : false, 0.4);
  }

  $effect(() => {
    if (viewer) {
      viewer.setBackgroundColor(BG[theme] ?? BG.light);
      viewer.render();
    }
  });

  const ELEM_STYLE = { stick: { radius: 0.15 }, sphere: { scale: 0.22 } };

  function applyMode(m) {
    mode = m;
    if (!viewer || models.length < 2) return;
    const [mA, mB] = models;
    const hlSel = { serial: Number(hl) };
    if (m === 'a') {
      mA.show();
      mB.hide();
      mA.setStyle({}, ELEM_STYLE);
      if (hl !== '') mA.setStyle(hlSel, { stick: { radius: 0.15 }, sphere: { scale: 0.45, color: HL_A } });
    } else if (m === 'b') {
      mA.hide();
      mB.show();
      mB.setStyle({}, ELEM_STYLE);
      if (hl !== '') mB.setStyle(hlSel, { stick: { radius: 0.15 }, sphere: { scale: 0.45, color: HL_B } });
    } else {
      mA.show();
      mB.show();
      mA.setStyle({}, ELEM_STYLE);
      mB.setStyle({}, {
        stick: { radius: 0.12, color: TINT },
        sphere: { scale: 0.18, color: TINT },
      });
      if (hl !== '') {
        mA.setStyle(hlSel, { stick: { radius: 0.15 }, sphere: { scale: 0.5, color: HL_A } });
        mB.setStyle(hlSel, { stick: { radius: 0.12, color: TINT }, sphere: { scale: 0.5, color: HL_B } });
      }
    }
    viewer.render();
  }

  onMount(async () => {
    try {
      // Lazy-load 3Dmol.js only when a page actually shows a molecule.
      const mol3dLib = await import('3dmol');
      const resp = await fetch(assetUrl(src));
      if (!resp.ok) throw new Error(`Could not load structures (${resp.status}) from ${src}`);
      const data = await resp.text();
      const v = mol3dLib.createViewer(container, { backgroundColor: BG[theme] ?? BG.light });
      models = v.addModels(data, 'sdf');
      v.setStyle({}, ELEM_STYLE);
      v.zoomTo();
      v.center({ serial: Number(center) });
      const z = Number(zoom) || 1;
      if (z !== 1) v.zoom(z);
      viewer = v;
      applyMode('a');
      status = 'ready';
    } catch (e) {
      status = 'error';
      error = e instanceof Error ? e.message : String(e);
    }
  });
</script>

<div class="widget" role="group" aria-label="Superimposable-or-not viewer for {names[0]} and {names[1]}">
  <div class="tabs" role="tablist">
    <button type="button" class:active={mode === 'a'} onclick={() => applyMode('a')}>{names[0]}</button>
    <button type="button" class:active={mode === 'b'} onclick={() => applyMode('b')}>{names[1]}</button>
    <button type="button" class:active={mode === 'both'} onclick={() => applyMode('both')}>superimpose</button>
    <button type="button" class="spin" class:active={spinning} onclick={toggleSpin} disabled={status !== 'ready'}>
      {spinning ? 'stop spin' : 'spin'}
    </button>
  </div>
  <div class="viewport" style="height: {Number(height) || 340}px" bind:this={container}>
    {#if status === 'loading'}
      <div class="overlay">Loading 3D models…</div>
    {:else if status === 'error'}
      <div class="overlay error">{error}</div>
    {/if}
  </div>
  {#if status === 'ready'}
    <div class="hint">{CAPTIONS[mode]}</div>
  {/if}
</div>

<style>
  :host {
    --bg: #f8fafc;
    --surface: #ffffff;
    --border: #cbd5e1;
    --fg: #0f172a;
    --faint: #64748b;
    --accent: #2563eb;
    --bad: #b91c1c;
  }
  :host([theme='dark']) {
    --bg: #292524;
    --surface: #1c1917;
    --border: #57534e;
    --fg: #e7e5e4;
    --faint: #a8a29e;
    --accent: #60a5fa;
    --bad: #f87171;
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
  .tabs {
    display: flex;
    gap: 0.5rem;
    margin-bottom: 0.75rem;
  }
  .tabs button {
    border: 1px solid var(--border);
    border-radius: 6px;
    background: var(--surface);
    color: var(--fg);
    font: inherit;
    font-size: 0.88rem;
    padding: 0.3rem 0.8rem;
    cursor: pointer;
  }
  .tabs button:hover {
    border-color: var(--accent);
  }
  .tabs button.active {
    border-color: var(--accent);
    color: var(--accent);
    font-weight: 600;
  }
  .tabs button.spin {
    margin-left: auto;
  }
  .tabs button:disabled {
    opacity: 0.5;
    cursor: default;
  }
  .viewport {
    position: relative;
    width: 100%;
    border-radius: 4px;
    overflow: hidden;
  }
  .overlay {
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--faint);
  }
  .overlay.error {
    color: var(--bad);
  }
  .hint {
    margin-top: 0.5rem;
    min-height: 2.2em;
    color: var(--faint);
    font-size: 0.85rem;
  }
</style>
