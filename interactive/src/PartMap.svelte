<svelte:options customElement="chem-part-map" />

<script>
  // Part I map: nine chapters in four question-framed acts, with the
  // cross-act dependency links drawn dashed. Hover/focus a chapter to see
  // what it builds on; click to open it. Layout is fixed in viewBox units.

  const acts = [
    { label: 'Structure', cls: 'a1', top: 8 },
    { label: 'Change', cls: 'a2', top: 148 },
    { label: 'What governs change', cls: 'a3', top: 288 },
    { label: 'Two particles run the body', cls: 'a4', top: 428 },
  ];

  const nodes = [
    { n: 1, q: 'What are you made of?', t: 'Atoms and elements', slug: 'atoms-and-elements', x: 20, y: 48, w: 224, cls: 'a1', note: "Its outer electrons become chapter 2's bonds." },
    { n: 2, q: 'How do atoms join?', t: 'Chemical bonding', slug: 'chemical-bonding', x: 268, y: 48, w: 224, cls: 'a1' },
    { n: 3, q: 'Why do molecules stick?', t: 'Shape and forces', slug: 'shape-and-intermolecular-forces', x: 516, y: 48, w: 224, cls: 'a1', note: 'Its shapes and attractions decide what dissolves in what — used everywhere after.' },
    { n: 4, q: 'How does matter change?', t: 'Chemical reactions', slug: 'chemical-reactions', x: 110, y: 188, w: 250, cls: 'a2', note: 'Its reactions are what chapters 6–9 govern.' },
    { n: 5, q: 'How do we count molecules?', t: 'Moles and concentration', slug: 'moles-and-concentration', x: 400, y: 188, w: 250, cls: 'neutral' },
    { n: 6, q: 'Where does change rest?', t: 'Equilibrium', slug: 'equilibrium', x: 110, y: 328, w: 250, cls: 'a3' },
    { n: 8, q: 'Which way, and how fast?', t: 'Energy and rates', slug: 'energy-and-rates', x: 400, y: 328, w: 250, cls: 'a3' },
    { n: 7, q: 'When protons change hands', t: 'Acids, bases, buffers', slug: 'acids-bases-buffers', x: 100, y: 468, w: 260, cls: 'a4' },
    { n: 9, q: 'When electrons change hands', t: 'Oxidation and reduction', slug: 'redox', x: 400, y: 468, w: 260, cls: 'a4' },
  ];

  // Solid arrows: reading flow within and between acts.
  const seq = [
    [248, 76, 264, 76],
    [496, 76, 512, 76],
    [364, 216, 396, 216],
    [364, 356, 396, 356],
    [364, 496, 396, 496],
    [380, 122, 380, 142],
    [380, 262, 380, 282],
    [380, 402, 380, 422],
  ];

  // Dashed links: dependencies that skip a band (or would otherwise be
  // easy to miss). Kept deliberately few.
  const deps = [
    { from: 2, to: 9, d: 'M 492 84 C 700 190, 764 400, 650 464', note: "Chapter 9 keeps count of electrons using chapter 2's unequal pull." },
    { from: 5, to: 6, d: 'M 500 246 C 460 300, 330 286, 274 324', note: "Chapter 6's resting ratio is measured in chapter 5's counting units." },
    { from: 6, to: 7, d: 'M 232 386 C 231 416, 230 434, 230 462', note: "Chapter 7's acid constants are chapter 6's resting ratios, applied to protons." },
    { from: 8, to: 9, d: 'M 528 386 C 529 416, 530 434, 530 462', note: "Chapter 9's electron transfers run downhill by chapter 8's energy rules." },
  ];

  let active = $state(null);

  const related = $derived.by(() => {
    if (active == null) return null;
    const set = new Set([active]);
    for (const d of deps) {
      if (d.from === active) set.add(d.to);
      if (d.to === active) set.add(d.from);
    }
    return set;
  });

  const caption = $derived.by(() => {
    if (active == null) return 'Hover a chapter to see what it builds on; click a chapter to open it.';
    const hits = deps.filter((d) => d.from === active || d.to === active);
    if (hits.length) return hits.map((d) => d.note).join(' ');
    const node = nodes.find((nd) => nd.n === active);
    return node?.note ?? `Chapter ${active} · ${node?.t ?? ''}`;
  });

  function isHot(d) {
    return active != null && (d.from === active || d.to === active);
  }

  // Chapters are siblings of this page in the URL tree, but the page may be
  // served as /part1-map (file) or /part1-map/ (directory) — resolve from
  // the parent so both work, including under a BASE_URL subpath.
  function chapterHref(slug) {
    const path = window.location.pathname;
    return path.endsWith('/') ? `../${slug}` : slug;
  }
</script>

<div class="widget">
  <svg viewBox="0 0 768 556" role="group" aria-label="Map of Part I: nine chapters in four groups, with arrows showing how they build on one another">
    <defs>
      <marker id="m-seq" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M0 1L8 5L0 9z" style="fill: var(--muted)" />
      </marker>
      <marker id="m-dep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M0 1L8 5L0 9z" style="fill: var(--dep)" />
      </marker>
      <marker id="m-hot" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
        <path d="M0 1L8 5L0 9z" style="fill: var(--accent)" />
      </marker>
    </defs>

    {#each acts as act}
      <rect class="band" x="8" y={act.top} width="744" height="112" rx="10" />
      <text class="actlabel {act.cls}" x="24" y={act.top + 26}>{act.label}</text>
    {/each}

    <g class:dim={active != null}>
      {#each seq as [x1, y1, x2, y2]}
        <line class="seq" {x1} {y1} {x2} {y2} marker-end="url(#m-seq)" />
      {/each}
    </g>

    {#each deps as dep}
      <path
        class="dep"
        class:hot={isHot(dep)}
        class:dim={active != null && !isHot(dep)}
        d={dep.d}
        marker-end={isHot(dep) ? 'url(#m-hot)' : 'url(#m-dep)'}
      />
    {/each}

    {#each nodes as node}
      <a
        href={chapterHref(node.slug)}
        aria-label="Chapter {node.n}, {node.t}: {node.q}"
        onmouseenter={() => (active = node.n)}
        onmouseleave={() => (active = null)}
        onfocus={() => (active = node.n)}
        onblur={() => (active = null)}
      >
        <g class="node {node.cls}" class:dim={related != null && !related.has(node.n)}>
          <rect x={node.x} y={node.y} width={node.w} height="56" rx="8" />
          <text class="q" x={node.x + node.w / 2} y={node.y + 25}>{node.q}</text>
          <text class="sub" x={node.x + node.w / 2} y={node.y + 44}>Ch {node.n} · {node.t}</text>
        </g>
      </a>
    {/each}
  </svg>
  <div class="caption" aria-live="polite">{caption}</div>
</div>

<style>
  :host {
    --bg: #f8fafc;
    --border: #cbd5e1;
    --fg: #0f172a;
    --muted: #64748b;
    --dep: #94a3b8;
    --accent: #2563eb;
    --a1-fill: #dbeafe;
    --a1-edge: #2563eb;
    --a1-text: #1e40af;
    --a1-sub: #1d4ed8;
    --a2-fill: #fef3c7;
    --a2-edge: #d97706;
    --a2-text: #92400e;
    --a2-sub: #b45309;
    --a3-fill: #ccfbf1;
    --a3-edge: #0d9488;
    --a3-text: #115e59;
    --a3-sub: #0f766e;
    --a4-fill: #fce7f3;
    --a4-edge: #db2777;
    --a4-text: #9d174d;
    --a4-sub: #be185d;
    --n-fill: #e2e8f0;
    --n-edge: #94a3b8;
    --n-text: #334155;
    --n-sub: #475569;
  }
  :host([theme='dark']) {
    --bg: #1c1917;
    --border: #57534e;
    --fg: #e7e5e4;
    --muted: #a8a29e;
    --dep: #78716c;
    --accent: #60a5fa;
    --a1-fill: #1e3a8a;
    --a1-edge: #60a5fa;
    --a1-text: #dbeafe;
    --a1-sub: #93c5fd;
    --a2-fill: #78350f;
    --a2-edge: #fbbf24;
    --a2-text: #fef3c7;
    --a2-sub: #fcd34d;
    --a3-fill: #134e4a;
    --a3-edge: #2dd4bf;
    --a3-text: #ccfbf1;
    --a3-sub: #5eead4;
    --a4-fill: #831843;
    --a4-edge: #f472b6;
    --a4-text: #fce7f3;
    --a4-sub: #f9a8d4;
    --n-fill: #334155;
    --n-edge: #94a3b8;
    --n-text: #e2e8f0;
    --n-sub: #cbd5e1;
  }
  .widget {
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1rem;
    margin: 1rem 0;
    background: var(--bg);
    color: var(--fg);
    font-family: system-ui, sans-serif;
  }
  svg {
    width: 100%;
    height: auto;
    display: block;
  }
  .band {
    fill: none;
    stroke: var(--border);
    stroke-width: 1;
    stroke-dasharray: 5 4;
  }
  .actlabel {
    font-size: 14px;
    font-weight: 600;
  }
  .actlabel.a1 { fill: var(--a1-text); }
  .actlabel.a2 { fill: var(--a2-text); }
  .actlabel.a3 { fill: var(--a3-text); }
  .actlabel.a4 { fill: var(--a4-text); }
  .seq {
    stroke: var(--muted);
    stroke-width: 1.6;
  }
  .dep {
    fill: none;
    stroke: var(--dep);
    stroke-width: 1.8;
    stroke-dasharray: 6 5;
    transition: stroke 0.15s, stroke-width 0.15s, opacity 0.15s;
  }
  .dep.hot {
    stroke: var(--accent);
    stroke-width: 2.6;
  }
  .node rect {
    stroke-width: 1.3;
    transition: stroke-width 0.15s;
  }
  .node.a1 rect { fill: var(--a1-fill); stroke: var(--a1-edge); }
  .node.a2 rect { fill: var(--a2-fill); stroke: var(--a2-edge); }
  .node.a3 rect { fill: var(--a3-fill); stroke: var(--a3-edge); }
  .node.a4 rect { fill: var(--a4-fill); stroke: var(--a4-edge); }
  .node.neutral rect { fill: var(--n-fill); stroke: var(--n-edge); }
  .node text {
    text-anchor: middle;
  }
  .node .q {
    font-size: 15px;
    font-weight: 600;
  }
  .node .sub {
    font-size: 12px;
  }
  .node.a1 .q { fill: var(--a1-text); }
  .node.a2 .q { fill: var(--a2-text); }
  .node.a3 .q { fill: var(--a3-text); }
  .node.a4 .q { fill: var(--a4-text); }
  .node.neutral .q { fill: var(--n-text); }
  .node.a1 .sub { fill: var(--a1-sub); }
  .node.a2 .sub { fill: var(--a2-sub); }
  .node.a3 .sub { fill: var(--a3-sub); }
  .node.a4 .sub { fill: var(--a4-sub); }
  .node.neutral .sub { fill: var(--n-sub); }
  a {
    cursor: pointer;
    outline: none;
  }
  a:hover .node rect,
  a:focus-visible .node rect {
    stroke-width: 2.6;
  }
  .dim {
    opacity: 0.35;
    transition: opacity 0.15s;
  }
  .node,
  .seq {
    transition: opacity 0.15s;
  }
  .caption {
    margin-top: 0.5rem;
    min-height: 2.5em;
    font-size: 0.88rem;
    color: var(--fg);
    opacity: 0.85;
  }
</style>
