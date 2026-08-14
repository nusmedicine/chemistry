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

- Jupyter Book with MyST Markdown (`.md` content files; notebooks only where execution is needed).
- Python for figures and interactive content; dependencies pinned in `requirements.txt`.
- Executable cells must run cleanly at build time — no hidden state, no network access at build.

## Commands

```bash
# environment
pip install -r requirements.txt

# build (from repo root)
jupyter-book build .

# clean rebuild
jupyter-book clean . && jupyter-book build .
```

Built HTML lands in `_build/html/`. A build with execution errors is a failed build — fix the cell, don't hide it.

## Repository conventions

- Content lives under `content/` grouped by part (`part1-foundations/`, `part2-organic/`, `part3-bridge/`); one file per chapter, named `NN-slug.md` (e.g. `05-acids-bases-buffers.md`).
- `_toc.yml` is the single source of truth for chapter order; keep it in sync with the PRD outline.
- `_build/` is git-ignored; never commit build output.
- Commit messages: imperative mood, scoped to one logical change (e.g. "Add worked examples to buffers chapter").

## Verification checklist for content changes

1. `jupyter-book build .` succeeds with no execution errors or MyST warnings for the touched files.
2. New concepts are defined before use and don't depend on later chapters.
3. Chapter follows the template (hook, objectives, worked examples, clinical relevance, self-checks).
4. British spelling throughout.
