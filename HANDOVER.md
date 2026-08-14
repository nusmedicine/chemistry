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
2. [PRD.md](PRD.md) — scope, 17-chapter outline in three parts, interactivity
   tiers, library policy, milestones M1–M6.
3. [WRITING.md](WRITING.md) — the style law for all prose. Zero-tolerance
   banned-word list, no editorial/meta commentary, examples policy
   (everyday/homeostasis first, household-name drugs only, scaffold before
   medicine), interactive MCQ format. Read before touching any chapter.

A personal skill `interactive-textbook-scaffold` (in `~/.claude/skills/`)
captures the whole stack recipe for reuse in other projects.

## Current status (August 2026)

- **M1 complete**; M2 (Part I) most of the way through.
- **Part I was resequenced in August 2026** (scaffolding review): equilibrium
  was split out of the old thermodynamics chapter and moved *before* acids so
  Ka/buffers never lean on untaught concepts. Current order:
  1 atoms · 2 bonding · 3 shape/forces · 4 moles/concentration ·
  5 equilibrium · 6 acids/bases/buffers · 7 reaction energy and rates ·
  8 redox.
- **Drafted and verified: chapters 1–6.** Chapter 6 (acids) is the original
  style-calibration sample; match its voice, widget usage, and MCQ style.
- **Chapter 7 is a partial draft**: the ΔG/spontaneity/coupling/ATP sections
  are final (moved from the old chapter 6); the rate/activation/enzyme
  sections are stubs awaiting the chapter 7 writing pass. Chapter 8 (redox)
  and Parts II–III are stubs.

## The widget toolkit (all proven, all theme-aware)

| Directive | What it does | Chapter use |
| --- | --- | --- |
| `{chem-atom}` | Electron-shell viewer, H through Ca, valence highlighted | Ch 1 |
| `{chem-bond}` | Electron-pair tug-of-war across the covalent–polar–ionic continuum | Ch 2 |
| `{chem-mol3d}` | Rotatable 3D molecule (3Dmol.js, lazy chunk); local SDF files in `interactive/public/structures/`; `zoom` option for small molecules | Ch 3, 15–17 |
| `{chem-dilution}` | Fixed solute, variable volume; particles in constant motion | Ch 4 |
| `{chem-lechatelier}` | Disturb A⇌B, watch conversion restore the fixed ratio | Ch 5 |
| `{chem-ionisation}` | Two-pool equilibrium explorer: molecules migrate with pH, continuous two-way exchange at rest; starts at the pKa | Ch 6; later 13, 17 |
| `{chem-titration}` | Exact charge-balance titration curve, pKa slider, buffer band | Ch 6 |
| `{chem-mcq}` | Interactive MCQ: instant per-option feedback, retry, localStorage persistence, per-question Reset | Every chapter |
| `{chem-progress}` | "n of m correct" dots + Reset all; place once under the Check-your-understanding heading | Every chapter |

Widget architecture in one line: MyST directives emit class-encoded placeholder
divs → post-build script injects a self-removing loader → client bundle mounts
Svelte custom elements inside shadow roots (invisible to the theme's React
hydration). Full constraints in CLAUDE.md — regressions here cost hours.

## Build and preview

```bash
npm run build          # widgets -> myst site -> injection (the only full build)
```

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

## Open questions

- Deployment target (GitHub Pages vs Netlify) unchosen; BASE_URL handling in
  the postbuild script exists but is untested under a subpath.
- mystmd may ship `site.options.scripts` (myst-theme#437) — if it lands, the
  loader-injection step can be simplified away.

## Immediate next steps

1. Finish chapter 7 (rate/activation-energy/enzyme sections plus three more
   MCQs — the ΔG half is already final).
2. Draft chapter 8 (redox), completing Part I.
3. Then Part II, chapter by chapter, to the chapter 6 standard (widgets where
   they earn their place; static seaborn/RDKit figures otherwise; five
   `{chem-mcq}` plus one `{chem-progress}` per chapter).
