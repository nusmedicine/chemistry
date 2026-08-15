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
    ph: { type: String, doc: 'Starting pH of the slider (defaults to the pKa).' },
  },
  run(data) {
    const classes = [
      'chem-widget',
      'chem-ionisation',
      token('pka', data.options?.pka ?? '7.0'),
      token('kind', data.options?.kind === 'base' ? 'base' : 'acid'),
      token('label', data.arg ?? 'a weak acid'),
    ];
    if (data.options?.ph) classes.push(token('start', data.options.ph));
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
    zoom: { type: String, doc: 'Extra zoom after fitting (default 1; small molecules read better at 1.5-2).' },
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
      token('zoom', data.options?.zoom ?? '1'),
    ];
    return [{ type: 'html', value: `<div class="${classes.join(' ')}"></div>` }];
  },
};

const titration = {
  name: 'chem-titration',
  doc: 'Interactive weak acid–strong base titration curve with adjustable pKa (d3-scale/d3-shape).',
  arg: { type: String, doc: 'Label for the acid, e.g. "acetic acid".' },
  options: {
    pka: { type: String, doc: 'Initial pKa (slider adjustable, default 4.76).' },
    pka2: { type: String, doc: 'Second pKa. When set, the sample is a fully protonated amino acid and the curve shows two buffer plateaus.' },
    ca: { type: String, doc: 'Acid concentration in M (default 0.1).' },
    cb: { type: String, doc: 'Base concentration in M (default 0.1).' },
    va: { type: String, doc: 'Acid volume in mL (default 25).' },
  },
  run(data) {
    const classes = [
      'chem-widget',
      'chem-titration',
      token('pka', data.options?.pka ?? '4.76'),
      token('ca', data.options?.ca ?? '0.1'),
      token('cb', data.options?.cb ?? '0.1'),
      token('va', data.options?.va ?? '25'),
      token('label', data.arg ?? 'a weak acid'),
    ];
    if (data.options?.pka2) classes.push(token('pka2', data.options.pka2));
    return [{ type: 'html', value: `<div class="${classes.join(' ')}"></div>` }];
  },
};

const mcq = {
  name: 'chem-mcq',
  doc: 'Interactive multiple-choice question with per-option feedback. Body: question text, then one option per line — "- wrong option || feedback" or "* correct option || feedback".',
  body: { type: String, required: true },
  run(data) {
    const lines = String(data.body ?? '')
      .split('\n')
      .map((l) => l.trim())
      .filter(Boolean);
    const qLines = [];
    const options = [];
    for (const line of lines) {
      if (line.startsWith('- ') || line.startsWith('* ')) {
        const [text, why = ''] = line.slice(2).split('||');
        options.push({
          text: text.trim(),
          why: why.trim(),
          correct: line.startsWith('* '),
        });
      } else {
        qLines.push(line);
      }
    }
    const payload = { q: qLines.join(' '), options };
    const classes = ['chem-widget', 'chem-mcq', token('data', JSON.stringify(payload))];
    // Nested plain HTML doubles as the no-JS fallback; the shadow root hides
    // it once the widget mounts.
    const fallback =
      `<p>${payload.q}</p>` +
      `<ul>${options.map((o) => `<li>${o.text}</li>`).join('')}</ul>`;
    return [{ type: 'html', value: `<div class="${classes.join(' ')}">${fallback}</div>` }];
  },
};

const progress = {
  name: 'chem-progress',
  doc: 'Per-chapter MCQ progress summary (n of m correct, with reset-all). Place once under the Check-your-understanding heading.',
  run() {
    return [{ type: 'html', value: '<div class="chem-widget chem-progress"></div>' }];
  },
};

const atom = {
  name: 'chem-atom',
  doc: 'Electron shell viewer for the biologically relevant elements up to calcium.',
  arg: { type: String, doc: 'Symbol of the element shown first (default C).' },
  run(data) {
    const classes = ['chem-widget', 'chem-atom', token('element', data.arg ?? 'C')];
    return [{ type: 'html', value: `<div class="${classes.join(' ')}"></div>` }];
  },
};

const bond = {
  name: 'chem-bond',
  doc: 'Bond polarity explorer: electron-pair tug-of-war across the covalent-polar-ionic continuum.',
  arg: { type: String, doc: 'Starting pair, e.g. "O-H" (plain hyphen).' },
  run(data) {
    const classes = ['chem-widget', 'chem-bond', token('pair', data.arg ?? 'O-H')];
    return [{ type: 'html', value: `<div class="${classes.join(' ')}"></div>` }];
  },
};

const dilution = {
  name: 'chem-dilution',
  doc: 'Dilution explorer: a fixed amount of solute in a variable volume — amount stays, concentration falls.',
  run() {
    return [{ type: 'html', value: '<div class="chem-widget chem-dilution"></div>' }];
  },
};

const lechatelier = {
  name: 'chem-lechatelier',
  doc: 'Le Chatelier explorer: disturb an A-to-B equilibrium and watch the mixture convert its way back to the fixed ratio.',
  run() {
    return [{ type: 'html', value: '<div class="chem-widget chem-lechatelier"></div>' }];
  },
};

function escapeHtml(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

const bridge = {
  name: 'chem-bridge',
  doc: 'Chapter-opening bridge: a "From …" kicker over a slightly muted recap paragraph, marking the recap as distinct from the hook that follows. Arg: what is being recapped ("chapter 3", "chapters 6 and 7", "Part I"). Body: plain-text prose — no MyST markup.',
  arg: { type: String, doc: 'Kicker source label, e.g. "chapter 3".', required: true },
  body: { type: String, required: true },
  run(data) {
    const paras = String(data.body ?? '')
      .split(/\n\s*\n/)
      .map((t) => t.replace(/\s+/g, ' ').trim())
      .filter(Boolean);
    // MyST strips per-element classes and <style> tags from raw HTML; only the
    // div's class list survives. The kicker is therefore identified
    // structurally (first <p>) by the CSS the widget bundle injects — see
    // interactive/src/main.js.
    const kicker = `From ${escapeHtml(String(data.arg ?? '').trim())}`;
    const html =
      `<div class="chem-bridge"><p>${kicker}</p>` +
      paras.map((t) => `<p>${escapeHtml(t)}</p>`).join('') +
      '</div>';
    return [{ type: 'html', value: html }];
  },
};

const ROADMAP_FALLBACKS = {
  1:
    '<p>The stages of foundational chemistry:</p><ol>' +
    '<li>Structure — ch 1 atoms and elements; ch 2 chemical bonding; ch 3 shape and forces.</li>' +
    '<li>Change — ch 4 chemical reactions; ch 5 moles and concentration.</li>' +
    '<li>What governs change — ch 6 equilibrium; ch 7 energy and rates.</li>' +
    '<li>Two particles run the body — ch 8 acids, bases, buffers; ch 9 oxidation and reduction.</li>' +
    '</ol>',
  2:
    '<p>The stages of organic chemistry:</p><ol>' +
    '<li>The carbon skeleton — ch 10 carbon frameworks.</li>' +
    '<li>What makes molecules distinct — ch 11 functional groups; ch 12 stereochemistry; ch 13 acids, amines, ionisation.</li>' +
    '<li>The reactions of biology — ch 14 carbonyl chemistry; ch 15 condensation and hydrolysis.</li>' +
    '</ol>',
  3:
    '<p>The stages of the bridge to medicine:</p><ol>' +
    '<li>Assembly — ch 16 the biomolecules.</li>' +
    '<li>Transformation — ch 17 chemical moves of metabolism.</li>' +
    '<li>Recognition — ch 18 molecular recognition.</li>' +
    '<li>Drugs — ch 19 the chemistry of drugs.</li>' +
    '</ol>',
};

const roadmap = {
  name: 'chem-roadmap',
  doc: 'Part roadmap: chapters as question-framed rows under act headings; clickable, with cross-act dependencies explained on hover. Arg: part number (1, 2 or 3, default 1).',
  arg: { type: String, doc: 'Part number: 1 (default), 2 or 3.' },
  run(data) {
    const part = Number(String(data.arg ?? '1').trim()) || 1;
    // Nested plain HTML doubles as the no-JS fallback; the shadow root
    // hides it once the widget mounts.
    const fallback = ROADMAP_FALLBACKS[part] ?? ROADMAP_FALLBACKS[1];
    const classes = ['chem-widget', 'chem-roadmap', token('part', part)];
    return [{ type: 'html', value: `<div class="${classes.join(' ')}">${fallback}</div>` }];
  },
};

const groupspot = {
  name: 'chem-groupspot',
  doc: 'Find-the-group quiz on a real molecule (assets from interactive/public/groups/). Arg: molecule key, e.g. "aspirin".',
  arg: { type: String, doc: 'Molecule key: aspirin, paracetamol, adrenaline, alanine, glucose.', required: true },
  run(data) {
    const key = String(data.arg ?? '').trim();
    const classes = ['chem-widget', 'chem-groupspot', token('name', key)];
    // No-JS fallback: point at the labelled gallery figures in the chapter.
    const fallback = `<p>Group-spotting exercise (${key}) — with JavaScript off, use the labelled group figures in this chapter instead.</p>`;
    return [{ type: 'html', value: `<div class="${classes.join(' ')}">${fallback}</div>` }];
  },
};

const superpose = {
  name: 'chem-superpose',
  doc: 'Enantiomer superposition viewer: two pre-aligned models in one SDF, shown singly or superimposed with the mismatched pair highlighted.',
  arg: { type: String, doc: 'Pipe-separated labels, e.g. "L-alanine|D-alanine".' },
  options: {
    src: { type: String, doc: 'Path to the two-record SDF (second record pre-aligned onto the first).', required: true },
    center: { type: String, doc: 'Atom index of the chiral centre (rotation pivot).' },
    hl: { type: String, doc: 'Atom index of the mismatched substituent to highlight in the superimposed view.' },
    height: { type: String, doc: 'Viewport height in px (default 340).' },
    zoom: { type: String, doc: 'Extra zoom after fitting (default 1).' },
  },
  run(data) {
    const classes = [
      'chem-widget',
      'chem-superpose',
      token('src', data.options?.src ?? ''),
      token('labels', data.arg ?? 'A|B'),
      token('center', data.options?.center ?? '0'),
      token('hl', data.options?.hl ?? ''),
      token('height', data.options?.height ?? '340'),
      token('zoom', data.options?.zoom ?? '1'),
    ];
    const fallback =
      '<p>Interactive 3D comparison of the two mirror twins — with JavaScript off, the wedge-and-dash figure above carries the same argument.</p>';
    return [{ type: 'html', value: `<div class="${classes.join(' ')}">${fallback}</div>` }];
  },
};

const zwitterion = {
  name: 'chem-zwitterion',
  doc: 'Two-group ionisation explorer: both groups of an amino acid change state as pH slides, with per-group percentages, the four-form population bar, and the average net charge.',
  arg: { type: String, doc: 'Label for the molecule, e.g. "alanine".' },
  options: {
    acid: { type: String, doc: 'pKa of the carboxyl group.', required: true },
    base: { type: String, doc: 'pKa of the protonated amine.', required: true },
  },
  run(data) {
    const classes = [
      'chem-widget',
      'chem-zwitterion',
      token('label', data.arg ?? 'an amino acid'),
      token('acid', data.options?.acid ?? '2.3'),
      token('base', data.options?.base ?? '9.7'),
    ];
    const fallback =
      '<p>Interactive two-group ionisation explorer — with JavaScript off, the three-forms figure above tells the same story.</p>';
    return [{ type: 'html', value: `<div class="${classes.join(' ')}">${fallback}</div>` }];
  },
};

const partition = {
  name: 'chem-partition',
  doc: 'Ion trapping explorer: one population of molecules across a membrane between two compartments of equal volume, only the uncharged form crossing. The second compartment\'s pH is on the slider.',
  arg: { type: String, doc: 'Label for the drug, e.g. "aspirin".' },
  options: {
    pka: { type: String, doc: 'pKa of the ionisable group.', required: true },
    kind: { type: String, doc: '"acid" (default) or "base".' },
    side: { type: String, doc: 'Name of the compartment on the slider (default "urine").' },
    home: { type: String, doc: 'Name of the fixed compartment (default "blood plasma").' },
    homeph: { type: String, doc: 'pH of the fixed compartment (default 7.4).' },
    ph: { type: String, doc: 'Starting pH of the slider (defaults to the fixed compartment\'s pH).' },
    min: { type: String, doc: 'Lowest pH on the slider (default 1).' },
    max: { type: String, doc: 'Highest pH on the slider (default 8).' },
  },
  run(data) {
    const classes = [
      'chem-widget',
      'chem-partition',
      token('pka', data.options?.pka ?? '3.5'),
      token('kind', data.options?.kind === 'base' ? 'base' : 'acid'),
      token('label', data.arg ?? 'a weak acid'),
      token('side', data.options?.side ?? 'urine'),
      token('home', data.options?.home ?? 'blood plasma'),
      token('homeph', data.options?.homeph ?? '7.4'),
      token('min', data.options?.min ?? '1'),
      token('max', data.options?.max ?? '8'),
    ];
    if (data.options?.ph) classes.push(token('ph', data.options.ph));
    const fallback =
      '<p>Interactive ion-trapping explorer — with JavaScript off, the two-compartment figure above carries the same argument.</p>';
    return [{ type: 'html', value: `<div class="${classes.join(' ')}">${fallback}</div>` }];
  },
};

const profile = {
  name: 'chem-profile',
  doc: 'Energy-profile explorer: reaction ΔG and the activation barrier on independent sliders, with a catalyst toggle that lowers the barrier and leaves ΔG untouched. Reports the share of collisions carrying enough energy, never a rate or a timescale.',
  arg: { type: String, doc: 'Optional label for the reaction.' },
  options: {
    dg: { type: String, doc: 'Starting ΔG in kJ/mol (default −100).' },
    ea: { type: String, doc: 'Starting barrier in kJ/mol (default 75).' },
    min: { type: String, doc: 'Lowest barrier on the slider (default 5).' },
    max: { type: String, doc: 'Highest barrier on the slider (default 160).' },
  },
  run(data) {
    const classes = [
      'chem-widget',
      'chem-profile',
      token('label', data.arg ?? ''),
      token('dg', data.options?.dg ?? '-100'),
      token('ea', data.options?.ea ?? '75'),
      token('min', data.options?.min ?? '5'),
      token('max', data.options?.max ?? '160'),
    ];
    const fallback =
      '<p>Interactive energy-profile explorer — with JavaScript off, the two profile figures above carry the same argument: the barrier sets how many collisions get over, and a catalyst lowers it without moving ΔG.</p>';
    return [{ type: 'html', value: `<div class="${classes.join(' ')}">${fallback}</div>` }];
  },
};

const coupling = {
  name: 'chem-coupling',
  doc: 'A coupled pathway stepped through: molecules above, energy of the whole mixture below. Draws one continuous route through a shared intermediate rather than a climb beside a drop, and moves the phosphate as an object rather than labelling anything "energy".',
  run() {
    // No-JS fallback carries the sequence in words, since this widget replaces
    // a figure rather than accompanying one.
    const fallback =
      '<p>A coupled pathway, step by step:</p><ol>' +
      '<li>A on its own would have to climb 15 kJ/mol to reach B, so nothing happens.</li>' +
      '<li>ATP joins the mixture, carrying three phosphates in a row.</li>' +
      '<li>ATP hands its outer phosphate to A. What is left is ADP, and A has become A–P, a different and more reactive molecule.</li>' +
      '<li>Water splits the phosphate off A–P, leaving B and free phosphate, below where the mixture started.</li>' +
      '<li>End to end: A + ATP + water becomes B + ADP + phosphate, and the climb of +15 and the drop of −30 add to −15 kJ/mol along one pathway.</li>' +
      '</ol><p>No energy is handed over as a separate thing. The phosphate moves, and the molecule it lands on is the one that goes on to the product.</p>';
    return [{ type: 'html', value: `<div class="chem-widget chem-coupling">${fallback}</div>` }];
  },
};

const steady = {
  name: 'chem-steady',
  doc: 'Steady state against equilibrium: one vessel of A and B (B : A rests at 2) with an inflow tap supplying A, an outflow tap draining the mixture, and a seal that shuts both. Matched taps hold the level while everything flows; sealing lets the mixture settle to its resting ratio.',
  run() {
    // No-JS fallback carries both cases in words, since this widget replaces
    // a figure rather than accompanying one.
    const fallback =
      '<p>One vessel of molecules, A and B, which interconvert inside it and rest at B : A = 2 when left alone.</p><ul>' +
      '<li>Sealed: nothing enters or leaves. A and B keep trading places, and the ratio settles at 2 and stays there. Equilibrium.</li>' +
      '<li>Open, with the inflow supplying A as fast as the outflow drains the mixture: the level holds while every molecule passes through, and the flow keeps B : A below 2. Steady state.</li>' +
      '<li>Open, with the taps mismatched: the level rises or falls. With the supply off, the vessel drains until the outflow has nothing left to take, the uncapped bottle gone flat.</li>' +
      '</ul>';
    return [{ type: 'html', value: `<div class="chem-widget chem-steady">${fallback}</div>` }];
  },
};

const hydrogens = {
  name: 'chem-hydrogens',
  doc: 'Implied-hydrogen drill on a skeletal formula (assets from interactive/public/hydrogens/): click each carbon and say how many hydrogens it holds; the molecular formula assembles once every carbon is tagged. Arg: molecule key, e.g. "ibuprofen".',
  arg: { type: String, doc: 'Molecule key: ibuprofen, citric-acid, isopropanol.', required: true },
  run(data) {
    const key = String(data.arg ?? '').trim();
    const classes = ['chem-widget', 'chem-hydrogens', token('name', key)];
    // No-JS fallback: point at the worked examples, which teach the same count.
    const fallback = `<p>Hydrogen-counting drill (${key}) — with JavaScript off, work through the worked examples in this chapter instead: at each corner or line end, count the drawn bonds and fill the carbon up to four.</p>`;
    return [{ type: 'html', value: `<div class="${classes.join(' ')}">${fallback}</div>` }];
  },
};

const plugin = {
  name: 'Chemistry widgets',
  directives: [bridge, ionisation, mol3d, titration, mcq, progress, atom, bond, dilution, lechatelier, roadmap, groupspot, superpose, zwitterion, partition, profile, coupling, steady, hydrogens],
};

export default plugin;
