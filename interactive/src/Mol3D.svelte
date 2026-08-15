<svelte:options customElement="chem-mol3d" />

<script>
  import { onMount } from 'svelte';
  import { assetUrl } from './lib/assetUrl.js';

  // `view` not `style`: a prop named "style" would collide with the host
  // element's HTML style attribute. `theme` is stamped by the upgrader.
  let {
    src = '',
    format = 'sdf',
    view = 'stick',
    label = '',
    height = '320',
    zoom = '1',
    theme = 'light',
  } = $props();

  let container;
  let status = $state('loading');
  let error = $state('');
  let viewer = $state(null);

  const BG = { light: '#f8fafc', dark: '#1c1917' };

  $effect(() => {
    if (viewer) {
      viewer.setBackgroundColor(BG[theme] ?? BG.light);
      viewer.render();
    }
  });

  const STYLES = {
    stick: { stick: { radius: 0.15 }, sphere: { scale: 0.22 } },
    sphere: { sphere: {} },
    line: { line: {} },
    cartoon: { cartoon: { color: 'spectrum' } },
  };

  onMount(async () => {
    try {
      // Lazy-load 3Dmol.js (~1 MB) only when a page actually shows a molecule;
      // Vite splits this into a separate chunk fetched on demand.
      const mol3dLib = await import('3dmol');
      const resp = await fetch(assetUrl(src));
      if (!resp.ok) throw new Error(`Could not load structure (${resp.status}) from ${src}`);
      const data = await resp.text();
      const v = mol3dLib.createViewer(container, { backgroundColor: BG[theme] ?? BG.light });
      v.addModel(data, format);
      v.setStyle({}, STYLES[view] ?? STYLES.stick);
      v.zoomTo();
      const z = Number(zoom) || 1;
      if (z !== 1) v.zoom(z);
      v.render();
      viewer = v;
      status = 'ready';
    } catch (e) {
      status = 'error';
      error = e instanceof Error ? e.message : String(e);
    }
  });
</script>

<div class="widget" role="group" aria-label="3D molecular model{label ? ` of ${label}` : ''}">
  {#if label}
    <div class="header"><strong>3D model:</strong> {label}</div>
  {/if}
  <div class="viewport" style="height: {Number(height) || 320}px" bind:this={container}>
    {#if status === 'loading'}
      <div class="overlay">Loading 3D model…</div>
    {:else if status === 'error'}
      <div class="overlay error">{error}</div>
    {/if}
  </div>
  {#if status === 'ready'}
    <div class="hint">Drag to rotate · scroll to zoom</div>
  {/if}
</div>

<style>
  :host {
    --bg: #f8fafc;
    --border: #cbd5e1;
    --fg: #0f172a;
    --faint: #64748b;
    --bad: #b91c1c;
  }
  :host([theme='dark']) {
    --bg: #292524;
    --border: #57534e;
    --fg: #e7e5e4;
    --faint: #a8a29e;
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
  .header {
    margin-bottom: 0.75rem;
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
    color: var(--faint);
    font-size: 0.85rem;
  }
</style>
