<svelte:options customElement="chem-mol3d" />

<script>
  import { onMount } from 'svelte';

  // `view` not `style`: a prop named "style" would collide with the host
  // element's HTML style attribute.
  let { src = '', format = 'sdf', view = 'stick', label = '', height = '320' } = $props();

  let container;
  let status = $state('loading');
  let error = $state('');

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
      const resp = await fetch(src);
      if (!resp.ok) throw new Error(`Could not load structure (${resp.status}) from ${src}`);
      const data = await resp.text();
      const viewer = mol3dLib.createViewer(container, { backgroundColor: '#f8fafc' });
      viewer.addModel(data, format);
      viewer.setStyle({}, STYLES[view] ?? STYLES.stick);
      viewer.zoomTo();
      viewer.render();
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
  .widget {
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 1rem;
    margin: 1rem 0;
    font-family: system-ui, sans-serif;
    font-size: 0.95rem;
    background: #f8fafc;
    color: #0f172a;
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
    color: #64748b;
  }
  .overlay.error {
    color: #b91c1c;
  }
  .hint {
    margin-top: 0.5rem;
    color: #64748b;
    font-size: 0.85rem;
  }
</style>
