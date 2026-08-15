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
import './Zwitterion.svelte';
import './IonPartition.svelte';
import './EnergyProfile.svelte';
import './Coupling.svelte';
import './SteadyState.svelte';
import './HydrogenDrill.svelte';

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
  'chem-titration': ['pka', 'pka2', 'label', 'ca', 'cb', 'va'],
  'chem-mcq': ['data'],
  'chem-progress': [],
  'chem-atom': ['element'],
  'chem-bond': ['pair'],
  'chem-dilution': [],
  'chem-lechatelier': [],
  'chem-roadmap': ['part'],
  'chem-groupspot': ['name'],
  'chem-superpose': ['src', 'labels', 'center', 'hl', 'height', 'zoom'],
  'chem-zwitterion': ['label', 'acid', 'base'],
  'chem-partition': ['label', 'pka', 'kind', 'side', 'home', 'homeph', 'ph', 'min', 'max'],
  'chem-profile': ['label', 'dg', 'ea', 'min', 'max'],
  'chem-coupling': [],
  'chem-steady': [],
  'chem-hydrogens': ['name'],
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

// Styling for the {chem-bridge} prose directive. MyST strips <style> tags and
// per-element classes from content, so the div's class is the only hook: the
// kicker is targeted structurally as the first paragraph. Injected here (after
// hydration) rather than into the served <head>, which React would fight.
const BRIDGE_CSS =
  '.chem-bridge{margin:0 0 1rem}' +
  '.chem-bridge p{margin:0}' +
  '.chem-bridge p:first-child{font-size:0.75rem;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;color:#64748b;margin:0 0 0.25rem}' +
  '.chem-bridge p:not(:first-child){color:#52525b;font-size:0.95em}' +
  '.chem-bridge p:not(:first-child)+p{margin-top:0.5em}' +
  'html.dark .chem-bridge p:first-child{color:#a8a29e}' +
  'html.dark .chem-bridge p:not(:first-child){color:#d6d3d1}';
const bridgeStyle = document.createElement('style');
bridgeStyle.textContent = BRIDGE_CSS;
document.head.appendChild(bridgeStyle);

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
