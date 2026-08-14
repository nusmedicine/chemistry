# CLAUDE.md

## Project

A Jupyter Book teaching the general and organic chemistry needed for preclinical medicine at NUS. Bridging resource: takes students from ~O-level chemistry to the level needed for biochemistry and pharmacology. See [PRD.md](PRD.md) for full scope, chapter outline, and pedagogy rules — read it before writing or restructuring content.

## Ground rules for content

- **Audience:** assume O-level chemistry at most, and rusty. Re-derive concepts; never assume A-level/H2 knowledge or calculus.
- **Scope discipline:** every topic must serve biochemistry or pharmacology. No synthetic organic chemistry, no mechanism catalogues, no chemistry-exam material. When in doubt, check the PRD non-goals.
- **Ordering:** later chapters may assume earlier ones, never the reverse. No forward references.
- **Chapter template:** clinical hook → learning objectives → content with worked examples → "Why this matters for medicine" → self-check questions with collapsible answers (MyST `{dropdown}` or `{admonition}` with `dropdown` class).
- **Language:** British English (ionisation, colour, metabolised). Define every new term at first use. Plain and direct; no condescension.
- **Figures:** prefer generated over hand-drawn — matplotlib for plots, RDKit from SMILES for chemical structures. Alt text on every figure. Colour-blind-safe palettes.

## Tech stack

- **Jupyter Book 2 / MyST engine (`mystmd`)** — not classic Sphinx-based Jupyter Book. Config and table of contents live in `myst.yml`. Content is MyST Markdown (`.md`; notebooks only where build-time execution is needed).
- **Python** for generated figures (matplotlib, RDKit from SMILES); pinned in `requirements.txt`.
- **Svelte islands** for interactive widgets: Svelte components compiled to custom elements (web components), one bundle, embedded in pages as plain HTML tags (e.g. `<chem-titration-curve>`). Widget source lives in `interactive/`. Follow the tiered interactivity strategy in the PRD: static figure by default; a widget only when manipulation teaches something a static figure cannot; every widget has a static fallback.
- Node.js required for the MyST engine and Svelte builds.

## Commands

```bash
# environment
npm install
pip install -r requirements.txt

# dev server with live reload (from repo root)
myst start

# production build (static HTML)
myst build --html

# build the interactive-widget bundle (from interactive/)
npm run build
```

Built site lands in `_build/`. A build with cell-execution errors or MyST warnings on touched files is a failed build — fix it, don't hide it. (Exact commands may be adjusted once the M1 scaffold lands; if they change, update this file in the same commit.)

## Repository conventions

- Content lives under `content/` grouped by part (`part1-foundations/`, `part2-organic/`, `part3-bridge/`); one file per chapter, named `NN-slug.md` (e.g. `05-acids-bases-buffers.md`).
- The `toc:` in `myst.yml` is the single source of truth for chapter order; keep it in sync with the PRD outline.
- Interactive widget source in `interactive/` (Svelte); compiled bundle is a build artefact.
- `_build/`, `node_modules/`, and compiled bundles are git-ignored; never commit build output.
- Commit messages: imperative mood, scoped to one logical change (e.g. "Add worked examples to buffers chapter").

## Known constraint (check before building widgets at scale)

mystmd has no first-class config for site-wide custom JS yet (open issue: myst-theme#437, proposed `site.options.scripts`). The M1 spike must validate how the Svelte bundle gets loaded (raw-HTML script embed, plugin-emitted script tag, or the config option if it has since landed). Re-check the issue status when starting M1 and record the chosen mechanism here.

## Verification checklist for content changes

1. `jupyter-book build .` succeeds with no execution errors or MyST warnings for the touched files.
2. New concepts are defined before use and don't depend on later chapters.
3. Chapter follows the template (hook, objectives, worked examples, clinical relevance, self-checks).
4. British spelling throughout.
