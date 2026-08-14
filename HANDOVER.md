# HANDOVER

Read this first when starting a fresh session on this project. It says where the
project stands, what is decided, and what comes next. The reference documents it
points to are the source of truth — this file is the map, not the territory.

## What this project is

An online textbook, **Chemistry Foundations for Medicine**: the general and
organic chemistry an incoming NUS Medicine student with ~O-level chemistry needs
before biochemistry and pharmacology. Built with Jupyter Book 2 (the MyST
engine) plus interactive Svelte widgets. Local git only; no remote yet.

## Read in this order

1. [CLAUDE.md](CLAUDE.md) — commands, repo conventions, the widget pipeline's
   "do not regress" constraints, environment quirks. Operational truth.
2. [PRD.md](PRD.md) — scope, 18-chapter outline in three parts, interactivity
   tiers, library policy, milestones M1–M6.
3. [WRITING.md](WRITING.md) — the style law for all prose. Zero-tolerance
   banned-word list, no editorial/meta commentary, no narrative-theatre
   framing, examples policy (everyday/homeostasis first, household-name drugs
   only, scaffold before medicine), interactive MCQ format. Read before
   touching any chapter.
4. [LEDGER.md](LEDGER.md) — the cumulative taught-vocabulary ledger and the
   mandatory pre-commit sweep that goes with it.

A personal skill `interactive-textbook-scaffold` (in `~/.claude/skills/`)
captures the whole stack recipe for reuse in other projects.

## Current status (August 2026)

- **M1 complete**; M2 (Part I) most of the way through.
- **Part I was resequenced twice in August 2026** after scaffolding reviews:
  first, equilibrium was split out of thermodynamics and moved before acids;
  second, a curse-of-knowledge audit found the book used reactions, equations,
  → and ⇌ without ever teaching them — a new "Chemical reactions" chapter was
  inserted as ch 4 (GCSE order: equations before moles) and everything after
  shifted by one. The book is now 18 chapters. Current Part I order:
  1 atoms · 2 bonding · 3 shape/forces · 4 chemical reactions ·
  5 moles/concentration · 6 equilibrium · 7 acids/bases/buffers ·
  8 reaction energy and rates · 9 redox.
- **[LEDGER.md](LEDGER.md) is the defence against recurrence**: every term and
  notation each chapter introduces, with a mandatory pre-commit sweep (rule in
  WRITING.md). Keep it current in the same commit as any chapter change.
- **Drafted and verified: chapters 1–9 — Part I is complete (M2 done).**
  Chapter 7 (acids) is the original style-calibration sample; match its
  voice, widget usage, and MCQ style. Chapters 8 (energy/rates) and 9
  (redox) were finished in August 2026 with static matplotlib figures
  (reaction profiles, carbon oxidation ladder, NAD shuttle) — no new
  widgets were needed. Parts II–III are stubs.

## The widget toolkit (all proven, all theme-aware)

| Directive | What it does | Chapter use |
| --- | --- | --- |
| `{chem-atom}` | Electron-shell viewer, H through Ca, valence highlighted | Ch 1 |
| `{chem-bond}` | Electron-pair tug-of-war across the covalent–polar–ionic continuum | Ch 2 |
| `{chem-mol3d}` | Rotatable 3D molecule (3Dmol.js, lazy chunk); local SDF files in `interactive/public/structures/`; `zoom` option for small molecules | Ch 3, 16–18 |
| `{chem-dilution}` | Fixed solute, variable volume; particles in constant motion | Ch 5 |
| `{chem-lechatelier}` | Disturb A⇌B, watch conversion restore the fixed ratio | Ch 6 |
| `{chem-ionisation}` | Two-pool equilibrium explorer: molecules migrate with pH, continuous two-way exchange at rest; starts at the pKa | Ch 7; later 14, 18 |
| `{chem-titration}` | Exact charge-balance titration curve, pKa slider, buffer band | Ch 7 |
| `{chem-mcq}` | Interactive MCQ: instant per-option feedback, retry, localStorage persistence, per-question Reset | Every chapter |
| `{chem-progress}` | "n of m correct" dots + Reset all; place once under the Check-your-understanding heading | Every chapter |
| `{chem-roadmap}` | Part roadmap (arg = part number): syllabus spine of clickable chapter rows, hover-explained dependencies, plain-list fallback | Roadmap pages |
| `{chem-groupspot}` | Find-the-group quiz on a real molecule (arg = key: aspirin, paracetamol, adrenaline, alanine, glucose); assets baked by ch 11 figure script into `interactive/public/groups/` | Ch 11; more molecules addable |
| `{chem-superpose}` | Enantiomer viewer with L / D / superimpose tabs; second SDF record pre-aligned at build time onto three substituent anchors so the mismatched pair (highlighted) is the only divergence; camera pivots on the chiral centre | Ch 12 |

Widget architecture in one line: MyST directives emit class-encoded placeholder
divs → post-build script injects a self-removing loader → client bundle mounts
Svelte custom elements inside shadow roots (invisible to the theme's React
hydration). Full constraints in CLAUDE.md — regressions here cost hours.

## Build and preview

```bash
npm run build          # widgets -> myst site -> injection (the only full build)
```

The build runs through `scripts/build-site.mjs`, which verifies fresh myst
output on disk rather than trusting myst's exit code — myst's dev-server
teardown sometimes exits nonzero after a successful export, and a plain `&&`
chain once silently skipped widget injection because of it. Trust the
"injected into N page(s)" line, not exit codes.

Preview with the `book-static` launch config (serves `_build/html` on :8123),
or `npx http-server _build/html -p 8123 -c-1`. Widgets do NOT load under
`myst start`. Verify any widget change in a **fresh browser tab**: zero console
errors is the bar (React #418 means the pipeline was regressed), and note that
reused tabs restore old slider/form state, which can look like a bug.

## Environment facts (this machine)

- Repo lives inside Dropbox: `_build` is a junction to
  `%LOCALAPPDATA%\book-chem\_build`; `node_modules`, `interactive/dist`,
  `.venv` carry the `com.dropbox.ignored` stream. EPERM build errors = Dropbox
  lock; see CLAUDE.md.
- Windows Installer is broken on this machine (python.org MSI fails 0x80070003).
  Python is uv-managed: `~\.local\bin\uv.exe`, CPython 3.13 in `.venv`,
  pinned deps in requirements.txt (rdkit, matplotlib, seaborn).
- Node 24. Git identity is repo-local (kennethban@gmail.com).

## Decisions already made (do not relitigate)

- Jupyter Book 2 / mystmd over classic JB1; Svelte islands over kernel-backed
  execution; 3Dmol.js for 3D; d3-scale/d3-shape only for graphs (no Plotly/
  Chart.js/JSXGraph); build-time RDKit for 2D structures; JSME deferred to M5.
- Tone: factual hooks (no patient vignettes), sparing dry wit, SG localisation,
  everyday examples first, medical depth deferred to Part III, interactive MCQs
  pitched to build confidence.
- MCQ persistence: localStorage (not sessionStorage), payload-hashed keys.
- **Part-opening roadmap pages** (August 2026): each part opens with a
  roadmap page (Part I: `00-foundations-roadmap.md`; Part II:
  `00-organic-roadmap.md`; the `{chem-roadmap}` directive takes the part
  number as its argument, data lives in Roadmap.svelte) — a syllabus spine: act headings as dots on a vertical line,
  chapters as clickable HTML rows (question first, title right). No visible
  connectors; hover/focus dims unrelated rows and explains cross-act
  dependencies in a caption line (the user rejected always-visible
  dependency curves as clutter). No-JS fallback is a plain list emitted by
  the directive. One plain-language paragraph per act plus a short paragraph
  naming the stage-skipping links. Advance-organizer style: sparse, teaches
  no terms (see the ledger note and the sanctioned exception in WRITING.md).
  Part I's four acts: Structure / Change / What governs change / Two
  particles run the body. Deferred by explicit decision: per-chapter MCQ
  progress dots on the roadmap; a Novak-style concept web as an end-of-part
  look-back; a "threads" map of anchoring ideas across all 18 chapters
  (revisit once Part II exists).
- **Bridge paragraphs** (August 2026): every chapter after the first follows
  its hook with a 2–3 sentence bridge connecting the previous chapter's
  chemistry to this one's (rule in WRITING.md). Chapters 2–9 have them.

## Open questions

- Deployment target (GitHub Pages vs Netlify) unchosen; BASE_URL handling in
  the postbuild script exists but is untested under a subpath.
- mystmd may ship `site.options.scripts` (myst-theme#437) — if it lands, the
  loader-injection step can be simplified away.

## Immediate next steps

1. Part II (M3), chapter by chapter, to the chapter 7 standard: widgets
   where they earn their place; static seaborn/RDKit figures otherwise
   (RDKit-from-SMILES pipeline proven in ch 10's figure script); five
   `{chem-mcq}` plus one `{chem-progress}` per chapter; ledger sweep every
   time. Chapters 10–12 are drafted and verified (10 carbon frameworks;
   11 functional groups with the chem-groupspot widget; 12 stereochemistry,
   whose L/D-alanine SDFs are generated locally by the ch12 figure script —
   RDKit ETKDG embed + MMFF optimise, seeded for reproducible builds — not
   downloaded). Chapter 13 (acids, amines, ionisation) is next; it should
   reuse `{chem-ionisation}` for carboxyl/amine examples. Part II order
   after the August 2026 swap:
   10 frameworks · 11 functional groups · 12 stereochemistry ·
   13 acids/amines/ionisation · 14 carbonyl chemistry · 15 condensation/
   hydrolysis.
2. Consider a Part I read-through pass for cross-chapter consistency before
   Part II settles the vocabulary it inherits.
