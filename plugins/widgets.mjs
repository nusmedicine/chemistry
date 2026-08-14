/**
 * MyST plugin exposing the Svelte-island widgets as directives.
 *
 * The MyST transform pipeline strips unknown raw HTML (custom element tags)
 * and data-* attributes, but preserves a div's class list. So each directive
 * emits <div class="chem-widget <tag> key=value ..."> with values
 * URL-encoded; the widget bundle (injected by scripts/postbuild-widgets.mjs)
 * finds these divs and upgrades them to the real custom elements client-side.
 * Keep the encoding in sync with interactive/src/main.js.
 */

function token(key, value) {
  // Strip surrounding quotes in case an author writes `:pka: "3.5"`.
  const clean = String(value).replace(/^"(.*)"$/, '$1');
  return `${key}=${encodeURIComponent(clean)}`;
}

const ionisation = {
  name: 'chem-ionisation',
  doc: 'Interactive Henderson–Hasselbalch ionisation explorer (pH slider vs % ionised).',
  arg: { type: String, doc: 'Label for the molecule, e.g. "aspirin".' },
  options: {
    pka: { type: String, doc: 'pKa of the ionisable group.', required: true },
    kind: { type: String, doc: '"acid" (default) or "base".' },
  },
  run(data) {
    const classes = [
      'chem-widget',
      'chem-ionisation',
      token('pka', data.options?.pka ?? '7.0'),
      token('kind', data.options?.kind === 'base' ? 'base' : 'acid'),
      token('label', data.arg ?? 'a weak acid'),
    ];
    return [{ type: 'html', value: `<div class="${classes.join(' ')}"></div>` }];
  },
};

const mol3d = {
  name: 'chem-mol3d',
  doc: 'Interactive 3D molecular model (3Dmol.js), loaded from a local structure file.',
  arg: { type: String, doc: 'Label for the molecule, e.g. "caffeine".' },
  options: {
    src: { type: String, doc: 'Path to the structure file (e.g. /structures/caffeine.sdf).', required: true },
    format: { type: String, doc: 'File format: sdf (default), pdb, mol2, xyz.' },
    view: { type: String, doc: 'Render style: stick (default), sphere, line, cartoon.' },
    height: { type: String, doc: 'Viewport height in px (default 320).' },
  },
  run(data) {
    const classes = [
      'chem-widget',
      'chem-mol3d',
      token('src', data.options?.src ?? ''),
      token('format', data.options?.format ?? 'sdf'),
      token('view', data.options?.view ?? 'stick'),
      token('label', data.arg ?? ''),
      token('height', data.options?.height ?? '320'),
    ];
    return [{ type: 'html', value: `<div class="${classes.join(' ')}"></div>` }];
  },
};

const plugin = {
  name: 'Chemistry widgets',
  directives: [ionisation, mol3d],
};

export default plugin;
