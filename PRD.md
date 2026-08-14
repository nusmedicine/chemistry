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
4. **Amount of substance and concentration** — moles, molarity, dilutions, clinical units and unit conversion. *Bridge: lab values, drug dosing.*
5. **Water, acids, bases, and buffers** — pH, Ka/pKa, conjugate pairs, Henderson–Hasselbalch, titration curves. *Bridge: bicarbonate buffer, acid–base physiology.*
6. **Equilibrium and thermodynamics** — Le Chatelier (qualitative), ΔG, spontaneity, coupled reactions. *Bridge: ATP, metabolic pathway logic.*
7. **Kinetics and catalysis** — reaction rates, activation energy, catalysts. *Bridge: enzymes, Michaelis–Menten intuition.*
8. **Oxidation and reduction** — oxidation states, electron transfer, redox couples. *Bridge: NAD⁺/NADH, FAD, electron transport chain.*

### Part II — Organic chemistry for the life sciences
9. **Carbon frameworks** — hybridisation (qualitative), skeletal formulae, drawing and reading organic structures.
10. **Functional groups** — hydroxyl, carbonyl (aldehyde/ketone), carboxyl, amino, amide, ester, ether, thiol, phosphate; recognising them in biomolecules and drugs.
11. **Isomerism and stereochemistry** — structural isomers, cis/trans, chirality, enantiomers, R/S and D/L conventions. *Bridge: L-amino acids, D-sugars, thalidomide, single-enantiomer drugs.*
12. **Reactions of the carbonyl group** — nucleophilic addition, hemiacetals/acetals, imines. *Bridge: sugar ring forms, glycation (HbA1c), pyridoxal phosphate.*
13. **Carboxylic acids, amines, and ionisation** — pKa of functional groups, charge state at physiological pH, zwitterions. *Bridge: amino acids, drug absorption and distribution.*
14. **Condensation and hydrolysis** — esters, amides, phosphoesters/anhydrides; making and breaking biological polymers. *Bridge: peptide bonds, triglycerides, DNA backbone, ATP.*

### Part III — Bridge to biochemistry and pharmacology
15. **The biomolecules** — carbohydrates, lipids, amino acids and proteins, nucleotides, viewed as applied functional-group chemistry.
16. **Molecular recognition** — non-covalent binding, complementarity, affinity; receptor–ligand and enzyme–substrate interactions.
17. **The chemistry of drugs** — ionisation and pKa in absorption, lipophilicity (logP), the chemistry of phase I/II drug metabolism, prodrugs; worked examples with common drugs (aspirin, paracetamol, penicillin, omeprazole).

## 6. Pedagogical requirements

- **Clinical anchoring:** every chapter opens with a motivating clinical or biomedical hook and ends with a "Why this matters for medicine" section.
- **Learning objectives:** listed at the top of each chapter; content maps to them.
- **Progressive build:** strict dependency ordering; later chapters may assume earlier ones but never forward-reference.
- **Worked examples** for every quantitative skill (concentrations, pH, Henderson–Hasselbalch).
- **Self-check questions** at the end of each chapter with hidden/collapsible answers.
- **Visual-first:** structures, diagrams, and plots preferred over prose where possible. Interactive figures (e.g. titration curves, energy diagrams) via executable Python cells where they add value.
- **Molecular structures** rendered programmatically (RDKit from SMILES) for consistency, or as static images where simpler.
- **Language:** British English, consistent with NUS conventions. Tone: direct, plain, and friendly; no condescension, no unnecessary jargon; every new term defined at first use.

## 7. Technical requirements

- **Platform:** Jupyter Book, MyST Markdown content, Python for generated figures and interactive content.
- **Repository:** Git, local commits initially; structure compatible with later GitHub hosting and GitHub Pages / Netlify deployment.
- **Build:** reproducible from a clean clone — pinned dependencies in `requirements.txt`, single build command.
- **Notebooks/executable content:** must execute cleanly during build; no hidden state; execution errors fail the build.
- **Accessibility:** alt text on all figures; colour-blind-safe palettes; readable on mobile.

## 8. Milestones

1. **M1 — Scaffold:** repo structure, Jupyter Book config, TOC stubs for all chapters, build pipeline working.
2. **M2 — Part I draft:** chapters 1–8 with objectives, content, worked examples, self-checks.
3. **M3 — Part II draft:** chapters 9–14.
4. **M4 — Part III draft:** chapters 15–17.
5. **M5 — Review pass:** clinical correlates verified, question bank complete, figure polish, external review by colleagues.
6. **M6 — Publish:** public hosting and student-facing release.

## 9. Success criteria

- A student with only O-level chemistry can work through the book unaided and follow all mainstream explanations.
- Coverage audit: every chemistry concept invoked in the Year 1 biochemistry and pharmacology teaching materials is taught somewhere in this book.
- Build passes from clean clone; all executable content runs without errors.
