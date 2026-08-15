# CLAUDE.md

## Project

A Jupyter Book teaching the general and organic chemistry needed for preclinical medicine at NUS. Bridging resource: takes students from ~O-level chemistry to the level needed for biochemistry and pharmacology. See [PRD.md](PRD.md) for full scope, chapter outline, and pedagogy rules — read it before writing or restructuring content.

## Ground rules for content

**Before writing or editing any chapter prose, read [WRITING.md](WRITING.md) and follow it.** Run its review checklist on every content change; the banned-word list is zero-tolerance.

- **Audience:** assume O-level chemistry at most, and rusty. Re-derive concepts; never assume A-level/H2 knowledge or calculus.
- **Scope discipline:** every topic must serve biochemistry or pharmacology. No synthetic organic chemistry, no mechanism catalogues, no chemistry-exam material. When in doubt, check the PRD non-goals.
- **Ordering:** later chapters may assume earlier ones, never the reverse. No forward references.
- **Chapter template:** bridge (`{chem-bridge}` directive: kicker arg + recap ending in a link to this chapter's subject; no separate hook paragraph) → learning objectives → content with worked examples → "Where this leads" (bold-labelled enumeration, 2–4 items, no lead-in sentence; in Parts I–II these are brief forward pointers, not teaching) → "Check your understanding": interactive `{chem-mcq}` widgets (four options, per-option feedback; body syntax: question lines, then `- wrong || feedback` / `* correct || feedback`).
- **Language:** British English (ionisation, colour, metabolised). Define every new term at first use. Plain and direct; no condescension.
- **Figures:** prefer generated over hand-drawn — matplotlib for plots, RDKit from SMILES for chemical structures. Alt text on every figure. Colour-blind-safe palettes.

## Tech stack

- **Jupyter Book 2 / MyST engine (`mystmd`)** — not classic Sphinx-based Jupyter Book. Config and table of contents live in `myst.yml`. Content is MyST Markdown (`.md`; notebooks only where build-time execution is needed).
- **Python** for generated figures (matplotlib, RDKit from SMILES); pinned in `requirements.txt`.
- **Svelte islands** for interactive widgets: Svelte components compiled to custom elements (web components), one bundle, embedded in pages as plain HTML tags (e.g. `<chem-titration-curve>`). Widget source lives in `interactive/`. Follow the tiered interactivity strategy in the PRD: static figure by default; a widget only when manipulation teaches something a static figure cannot; every widget has a static fallback.
- Node.js required for the MyST engine and Svelte builds.
- **Deployment:** GitHub Pages at https://nusmedicine.github.io/chemistry/ from [.github/workflows/deploy.yml](.github/workflows/deploy.yml) on every push to `master` (Node only; figures are committed). The site lives under the `/chemistry` subpath, so the workflow builds with `BASE_URL=/chemistry`; myst and the post-build loader honour it, and widgets resolve their assets relative to the bundle URL via `interactive/src/lib/assetUrl.js` — never fetch `/structures/...` directly. To test the subpath locally, build from PowerShell (`$env:BASE_URL="/chemistry"; npm run build` — Git Bash rewrites `/chemistry` into a Windows path) and serve a directory containing a `chemistry` junction to `_build/html`.

## Commands

```bash
# environment (repo root, then widget toolchain)
npm install
npm install --prefix interactive

# python (figures): uv-managed venv — uv lives at ~\.local\bin\uv.exe
uv venv .venv --python 3.13
uv pip install --python .venv/Scripts/python.exe -r requirements.txt
# run figure scripts with: .venv\Scripts\python.exe <script>

# dev server with live reload (NOTE: interactive widgets do not load here)
npm run start

# full production build: widget bundle -> myst site -> widget injection
npm run build

# preview the production build with widgets (serves _build/html on :8123)
npx http-server _build/html -p 8123 -c-1
```

**Manual editing workflow (PowerShell scripts in `scripts/`, also as npm aliases):**

```powershell
.\scripts\commit.ps1 "message"     # npm run commit -- "message": stage all + commit
.\scripts\preview.ps1              # npm run preview: full build, serve :8123, open browser
.\scripts\preview.ps1 -Subpath     # npm run preview:subpath: build as Pages does, serve /chemistry/
.\scripts\deploy.ps1               # npm run deploy: push master, watch the Actions deploy
```

Built site lands in `_build/html/`. A build with cell-execution errors or MyST warnings on touched files is a failed build — fix it, don't hide it.

## Repository conventions

- Content lives under `content/` grouped by part (`part1-foundations/`, `part2-organic/`, `part3-bridge/`); one file per chapter, named `NN-slug.md` (e.g. `08-acids-bases-buffers.md`).
- The `toc:` in `myst.yml` is the single source of truth for chapter order; keep it in sync with the PRD outline.
- Interactive widget source in `interactive/` (Svelte); compiled bundle is a build artefact.
- `_build/`, `node_modules/`, and compiled bundles are git-ignored; never commit build output.
- Commit messages: imperative mood, scoped to one logical change (e.g. "Add worked examples to buffers chapter").

## How the widget pipeline works (settled by the M1 spike — do not regress)

mystmd (v1.10.1) has no config for site-wide custom JS (`site.options.scripts` is silently ignored; myst-theme#437 still open), it strips unknown raw HTML (custom element tags) and `data-*` attributes from the AST, and the book theme hydrates the whole document with React, which wipes or fights any foreign DOM. The working pipeline threads all three needles:

1. **Authoring:** chapters use directives, e.g. `:::{chem-ionisation} aspirin` with `:pka:`/`:kind:` options. Never write raw custom-element HTML in markdown — the parser deletes it.
2. **Plugin** ([plugins/widgets.mjs](plugins/widgets.mjs)): each directive emits `<div class="chem-widget <tag> key=value ...">` — a div's class list is the only attribute channel that survives the MyST transforms. Values are URL-encoded.
3. **Post-build** ([scripts/postbuild-widgets.mjs](scripts/postbuild-widgets.mjs)): copies `interactive/dist/chem-widgets.js` into `_build/html/` and injects a **self-removing** inline loader into each page's `<head>` (`document.currentScript.remove()` then dynamic `import()` on window load). A plain `<script>` tag causes React hydration error #418 because the theme hydrates the full document.
4. **Client** ([interactive/src/main.js](interactive/src/main.js)): decodes the class tokens and mounts each custom element **inside a shadow root attached to the placeholder div** — invisible to React reconciliation, so no hydration mismatch regardless of timing. Upgraded divs are tracked in a WeakSet (never data attributes — React sees those). A MutationObserver on `document` (not `body`, which React can replace) re-mounts after client-side navigation.

**Adding a new widget:** create the Svelte component in `interactive/src/` with `<svelte:options customElement="chem-..." />`; import it in `interactive/src/main.js` and add its tag + allowed attributes to the `WIDGETS` map; add a matching directive in `plugins/widgets.mjs`; document it in the widgets-demo page (built, but `hidden: true` in the toc — a developer reference, not reader-facing). Verify with a full `npm run build` and a browser check for React #418 errors on a fresh tab.

**MCQ behaviour (the standard for all chapters):** `chem-mcq` persists each question's tries in `localStorage` under `chem-mcq:<pathname>:<payload-hash>`, so progress survives reloads and return visits; because the key hashes the question payload, editing a question automatically invalidates old stored answers. A Reset button appears once any option has been tried and clears both UI state and storage. Storage failures (private browsing) degrade silently to a working, unsaved quiz. Storage logic lives in [interactive/src/lib/mcqStorage.js](interactive/src/lib/mcqStorage.js); every write dispatches a `chem-mcq-change` window event.

**Chapter progress:** place `:::{chem-progress}` + `:::` once, directly under the "Check your understanding" heading of every chapter. It scans the page's MCQ placeholder divs, shows per-question dots and "n of m correct", updates live via the change event, and offers Reset all (which also clears each open MCQ widget through the same event).

**Site styling:** [styles/custom.css](styles/custom.css), wired in via `site.options.style` in myst.yml and served as `/myst-theme.css` on every page (subpath-safe). Read its header comment before editing — the theme has **no `.prose` wrapper** (body content is `article.content`, children unclassed), sidebar part headers are `div.myst-toc-item` while chapter links are `a.myst-toc-item`, and Tailwind utilities are single-class specificity. The palette deliberately mirrors the widgets' custom properties so page and widget read as one system. Widgets are in shadow DOM and unaffected.

**Widget theming:** the upgrader stamps `theme="light|dark"` on every widget element (source of truth: the `dark` class on `<html>`, kept in sync by a MutationObserver — the book theme uses class-based dark mode, so `prefers-color-scheme` alone is wrong). Components define their light palette as CSS custom properties on `:host` and override them in `:host([theme='dark'])`; all internal styles use the variables, never raw hex. A widget that needs JS-side colours (e.g. Mol3D's WebGL background) declares `theme` as a prop and reacts in an `$effect`.

**Library-backed widgets** (per the PRD library policy): import heavy libraries with a dynamic `import()` *inside* the component (see [Mol3D.svelte](interactive/src/Mol3D.svelte) wrapping 3Dmol.js) — Vite splits them into `chem-chunks/*` fetched only on pages that use them; never static-import them in `main.js`. Don't name a widget prop `style` (collides with the host element's HTML attribute — Mol3D uses `view`). Molecule structure files (SDF/PDB) live in `interactive/public/structures/` (caffeine's came from PubChem PUG REST, `record_type=3d`), are served from `/structures/`, and are copied to the site by the post-build step along with all of `interactive/dist/`.

**Limitations:** widgets do not load under `myst start` (dev server, no post-build step) — use `npm run build` plus the `book-static` launch config to preview them; every widget needs a static fallback for no-JS readers (PRD requirement).

## Windows / Dropbox environment notes

- This repo lives inside Dropbox. `_build` is a **junction** to `%LOCALAPPDATA%\book-chem\_build` so build output stays off Dropbox — recreate with `New-Item -ItemType Junction -Path _build -Target $env:LOCALAPPDATA\book-chem\_build` on a fresh clone. `node_modules` and `interactive/dist` carry the `com.dropbox.ignored` NTFS stream (`Set-Content -Path <dir> -Stream com.dropbox.ignored -Value 1`).
- If a build fails with `EPERM`/`UNKNOWN` errors on files under `_build`, Dropbox or Defender is holding a lock — verify the junction exists and retry.
- Python: the python.org MSI installer fails on this machine (Windows Installer error 0x80070003 even unsandboxed) — use **uv** instead (`~\.local\bin\uv.exe`), which manages a standalone CPython 3.13 and the project `.venv`. `.venv` carries the `com.dropbox.ignored` stream like the other artefact dirs. Node 24 is installed. Matplotlib figures use `seaborn.set_theme()` for house style.

## Verification checklist for content changes

1. `jupyter-book build .` succeeds with no execution errors or MyST warnings for the touched files.
2. New concepts are defined before use and don't depend on later chapters.
3. Chapter follows the template (hook, objectives, worked examples, clinical relevance, self-checks).
4. British spelling throughout.
