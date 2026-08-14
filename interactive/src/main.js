// Importing a component compiled with customElement: true registers its tag.
// (Heavy libraries like 3Dmol.js are dynamically imported inside components,
// so the base bundle stays small — see Mol3D.svelte.)
import './IonisationExplorer.svelte';
import './Mol3D.svelte';
import './TitrationCurve.svelte';
import './McqQuiz.svelte';
import './ChapterProgress.svelte';
import './AtomViewer.svelte';
import './BondExplorer.svelte';
import './DilutionExplorer.svelte';
import './LeChatelier.svelte';
import './Roadmap.svelte';
import './GroupSpot.svelte';
import './Superpose.svelte';

/**
 * Upgrade placeholder divs emitted by plugins/widgets.mjs into custom elements.
 *
 * The MyST pipeline only lets a div's class list through, so widget config is
 * encoded as class tokens: "chem-widget <tag> key=value ..." with URL-encoded
 * values. Keep in sync with plugins/widgets.mjs.
 *
 * The site theme hydrates the whole document with React, so we must not touch
 * anything React can see — no light-DOM children, no attributes. Each widget
 * is mounted inside a shadow root on the placeholder div (invisible to React
 * reconciliation), and upgraded divs are tracked in a WeakSet. The observer
 * watches `document` (never replaced, unlike body) to re-mount widgets after
 * client-side navigation re-renders a page.
 */
const WIDGETS = {
  'chem-ionisation': ['pka', 'kind', 'label', 'start'],
  'chem-mol3d': ['src', 'format', 'view', 'label', 'height', 'zoom'],
  'chem-titration': ['pka', 'label', 'ca', 'cb', 'va'],
  'chem-mcq': ['data'],
  'chem-progress': [],
  'chem-atom': ['element'],
  'chem-bond': ['pair'],
  'chem-dilution': [],
  'chem-lechatelier': [],
  'chem-roadmap': ['part'],
  'chem-groupspot': ['name'],
  'chem-superpose': ['src', 'labels', 'center', 'hl', 'height', 'zoom'],
};

const upgraded = new WeakSet();
// Live widget elements that need their `theme` attribute kept in sync with the
// site theme (the book theme toggles a `dark` class on <html>).
const themed = new Set();

function isDark() {
  return document.documentElement.classList.contains('dark');
}

function applyTheme(el) {
  el.setAttribute('theme', isDark() ? 'dark' : 'light');
}

function upgrade(root) {
  for (const div of root.querySelectorAll('div.chem-widget')) {
    if (upgraded.has(div)) continue;
    const tokens = [...div.classList];
    const tag = tokens.find((t) => Object.hasOwn(WIDGETS, t));
    if (!tag) continue;
    upgraded.add(div);
    const el = document.createElement(tag);
    for (const t of tokens) {
      const i = t.indexOf('=');
      if (i > 0) {
        const key = t.slice(0, i);
        if (WIDGETS[tag].includes(key)) {
          el.setAttribute(key, decodeURIComponent(t.slice(i + 1)));
        }
      }
    }
    applyTheme(el);
    themed.add(el);
    const shadow = div.shadowRoot ?? div.attachShadow({ mode: 'open' });
    shadow.replaceChildren(el);
  }
}

upgrade(document);
new MutationObserver(() => upgrade(document)).observe(document, {
  childList: true,
  subtree: true,
});
new MutationObserver(() => {
  for (const el of themed) {
    if (el.isConnected) applyTheme(el);
    else themed.delete(el);
  }
}).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
