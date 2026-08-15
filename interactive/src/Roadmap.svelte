<svelte:options customElement="chem-roadmap" />

<script>
  // Part roadmap: a syllabus spine. Acts as dots on a vertical line,
  // chapters as full-width rows (question first, title right). No visible
  // connectors — hovering or focusing a row dims unrelated chapters and
  // explains the cross-act dependencies in the caption line. Click opens
  // the chapter. The `part` attribute selects the data set.

  const PARTS = {
    1: {
      acts: [
        {
          label: 'Structure',
          cls: 'a1',
          chapters: [
            { n: 1, q: 'What are you made of?', t: 'Atoms and elements', slug: 'atoms-and-elements', note: "Its outer electrons become chapter 2's bonds." },
            { n: 2, q: 'How do atoms join?', t: 'Chemical bonding', slug: 'chemical-bonding' },
            { n: 3, q: 'Why do molecules stick?', t: 'Shape and forces', slug: 'shape-and-intermolecular-forces', note: 'Its shapes and attractions decide what dissolves in what — used everywhere after.' },
          ],
        },
        {
          label: 'Change',
          cls: 'a2',
          chapters: [
            { n: 4, q: 'How does matter change?', t: 'Chemical reactions', slug: 'chemical-reactions', note: 'Its reactions are what chapters 6–9 govern.' },
            { n: 5, q: 'How do we count molecules?', t: 'Moles and concentration', slug: 'moles-and-concentration', cls: 'neutral' },
          ],
        },
        {
          label: 'What governs change',
          cls: 'a3',
          chapters: [
            { n: 6, q: 'Where does change rest?', t: 'Equilibrium', slug: 'equilibrium' },
            { n: 7, q: 'Which way, and how fast?', t: 'Energy and rates', slug: 'energy-and-rates' },
          ],
        },
        {
          label: 'Two particles run the body',
          cls: 'a4',
          chapters: [
            { n: 8, q: 'When protons change hands', t: 'Acids, bases, buffers', slug: 'acids-bases-buffers' },
            { n: 9, q: 'When electrons change hands', t: 'Oxidation and reduction', slug: 'redox' },
          ],
        },
      ],
      deps: [
        { from: 2, to: 9, note: "Chapter 9 keeps count of electrons using chapter 2's unequal pull." },
        { from: 5, to: 6, note: "Chapter 6's resting ratio is measured in chapter 5's counting units." },
        { from: 6, to: 8, note: "Chapter 8's acid constants are chapter 6's resting ratios, applied to protons." },
        { from: 7, to: 9, note: "Chapter 9's electron transfers run downhill by chapter 7's energy rules." },
      ],
    },
    2: {
      acts: [
        {
          label: 'The carbon skeleton',
          cls: 'a1',
          chapters: [
            { n: 10, q: 'Why is life built on carbon?', t: 'Carbon frameworks', slug: 'carbon-frameworks' },
          ],
        },
        {
          label: 'What makes molecules distinct',
          cls: 'a2',
          chapters: [
            { n: 11, q: 'Where does the chemistry happen?', t: 'Functional groups', slug: 'functional-groups' },
            { n: 12, q: 'When are two molecules the same?', t: 'Stereochemistry', slug: 'stereochemistry' },
            { n: 13, q: 'What is charged at body pH?', t: 'Acids, amines, ionisation', slug: 'acids-amines-ionisation' },
          ],
        },
        {
          label: 'The reactions of biology',
          cls: 'a3',
          chapters: [
            { n: 14, q: 'What makes C=O reactive?', t: 'Carbonyl chemistry', slug: 'carbonyl-chemistry' },
            { n: 15, q: 'How are molecules joined and split?', t: 'Condensation and hydrolysis', slug: 'condensation-hydrolysis' },
          ],
        },
      ],
      deps: [
        { from: 10, to: 12, note: "Chapter 12's mirror-image pairs stand on chapter 10's four-bonded carbons." },
        { from: 11, to: 13, note: "Chapter 13 gives chapter 11's acidic and basic groups their charge at body pH." },
        { from: 11, to: 14, note: "Chapter 14 works through the most reactive of chapter 11's groups." },
        { from: 12, to: 14, note: "Chapter 14's sugar rings need chapter 12's handedness." },
      ],
    },
    3: {
      acts: [
        {
          label: 'Assembly',
          cls: 'a1',
          chapters: [
            { n: 16, q: 'What do the pieces build?', t: 'The biomolecules', slug: 'biomolecules' },
          ],
        },
        {
          label: 'Transformation',
          cls: 'a2',
          chapters: [
            { n: 17, q: 'What does the body do with them?', t: 'Chemical moves of metabolism', slug: 'metabolism-moves' },
          ],
        },
        {
          label: 'Recognition',
          cls: 'a3',
          chapters: [
            { n: 18, q: 'How do molecules recognise each other?', t: 'Molecular recognition', slug: 'molecular-recognition' },
          ],
        },
        {
          label: 'Drugs',
          cls: 'a4',
          chapters: [
            { n: 19, q: 'What makes a molecule a medicine?', t: 'The chemistry of drugs', slug: 'drug-chemistry' },
          ],
        },
      ],
      deps: [
        { from: 16, to: 18, note: "Chapter 18 re-reads chapter 16's molecules through the forces between them." },
        { from: 17, to: 19, note: "Chapter 19's drug metabolism reuses chapter 17's chemical moves." },
      ],
    },
  };

  let { part = '1' } = $props();

  const data = $derived(PARTS[Number(part)] ?? PARTS[1]);
  const chapters = $derived(data.acts.flatMap((a) => a.chapters));

  let active = $state(null);

  const related = $derived.by(() => {
    if (active == null) return null;
    const set = new Set([active]);
    for (const d of data.deps) {
      if (d.from === active) set.add(d.to);
      if (d.to === active) set.add(d.from);
    }
    return set;
  });

  const caption = $derived.by(() => {
    if (active == null) return 'Hover a chapter to see what it builds on; click a chapter to open it.';
    const hits = data.deps.filter((d) => d.from === active || d.to === active);
    if (hits.length) return hits.map((d) => d.note).join(' ');
    const c = chapters.find((ch) => ch.n === active);
    return c?.note ?? `Chapter ${active} · ${c?.t ?? ''}`;
  });

  // Chapters are siblings of this page in the URL tree, but the page may be
  // served as /roadmap (file) or /roadmap/ (directory) — resolve from the
  // parent so both work, including under a BASE_URL subpath.
  function chapterHref(slug) {
    return window.location.pathname.endsWith('/') ? `../${slug}` : slug;
  }
</script>

<div class="widget">
  <div class="spine">
    {#each data.acts as act}
      <div class="act {act.cls}"><span class="dot"></span>{act.label}</div>
      {#each act.chapters as c}
        <a
          class="row"
          class:dim={related != null && !related.has(c.n)}
          href={chapterHref(c.slug)}
          aria-label="Chapter {c.n}, {c.t}: {c.q}"
          onmouseenter={() => (active = c.n)}
          onmouseleave={() => (active = null)}
          onfocus={() => (active = c.n)}
          onblur={() => (active = null)}
        >
          <span class="chip {c.cls ?? act.cls}">{c.n}</span>
          <span class="q">{c.q}</span>
          <span class="t">{c.t}</span>
        </a>
      {/each}
    {/each}
  </div>
  <div class="caption" aria-live="polite">{caption}</div>
</div>

<style>
  :host {
    --bg: #f8fafc;
    --surface: #ffffff;
    --border: #cbd5e1;
    --fg: #0f172a;
    --muted: #64748b;
    --accent: #2563eb;
    --a1: #2563eb;
    --a1-bg: #dbeafe;
    --a1-fg: #1e40af;
    --a2: #d97706;
    --a2-bg: #fef3c7;
    --a2-fg: #92400e;
    --a3: #0d9488;
    --a3-bg: #ccfbf1;
    --a3-fg: #115e59;
    --a4: #db2777;
    --a4-bg: #fce7f3;
    --a4-fg: #9d174d;
    --n: #94a3b8;
    --n-bg: #e2e8f0;
    --n-fg: #334155;
  }
  :host([theme='dark']) {
    --bg: #1c1917;
    --surface: #292524;
    --border: #57534e;
    --fg: #e7e5e4;
    --muted: #a8a29e;
    --accent: #60a5fa;
    --a1: #60a5fa;
    --a1-bg: #1e3a8a;
    --a1-fg: #dbeafe;
    --a2: #fbbf24;
    --a2-bg: #78350f;
    --a2-fg: #fef3c7;
    --a3: #2dd4bf;
    --a3-bg: #134e4a;
    --a3-fg: #ccfbf1;
    --a4: #f472b6;
    --a4-bg: #831843;
    --a4-fg: #fce7f3;
    --n: #94a3b8;
    --n-bg: #334155;
    --n-fg: #e2e8f0;
  }
  .widget {
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1.25rem;
    margin: 1rem 0;
    background: var(--bg);
    color: var(--fg);
    font-family: system-ui, sans-serif;
  }
  .spine {
    position: relative;
    padding-left: 34px;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .spine::before {
    content: '';
    position: absolute;
    left: 8px;
    top: 12px;
    bottom: 16px;
    width: 2px;
    border-radius: 1px;
    background: var(--border);
  }
  .act {
    position: relative;
    font-weight: 600;
    font-size: 0.95rem;
    margin: 12px 0 2px;
  }
  .act:first-child {
    margin-top: 0;
  }
  .act .dot {
    position: absolute;
    left: -31px;
    top: 3px;
    width: 12px;
    height: 12px;
    border-radius: 50%;
  }
  .act.a1 { color: var(--a1-fg); }
  .act.a2 { color: var(--a2-fg); }
  .act.a3 { color: var(--a3-fg); }
  .act.a4 { color: var(--a4-fg); }
  .act.a1 .dot { background: var(--a1); }
  .act.a2 .dot { background: var(--a2); }
  .act.a3 .dot { background: var(--a3); }
  .act.a4 .dot { background: var(--a4); }
  .row {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px 12px;
    padding: 10px 14px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    text-decoration: none;
    color: var(--fg);
    transition: opacity 0.15s, border-color 0.15s;
  }
  .row:hover,
  .row:focus-visible {
    border-color: var(--accent);
    outline: none;
  }
  .row.dim {
    opacity: 0.4;
  }
  .chip {
    flex: none;
    min-width: 26px;
    height: 22px;
    padding: 0 6px;
    border-radius: 6px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 0.8rem;
    font-weight: 600;
  }
  .chip.a1 { background: var(--a1-bg); color: var(--a1-fg); }
  .chip.a2 { background: var(--a2-bg); color: var(--a2-fg); }
  .chip.a3 { background: var(--a3-bg); color: var(--a3-fg); }
  .chip.a4 { background: var(--a4-bg); color: var(--a4-fg); }
  .chip.neutral { background: var(--n-bg); color: var(--n-fg); }
  .q {
    font-weight: 600;
    font-size: 0.95rem;
  }
  .t {
    margin-left: auto;
    color: var(--muted);
    font-size: 0.85rem;
    text-align: right;
  }
  .caption {
    margin-top: 0.75rem;
    min-height: 2.5em;
    font-size: 0.88rem;
    color: var(--fg);
    opacity: 0.85;
  }
</style>
