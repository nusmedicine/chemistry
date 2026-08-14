/**
 * Post-build step: ship the Svelte widget bundle with the static site.
 *
 * 1. Copies interactive/dist/chem-widgets.js into _build/html/.
 * 2. Injects <script type="module" src="/chem-widgets.js"> into the <head> of
 *    every built HTML page.
 *
 * Needed because mystmd has no config option for site-wide custom JS yet
 * (jupyter-book/myst-theme#437). Note: this only runs for `myst build --html`;
 * the `myst start` dev server does not load widgets.
 */
import { cpSync, existsSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const OUT = '_build/html';
const DIST = 'interactive/dist';
const STATIC = 'interactive/public';
const BUNDLE_SRC = `${DIST}/chem-widgets.js`;
const BUNDLE_NAME = 'chem-widgets.js';
// BASE_URL is set when deploying under a subpath (e.g. GitHub Pages project site).
const base = (process.env.BASE_URL ?? '').replace(/\/$/, '');
// The theme hydrates the whole document with React, so a plain <script> tag in
// the served HTML causes a hydration mismatch (React error #418). This loader
// removes its own tag during parse — before hydration can see it — then pulls
// in the bundle after the page has loaded.
const SCRIPT_TAG =
  `<script>document.currentScript.remove();` +
  `window.addEventListener("load",function(){import("${base}/${BUNDLE_NAME}")});</script>`;

if (!existsSync(BUNDLE_SRC)) {
  console.error(`Widget bundle not found at ${BUNDLE_SRC} — run "npm run build:widgets" first.`);
  process.exit(1);
}
if (!existsSync(OUT)) {
  console.error(`Build output not found at ${OUT} — run "myst build --html" first.`);
  process.exit(1);
}

// Whole dist tree: base bundle plus lazy-loaded chunks (chem-chunks/), whose
// relative imports resolve against the bundle's URL. Then static assets
// (molecule structure files) from interactive/public.
cpSync(DIST, OUT, { recursive: true });
if (existsSync(STATIC)) cpSync(STATIC, OUT, { recursive: true });

let injected = 0;
function walk(dir) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) {
      walk(path);
    } else if (entry.name.endsWith('.html')) {
      const html = readFileSync(path, 'utf8');
      if (!html.includes(BUNDLE_NAME) && html.includes('</head>')) {
        writeFileSync(path, html.replace('</head>', `${SCRIPT_TAG}</head>`));
        injected += 1;
      }
    }
  }
}
walk(OUT);

console.log(`Widget bundle copied; script tag injected into ${injected} page(s).`);
