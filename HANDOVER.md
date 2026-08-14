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

- **M1 complete.** Site scaffold, all 17 chapter stubs in the TOC, build
  pipeline, widget pipeline proven end to end.
- **Chapter 5 (acids/bases/buffers) fully drafted and style-calibrated.** It is
  the calibration sample: match its voice, structure, widget usage, and MCQ
  style in every other chapter.
- **Chapters 1–4, 6–17 are stubs.** Next milestone is M2: draft Part I
  (chapters 1–4, 6–8), Python figure pipeline per chapter as needed.

## The widget toolkit (all proven, all theme-aware)

| Directive | What it does | Chapter use |
| --- | --- | --- |
| `{chem-ionisation}` | Two-pool equilibrium explorer: molecules migrate with pH, continuous two-way exchange at rest; starts at the pKa | Ch 5; later 13, 17 |
| `{chem-titration}` | Exact charge-balance titration curve, pKa slider, buffer band | Ch 5 |
| `{chem-mol3d}` | Rotatable 3D molecule (3Dmol.js, lazy chunk); local SDF files in `interactive/public/structures/` | Ch 3, 15–17 |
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

- **Chapter 5/6 ordering:** ch 5 uses a qualitative equilibrium primer and
  points to ch 6. Swapping them (equilibrium first) was flagged as an option;
  owner has not decided. Cheap to do now, expensive after Part I is drafted.
- Deployment target (GitHub Pages vs Netlify) unchosen; BASE_URL handling in
  the postbuild script exists but is untested under a subpath.
- mystmd may ship `site.options.scripts` (myst-theme#437) — if it lands, the
  loader-injection step can be simplified away.

## Immediate next steps

1. M2: draft chapters 1–4 and 6–8 to chapter 5's standard (widgets where they
   earn their place; static seaborn/RDKit figures otherwise; five `{chem-mcq}`
   plus one `{chem-progress}` per chapter).
2. Generate per-chapter figures via scripts in `scripts/figures/` (commit both
   script and SVG output).
3. Consider the ch 5/6 swap before drafting ch 6.
