# Product Requirements Document: Chemistry Foundations for Medicine

## 1. Overview

An open online textbook, built with **Jupyter Book**, covering the general and organic chemistry needed for preclinical studies in the NUS Medicine curriculum. The book is a *bridging resource*: it takes students from minimal chemistry background (approximately O-level) to the level required to understand biochemistry and pharmacology in the preclinical years.

This is not a chemistry degree textbook. Every topic earns its place by serving a downstream concept in biochemistry or pharmacology. Depth is capped at "enough to understand the biology and the drugs."

## 2. Problem statement

Incoming NUS Medicine students have heterogeneous chemistry backgrounds. Some enter with H2 Chemistry; others took minimal chemistry after O-levels. Biochemistry and pharmacology teaching assumes working fluency with concepts (pKa, equilibrium, stereochemistry, functional groups, redox) that weaker-background students never consolidated. Existing chemistry textbooks are too long, too exam-oriented toward chemistry qualifications, and not framed around medical relevance.

## 3. Audience and assumed knowledge

- **Primary:** Incoming and Year 1 NUS Medicine (MBBS) students, used for pre-matriculation self-study or concurrent remediation.
- **Assumed knowledge:** O-level chemistry at most — atoms, simple bonding, moles, acids/bases at a descriptive level. Assume rusty recall; re-derive rather than reference prior knowledge.
- **Not assumed:** A-level/H2 chemistry, calculus, prior organic chemistry.

## 4. Goals and learning outcomes

By the end of the book a student can:

1. Explain molecular structure, bonding, and non-covalent interactions well enough to reason about protein structure, membranes, and receptor–ligand binding.
2. Use moles, concentrations, and clinical units (mmol/L, mg/dL) fluently.
3. Apply acid–base concepts (pH, pKa, buffers, Henderson–Hasselbalch) to physiological buffering and drug ionisation/absorption.
4. Interpret equilibria, ΔG, and coupled reactions as used in metabolism (ATP, redox carriers).
5. Recognise the major organic functional groups and predict their behaviour at physiological pH.
6. Explain stereochemistry and chirality and why enantiomers matter for drug action.
7. Recognise the core reaction types of biochemistry (hydrolysis, condensation, oxidation/reduction, nucleophilic attack on carbonyls, phosphoryl transfer).
8. Read the structures of biomolecules (carbohydrates, lipids, amino acids, nucleotides) and of common drugs, identifying the chemistry that determines their behaviour.

**Non-goals:** synthetic organic chemistry, reaction mechanism catalogues for their own sake, inorganic/transition-metal chemistry beyond biologically relevant ions, quantitative thermodynamics or kinetics beyond what metabolism requires, exam preparation for chemistry qualifications.

## 5. Content outline

### Part I — Foundations of general chemistry
1. **Atoms and elements** — atomic structure, electron shells/orbitals (qualitative), periodic trends for biologically relevant elements (CHNOPS, Na, K, Ca, Cl, Fe, Mg, Zn, I).
2. **Chemical bonding** — ionic vs covalent, electronegativity, polarity, dipoles.
3. **Molecular shape and intermolecular forces** — VSEPR (qualitative), hydrogen bonding, van der Waals, hydrophobic effect. *Bridge: water, protein folding, membranes.*
4. **Chemical reactions** — reactants and products, conservation of atoms, reading and balancing equations, coefficients vs subscripts, exothermic/endothermic (qualitative), reversible reactions and the ⇌ arrow. *Bridge: respiration as the managed burn, digestion as bond accounting.*
5. **Amount of substance and concentration** — moles, molarity, dilutions, clinical units and unit conversion. *Bridge: lab values, drug dosing.*
6. **Equilibrium** — dynamic equilibrium, the equilibrium constant, Le Chatelier's principle (qualitative), open systems. *Bridge: haemoglobin loading, drug–receptor binding.*
7. **Water, acids, bases, and buffers** — pH, Ka/pKa as equilibrium constants, conjugate pairs, Henderson–Hasselbalch, titration curves, buffers as Le Chatelier at work. *Bridge: bicarbonate buffer, acid–base physiology.*
8. **Reaction energy and rates** — ΔG and spontaneity, coupled reactions and ATP, reaction rates, activation energy, catalysis. *Bridge: metabolic pathway logic, enzymes, Michaelis–Menten intuition.*
9. **Oxidation and reduction** — oxidation states, electron transfer, redox couples. *Bridge: NAD⁺/NADH, FAD, electron transport chain.*

### Part II — Organic chemistry for the life sciences
10. **Carbon frameworks** — hybridisation (qualitative), skeletal formulae, drawing and reading organic structures.
11. **Functional groups** — hydroxyl, carbonyl (aldehyde/ketone), carboxyl, amino, amide, ester, ether, thiol, phosphate; recognising them in biomolecules and drugs.
12. **Isomerism and stereochemistry** — structural isomers, cis/trans, chirality, enantiomers, R/S and D/L conventions. *Bridge: L-amino acids, D-sugars, thalidomide, single-enantiomer drugs.*
13. **Carboxylic acids, amines, and ionisation** — pKa of functional groups, charge state at physiological pH, zwitterions. *Bridge: amino acids, drug absorption and distribution.*
14. **Reactions of the carbonyl group** — nucleophilic addition, hemiacetals/acetals, imines. *Bridge: sugar ring forms, glycation (HbA1c), pyridoxal phosphate.*
15. **Condensation and hydrolysis** — esters, amides, phosphoesters/anhydrides; making and breaking biological polymers. *Bridge: peptide bonds, triglycerides, DNA backbone, ATP.*

### Part III — Bridge to biochemistry and pharmacology

Part III is a bridge, not a compressed biochemistry or pharmacology course: it
teaches the *reading and reasoning skills* med school lectures silently assume,
never the content those courses will re-teach (pathway maps, enzyme catalogues,
amino acid tables, cofactor structures). The detailed chapter briefs and the
evidence scan behind them were kept in a working file (PART3.md) that was
deleted once Part III was drafted; git history holds it if the reasoning is
ever needed again.

16. **The biomolecules** — reading carbohydrates, lipids, amino acids and proteins, and nucleotides as applied functional-group chemistry: covalent anatomy only, plus the day-one structural vocabulary lectures assume (Haworth rings and α/β, D-sugars and L-amino acids, side-chain classes, fatty-acid shorthand, phospholipid and nucleotide anatomy). Folding, base pairing and membranes are deferred to chapter 18 (two-pass design). *Bridge: glycation/HbA1c, starch vs cellulose, disulfide staples.*
17. **The chemical moves of metabolism** — the recurring reaction types of central metabolism as reprises of Parts I–II: phosphoryl transfer, the NAD⁺ oxidation ladder, thioester/acyl transfer, imines and transamination, carbonyl-adjacent C–C making and breaking, hydration/isomerisation/decarboxylation. Group-transfer molecules as kinetically stable but thermodynamically activated; the "high-energy bond" misconception corrected; steady state vs equilibrium. No pathway maps, intermediate names or enzyme catalogues. *Bridge: respiration; glycolysis/TCA/β-oxidation lectures landing on prepared ground.*
18. **Molecular recognition** — the same molecules re-read through non-covalent forces: folding and hydrophobic cores, base pairing, membranes with receptors and channels; binding as forces + shape + handedness; affinity as an equilibrium (Kd), specificity vs affinity; behaviour under changing pH. *Bridge: receptor–ligand and enzyme–substrate interactions, dose–response.*
19. **The chemistry of drugs** — ionisation read from structure first, then pKa arithmetic in absorption; pH partition and ion trapping taught as approximations with stated limits; lipophilicity (logP); phase I/II metabolism as chapter 17's moves reused; prodrugs; worked examples with common drugs (aspirin, paracetamol, penicillin, omeprazole).

## 6. Pedagogical requirements

- **Biomedical anchoring:** every chapter opens with a bridge from the previous chapter and ends with a "Where this leads" section. Examples default to everyday physiology and homeostasis; drug examples use household names only (see WRITING.md examples policy).
- **Learning objectives:** listed at the top of each chapter; content maps to them.
- **Progressive build:** strict dependency ordering; later chapters may assume earlier ones but never forward-reference.
- **Worked examples** for every quantitative skill (concentrations, pH, Henderson–Hasselbalch).
- **Self-check MCQs** at the end of each chapter: an interactive widget with four options, single best answer, instant per-option feedback and retry; one-step reasoning pitched to build confidence, with each distractor's feedback naming the mistake it embodies.
- **Visual-first:** structures, diagrams, and plots preferred over prose where possible. Interactive figures (e.g. titration curves, energy diagrams, ionisation explorers) where manipulation genuinely aids understanding — see Interactivity strategy below.
- **Molecular structures** rendered programmatically (RDKit from SMILES) for consistency, or as static images where simpler.
- **Language:** British English, consistent with NUS conventions. Tone: direct, plain, and friendly; no condescension, no unnecessary jargon; every new term defined at first use.

## 7. Technical requirements

- **Platform:** Jupyter Book 2 — the MyST engine (`mystmd`). Content in MyST Markdown; `myst.yml` holds site config and table of contents. Chosen over classic Jupyter Book (Sphinx-based, maintenance mode) for its web-first output, plugin system, and active development.
- **Toolchain:** Node.js (MyST engine, Svelte builds) and Python (generated figures via matplotlib/RDKit). Dependencies pinned (`package.json` lockfile, `requirements.txt`).
- **Repository:** Git, local commits initially; structure compatible with later GitHub hosting and GitHub Pages / Netlify deployment.
- **Build:** reproducible from a clean clone — single documented build path; static site output.
- **Executable content:** any build-time-executed cells must run cleanly with no hidden state; execution errors fail the build.
- **Accessibility:** alt text on all figures; colour-blind-safe palettes; readable on mobile; interactive widgets must degrade gracefully (a static fallback image or description when JS is unavailable).

### Interactivity strategy (tiered)

1. **Tier 0 — static generated figures (default):** matplotlib/RDKit output baked at build time. Used unless interaction demonstrably teaches something a static figure cannot.
2. **Tier 1 — Svelte islands:** self-contained interactive widgets (e.g. titration-curve slider, pH/pKa ionisation explorer, energy-diagram explorer, 3D molecule viewer) written as Svelte components compiled to custom elements (web components), shipped as one small JS bundle and embedded in pages as plain HTML tags. No Jupyter kernel, no server; instant load. This is the primary interactivity mechanism.
3. **Tier 2 — kernel-backed execution (escape hatch only):** Thebe/JupyterLite-style live code execution. Not planned; adopt only if a future need cannot be met by Tier 1.

**Known risk:** mystmd does not yet expose a first-class config option for loading custom site-wide JS (open feature request, [myst-theme#437](https://github.com/jupyter-book/myst-theme/issues/437)); current paths are raw-HTML script embedding or the `{anywidget}` directive. M1 includes a spike to validate the Svelte custom-element loading path end to end before widgets are built at scale. *(Resolved in M1 — see CLAUDE.md, "How the widget pipeline works".)*

### Library policy

Adopt existing JavaScript libraries only where building the capability ourselves is unrealistic; keep everything simple as hand-written Svelte. Decisions:

- **3D molecular visualization: 3Dmol.js** (BSD-3), wrapped as the `chem-mol3d` custom element. Used for molecular shape (Ch. 3), biomolecules, and receptor–ligand content. Mol*/NGL rejected as overkill for teaching figures.
- **2D structures: build-time RDKit (Python) → static SVG.** No 2D-drawing JS shipped by default. If a chapter needs interactive 2D (atom/group highlighting), adopt SmilesDrawer (MIT, ~150 kB); RDKit-JS (WASM) is rejected for reader-facing use — multi-MB payload and its npm maintenance is in transition (April 2026).
- **Structure-drawing exercises (M5): JSME first, Ketcher fallback.** Both free; verify JSME's bespoke licence terms before shipping. Not needed before the question-bank milestone.
- **Graphs (titration/ionisation curves, thermodynamics diagrams): custom Svelte + d3 micro-modules.** `d3-scale` and `d3-shape` (ISC, ~14 kB gzipped together) provide scales, ticks, and path generation as pure maths utilities; Svelte owns the DOM, sliders, and reactivity. Proven by the `chem-titration` widget. Full charting frameworks rejected: Plotly (~1 MB, dashboard-oriented), Chart.js/ECharts (canvas, poor maths annotation), JSXGraph (education pedigree and MIT/LGPL dual licence, but duplicates our slider/interaction layer and owns its own rendering). Observable Plot (ISC, built on D3) is the pre-approved fallback for any future data-heavy statistical chart, lazy-loaded per page.
- **Periodic table and other simple interactives: custom Svelte only.** Bespoke widgets are smaller and pedagogically targeted.

Rules for any future adoption: permissive licence (BSD/MIT/Apache); heavy libraries must be lazy-loaded per page via dynamic import (the base widget bundle stays tens of kB); molecule/structure data ships as local static files, never fetched from third-party services at read time.

## 8. Milestones

1. **M1 — Scaffold:** repo structure, `myst.yml` config, TOC stubs for all chapters, build pipeline working, and an interactivity spike — one Svelte custom-element widget rendering correctly in the built site.
2. **M2 — Part I draft:** chapters 1–8 with objectives, content, worked examples, self-checks.
3. **M3 — Part II draft:** chapters 10–15.
4. **M4 — Part III draft:** chapters 16–19.
5. **M5 — Review pass:** clinical correlates verified, question bank complete, figure polish, external review by colleagues.
6. **M6 — Publish:** public hosting and student-facing release.

## 9. Success criteria

- A student with only O-level chemistry can work through the book unaided and follow all mainstream explanations.
- Coverage audit: every chemistry concept invoked in the Year 1 biochemistry and pharmacology teaching materials is taught somewhere in this book.
- Build passes from clean clone; all executable content runs without errors.
