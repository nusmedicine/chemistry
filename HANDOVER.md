# HANDOVER

Read this first when starting a fresh session on this project. It says where the
project stands, what is decided, and what comes next. The reference documents it
points to are the source of truth — this file is the map, not the territory.

## What this project is

An online textbook, **Chemistry Foundations for Medicine**: the general and
organic chemistry an incoming NUS Medicine student with ~O-level chemistry needs
before biochemistry and pharmacology. Built with Jupyter Book 2 (the MyST
engine) plus interactive Svelte widgets. Published at
https://nusmedicine.github.io/chemistry/ from github.com/nusmedicine/chemistry
(GitHub Actions deploy on every push to master; see CLAUDE.md).

## Read in this order

1. [CLAUDE.md](CLAUDE.md) — commands, repo conventions, the widget pipeline's
   "do not regress" constraints, environment quirks. Operational truth.
2. [PRD.md](PRD.md) — scope, 19-chapter outline in three parts, interactivity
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

- **M1–M4 complete. Every chapter in the book is drafted.** Part III's
  roadmap page and chapters 16 (biomolecules reading course), 17 (chemical
  moves of metabolism), 18 (molecular recognition — folding, base pairing
  with a 3D 1BNA duplex, bilayer machinery, Kd and the occupancy curve)
  and 19 (the chemistry of drugs) are all written and browser-verified.
  **M5, the review pass, is what remains** — see the next-steps section.
- **All three parts open with roadmap pages** (`/foundations-roadmap`,
  `/organic-roadmap`, `/bridge-roadmap`) — see the decisions section.
  Part III's acts are Assembly (16) / Transformation (17) / Recognition
  (18) / Drugs (19), with two skip dependencies (16 → 18, 17 → 19).
- **Part III was replanned to four chapters in August 2026** after an
  evidence scan (biochem-education threshold concepts, chemical-logic-of-
  metabolism literature, pharmacology teaching evidence) and an adversarial
  review of the old three-chapter outline: metabolism had no home despite
  ch 4 calling respiration "Part III's centrepiece". New: ch 17 "The
  chemical moves of metabolism". Ch 16 is a covalent reading course and
  ch 18 the non-covalent second pass (two-pass design — both user
  decisions). The working brief (PART3.md) was deleted once Part III was
  drafted and its audit actions closed; it is recoverable from git history
  (last present at commit 28f5f84) if the evidence behind the design is
  ever needed again. The PRD outline carries the condensed version.
- **The writing law hardened again in the August 2026 style audit**
  (AUDIT.md is retired — every finding is either fixed or codified in
  WRITING.md): punctuation
  budgets (semicolon-antithesis, drumroll colons, em-dash cap including MCQ
  feedback), retired furniture ("Three previews of later chapters:",
  "A common error is…" as a fixed opener), bridge-into-hook flow with
  variety, agency-personification ban (grip/grab/claim/announce/wear/spend),
  applause-line and caption-template rations, no verbatim sentence reuse.
  The closing section of every chapter is now **"Where this leads"** (2–4
  varied bullets, no lead-in sentence) — the old "Why this matters for
  medicine" is gone book-wide. All 13 drafted chapters were swept, one
  commit each; the `.claude/skills/prose-sweep` skill automates the audit
  for future chapters. Earlier rules still stand: transactional and mixed
  metaphors banned; chapter numbers only in bridges and Where-this-leads
  pointers.
- **The Part I pass is done (August 2026):** chapters 2–9 converted to
  bridge-plus-link openings with hook facts folded into their sections
  (ch 1 keeps its concrete-fact opening by design), MCQ length parity
  applied, and raw LaTeX purged from MCQ stems (the widget renders
  `$...$` as literal source). Two book-wide MCQ findings from that pass:
  the widget shows options **in authored order**, so correct answers must
  sit at varied positions (rule now in WRITING.md and the prose-sweep
  skill; every chapter reordered), and widget text is plain text only.
- **The punctuation budget is now enforced book-wide** (August 2026, user
  decision). Chapters 1–14 had been written before the rule hardened and
  ran 4–8× over the em-dash allowance and 2–3× over semicolons; every
  instance was recast rather than swapped for a comma. The whole book now
  sits inside budget (worst case 3.2 semicolons per 1000 words, 0.6 of the
  em-dash allowance; Parts I and II carry no em dashes at all). A
  whole-book sweep at the same time found no banned words, no verbatim
  cross-chapter sentence reuse, and uniform furniture in all 19 chapters.
- **Part I has been resequenced three times in August 2026**: equilibrium
  split out and moved before acids; a "Chemical reactions" chapter inserted
  as ch 4; and finally **chapters 7 and 8 swapped** so the order follows the
  roadmap's thematic acts ("What governs change" = equilibrium + energy;
  "Two particles run the body" = acids + redox). Current Part I order:
  1 atoms · 2 bonding · 3 shape/forces · 4 chemical reactions ·
  5 moles/concentration · 6 equilibrium · **7 reaction energy and rates ·
  8 acids/bases/buffers** · 9 redox. The book is 19 chapters (Part III
  grew to four in the August 2026 replan — see below).
- **[LEDGER.md](LEDGER.md) is the defence against recurrence**: every term and
  notation each chapter introduces, with a mandatory pre-commit sweep (rule in
  WRITING.md). Keep it current in the same commit as any chapter change.
- **Chapter 8 (acids) is the original style-calibration sample**; match its
  voice, widget usage, and MCQ style — as amended by the newer WRITING.md
  rules above, which post-date it. Run the `/prose-sweep` skill on any
  chapter before committing it.
- **Part II so far:** 10 carbon frameworks (element-role table, RDKit
  figures); 11 functional groups (groups-at-a-glance table, chem-groupspot);
  12 stereochemistry (isomer-comparison table; three-point-contact figure
  replaced the glove analogy; chem-superpose with spin toggle and persistent
  substituent highlight — SDFs generated locally with RDKit, never
  downloaded, and `ch12_threepoint.py` is kept separate from
  `ch12_stereo.py` so the aligned SDF the widget hardcodes indices into is
  never regenerated by accident); 13 acids/amines/ionisation (pKa table,
  chem-zwitterion pools explorer, diprotic chem-titration showing double
  buffering); 14 carbonyl (product table as the chapter's spine, four RDKit
  reaction schemes including the acetal step, glycation/HbA1c as pointers
  only); 15 condensation/hydrolysis (link-family table as the spine, five
  RDKit schemes including ATP with its anhydride/ester links highlighted,
  the 55 mol/L water argument, favoured-but-slow closing; ch 7's coupling
  pointer was retargeted from "Part III" to "later chapters" since the
  phosphate-link chemistry now lands here). Ch 10–14 were de-drifted in August 2026 against the anti-drift
  rules now in WRITING.md: bridge-only openings, tables/bullets as
  organisers, no protagonist molecules, clinical facts as one-sentence
  anchors or pointers, every named transformation drawn, MCQ options
  length-matched and plausible.
- **Part III so far:** 16 biomolecules (covalent reading course:
  Haworth-style rings and α/β anomers, glycosidic links with the
  starch/cellulose payoff, glycation/HbA1c taught, fatty-acid shorthand,
  glycerol anatomies and cholesterol, side-chain classes and N→C reading,
  nucleotide anatomy and the 5′→3′ phosphodiester backbone; two matplotlib
  Haworth schematics + five RDKit figures + a locally generated 3D
  β-glucose SDF); 17 chemical moves of metabolism (staircase burn as
  spine, seven-row moves table, hydride/phosphoryl/acyl transfer, C–C
  change beside carbonyls, transamination, the "high-energy bond"
  correction, carriers as loaded-but-blocked, steady state vs equilibrium
  with the 65 kg/day ATP example; five figures); 18 molecular recognition
  (attractions table, folding and denaturation, base pairing with a 3D
  1BNA duplex — RCSB PDB, waters stripped, committed to
  `interactive/public/structures/dna-duplex.pdb` — bilayer machinery, Kd
  and the occupancy curve drawn as the titration sigmoid's twin, pH-shift
  worked example; four figures); 19 the chemistry of drugs (four worked
  medicines as the spine table, structure-first ionisation then the ratio
  arithmetic, logP and the blood–brain barrier, the pH partition rule
  taught with its failure stated, ion trapping with the new
  `{chem-partition}` widget on aspirin in alkalinised urine, phase I/II as
  ch 17's moves with paracetamol and NAPQI worked through, prodrugs,
  penicillin's β-lactam as the covalent exception, single-enantiomer
  medicines; five figures). All four drafted to the current standard and
  browser-verified. Ch 19 is the longest chapter in the book (about 2,230
  words of prose against ch 16's 1,705) because it cashes eleven forward
  pointers from Parts I–III.
- **Chapter 7 was reworked in August 2026 and now carries two widgets.**
  `{chem-profile}` separates ΔG from the activation barrier, and
  `{chem-coupling}` replaced the old `energy-coupling.svg` outright. The
  chapter also gained the kJ/mol unit (moved forward from ch 9) and the
  share of collisions that clear a barrier. Two widgets is the most in
  Part I; they do different jobs and sit in different sections, but worth
  a look during the M5 read-through — if it reads as crowded, the profile
  explorer is the one that could retreat to the demo page.
- **Chapter 17's steady-state figure became the `{chem-steady}` widget
  (August 2026).** Two user decisions during the mockup round: the vessel
  holds A ⇌ B inside (not a single species), so sealing has a visible
  payoff and steady state visibly holds the ratio away from 2; and the
  molecules must move like a fluid, not shuffle in a grid (the first
  mockup re-packed a lattice on every removal and read as a queue). The
  fluid engine (rAF wander + separation pass, chemistry on a 500 ms tick)
  is reusable if another population widget is ever wanted.
- **The M5 read-through ran in August 2026** (findings brief: [REVIEW.md](REVIEW.md),
  sections A–G closed, H open). Method: four read-only agents in parallel
  (Parts I, II, III with the organiser lens; a whole-book vocabulary-drift and
  forward-pointer audit), every flagged item verified against the text before
  it entered the brief, then fixes in order — correctness first (one chapter
  per commit), organisers (existing spine tables moved *before* their walks in
  ch 11, 12, 15; new tables in ch 2, 3, 16, 17, shown before committing),
  vocabulary standardisation (lone pair, sulfur, dissociated = ionised, ...),
  ledger sweep, pointer audit, polish. It added one WRITING.md rule,
  **"Hierarchy made visible"** (a run of three or more sibling categories
  gets a table or list at the point of divergence, and headings mirror the
  hierarchy; step 10 of the review checklist; also in the prose-sweep skill),
  which the user asked for on seeing that categories arrived with no map.
  **The rule was reshaped once**: the first fix put the detailed comparison
  table at the fork, and on sampling the result the user found a table of
  unfamiliar terms under "The hydrogen bond" confusing. The settled form
  (mocked on ch 3, approved, then applied to ch 2, 11, 12, 14, 15, 16, 17)
  is the textbook one: a light preview at the fork (a sentence, or bullets
  when there are three or more members, names and one phrase each, no
  data), a family heading with `###` sub-headings per member (the first
  `###` in the book), and the comparison table at the *end* of the run as
  the summary. Notable corrections: "five orders below sodium" (three places;
  it is ~6.5), chlorine 35.5 against an integer mass-number definition,
  CO₂'s shape against the pairs rule, ch 4's reversible example was a
  physical change, ch 14's "no other group reacts with water", ch 17's CO₂
  provenance and its "ester chapter", ch 19's two covalent exceptions and its
  phase I → II wording against paracetamol, ATP used before ADP existed.
  Ch 18's dose–response and competition pointers now point outside the book
  (ch 19 deliberately does not teach them). Ch 19 lost one restating
  paragraph and keeps its length; the body-water worked example cashes
  ch 5's Doses pointer. Still open (REVIEW §H): definition-first section
  openers in about a dozen places — a judgement pass, not a mechanical one.
- **The site is styled by [styles/custom.css](styles/custom.css)** (August 2026,
  user decision after three mockups). MyST's book-theme is deliberately minimal
  Tailwind, so out of the box the widgets looked more designed than the prose
  around them. The chosen direction ("modern docs") keeps the sans body but adds
  a real type scale, an accent matched to the widgets' own palette, top-ruled
  H2s, an accent tick on H3s (so the member sections of a run read as
  subordinate), tables as cards, admonitions matched to the widget cards, and a
  sidebar where parts are quiet uppercase labels and the current chapter is a
  filled pill. Rejected: an editorial serif treatment (its serif body fought the
  widgets' sans UI, and most chapters carry widgets) and an NUS-branded blue/
  orange scheme (would need a steer on official marks). Wired via
  `site.options.style`, served as /myst-theme.css, subpath-safe.
  **Three gotchas for anyone editing it:** there is no `.prose` wrapper (body
  content is `article.content`, children unclassed); sidebar part headers are
  `div.myst-toc-item` while chapter links are `a.myst-toc-item`; and the
  theme's `article-grid` already centres the body column (measured 364–997 in
  a 1440 viewport), so do not "fix" the layout — an earlier read of it as
  left-hugging was an artefact of a downscaled screenshot.
- **RDKit legends must be plain ASCII.** RDKit draws legends in its own
  built-in font and silently drops glyphs it lacks: an em dash renders as
  a blank gap and a Greek letter vanishes. Seven ch 16 legends had shipped
  with missing dashes; fixed and regenerated in August 2026. Matplotlib is
  unaffected. The constraint is documented in both figure scripts.

## The widget toolkit (all proven, all theme-aware)

| Directive | What it does | Chapter use |
| --- | --- | --- |
| `{chem-bridge}` | Chapter-opening bridge: "From …" kicker over a muted plain-text recap (prose directive, not a Svelte island; kicker = first `<p>`, styled by CSS the widget bundle injects post-load) | Every chapter after ch 1 |
| `{chem-atom}` | Electron-shell viewer, H through Ca, valence highlighted | Ch 1 |
| `{chem-bond}` | Electron-pair tug-of-war across the covalent–polar–ionic continuum | Ch 2 |
| `{chem-mol3d}` | Rotatable 3D molecule (3Dmol.js, lazy chunk); local SDF/PDB files in `interactive/public/structures/` (`:format: pdb` for the DNA duplex); `zoom` option for small molecules | Ch 3, 16, 18 |
| `{chem-dilution}` | Fixed solute, variable volume; particles in constant motion | Ch 5 |
| `{chem-lechatelier}` | Disturb A⇌B, watch conversion restore the fixed ratio | Ch 6 |
| `{chem-ionisation}` | Two-pool equilibrium explorer: molecules migrate with pH, continuous two-way exchange at rest; starts at the pKa | Ch 8, 13; later 18 |
| `{chem-titration}` | Exact charge-balance titration curve, pKa slider, buffer band; with `:pka2:` set it titrates a fully protonated amino acid — two sliders, two buffer bands, two equivalence points | Ch 8; diprotic in ch 13 |
| `{chem-mcq}` | Interactive MCQ: instant per-option feedback, retry, localStorage persistence, per-question Reset | Every chapter |
| `{chem-progress}` | "n of m correct" dots + Reset all; place once under the Check-your-understanding heading | Every chapter |
| `{chem-roadmap}` | Part roadmap (arg = part number, 1–3): syllabus spine of clickable chapter rows, hover-explained dependencies, plain-list fallback | Roadmap pages |
| `{chem-hydrogens}` | Implied-hydrogen drill on a skeletal formula (arg = key: ibuprofen, citric-acid, isopropanol): click a carbon, choose 0–3; right answers pin an H tag where the hydrogens would be drawn (tag direction baked as the opposite of the mean bond direction), wrong answers get a bond-counting hint (ring corners get the ring hint), never the number; the formula assembles from the tags plus written-out hydrogens once every carbon is tagged. Assets baked by the ch 10 figure script into `interactive/public/hydrogens/`, same recipe as groupspot | Ch 10 (ibuprofen); demo page shows citric acid |
| `{chem-groupspot}` | Find-the-group quiz on a real molecule (arg = key: aspirin, paracetamol, adrenaline, alanine, glucose); assets baked by ch 11 figure script into `interactive/public/groups/` | Ch 11; more molecules addable |
| `{chem-superpose}` | Enantiomer viewer with L / D / superimpose tabs plus a spin toggle; the fourth substituent stays highlighted in every tab; second SDF record pre-aligned at build time onto three substituent anchors; camera pivots on the chiral centre | Ch 12 |
| `{chem-coupling}` | Coupled pathway stepped through (Next/Back): molecules above, energy of the whole mixture below. Draws one continuous route through a shared intermediate (A → A–P → B) instead of a climb beside a drop, moves the phosphate as an object, and writes water and free phosphate into every stage. Replaced `energy-coupling.svg` outright | Ch 7 |
| `{chem-profile}` | Energy-profile explorer: ΔG and the activation barrier on independent sliders, catalyst toggle lowering the barrier with ΔG untouched (uncatalysed curve kept as a dashed ghost). Reports the Maxwell–Boltzmann share of collisions carrying enough energy, exp(−Ea/RT); quotes no rate, timescale or speed-up factor, because a profile does not fix one | Ch 7 |
| `{chem-partition}` | Ion-trapping explorer: one population of molecules across a membrane between two equal-volume compartments, only the uncharged form crossing; one compartment's pH on the slider, per-side uncharged share ("1 in 7900 uncharged") and the steady-state concentration ratio | Ch 19 |
| `{chem-steady}` | Steady state against equilibrium: one vessel of A ⇌ B (rests at B : A = 2, ch 6's constant), an inflow tap supplying A, an outflow tap draining the mixture, a seal that shuts both. Molecules move like a fluid (wander inside a liquid whose surface tracks the count, pairwise separation, arrivals fall in from the pipe mouth, departures drift out the outlet). Matched taps: level holds, everything flows, B : A pinned below 2. Mismatched: fills, or drains until the outflow runs dry (the uncapped bottle). Sealed: relaxes to exactly 2 (fractional-accumulator interconversion), then trades one-for-one. Replaced `steady-state.svg` outright | Ch 17 |
| `{chem-zwitterion}` | Two-group ionisation explorer in the ionisation-explorer idiom: three pools (cation ⇌ zwitterion ⇌ anion) with molecules migrating as pH slides, group badges with per-group percentages, average net charge; the doubly-neutral form (~1 in 10⁷) is deliberately omitted | Ch 13 |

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
  look-back; a "threads" map of anchoring ideas across all 19 chapters
  (revisit once Part II exists).
- **Bridge paragraphs** (August 2026): every chapter after the first *opens*
  with a 2–3 sentence bridge (before the hook) stating what the previous
  chapter established and pointing it at this chapter's question; the hook
  lands as its own second paragraph (rule in WRITING.md). Chapters 2–13 have
  them. **Later in August 2026 the bridge became the `{chem-bridge}`
  directive** — a "From chapter N" kicker over slightly muted prose — after
  a pedagogy review (user-driven): the bridge-to-hook seam read as
  disjointed, and labelling the recap fixes the expectation without boxing
  the hook (boxed hooks signal "skippable", and the hooks are load-bearing
  anchors). Bridge prose no longer opens with "Chapter N"; the kicker
  carries the attribution. **Then the standalone hook was retired
  altogether** (user decision, after ch 14's hook inflated into a
  distractor): the opening is now bridge + link to the chapter's subject,
  objectives directly after, and concrete facts live inside the sections
  that teach them. **Every chapter in the book now follows this form**
  (Part II after its de-drift pass, Part I after the August 2026 Part I
  pass, Part III written to it from the start); ch 1, having nothing to
  recap, opens on a concrete fact instead. The Part II roadmap acts were regrouped:
  ch 13 sits under "What makes molecules distinct" (groups, handedness,
  charge), and "The reactions of biology" is ch 14–15.
- **Reference discipline** (August 2026, user-driven): chapter numbers only
  in bridges and Why-this-matters pointers; concepts by name everywhere
  else. Transactional and mixed metaphors are banned habits in WRITING.md.
  Both rules were retro-applied book-wide — do not reintroduce.
- **A profile cannot give a rate, and no widget may imply otherwise.**
  Building `{chem-profile}` turned up a real hazard: the first draft
  labelled barrier heights with timescales ("years at body temperature"),
  which fails an Arrhenius check by orders of magnitude, and the proposed
  repair (a speed-up factor from exp(ΔEa/RT)) was also wrong, since that
  cancellation needs matched pre-exponential factors and a catalyst opens a
  different route. Only exp(−Ea/RT), the share of collisions carrying
  enough energy, follows from a profile alone. The widget states its own
  limit on its face. Keep both rules if the widget is ever extended.
- **Coupling is drawn as a shared intermediate, never as two arrows.**
  The retired `energy-coupling.svg` put a climb beside a bigger ATP drop,
  the form the education literature ties to the idea that ATP releases
  energy for another reaction to collect (hydrolysis in isolation would
  only warm the solution). Instructors who explain this well use phosphoryl
  transfer through a common intermediate instead; experiment also shows
  figures that write water and the formed bonds into the reaction improve
  student answers. Ch 7 now names the phosphate as the thing that passes,
  and ch 17's "coupling, performed in a single reaction" lands as a
  continuation rather than a correction. Sources are in the commit message
  (2fe183c).

## Open questions

- Deployment is settled (August 2026): GitHub Pages project site under the
  /chemistry subpath, built by .github/workflows/deploy.yml with
  BASE_URL=/chemistry; widget assets resolve relative to the bundle URL
  (interactive/src/lib/assetUrl.js), verified live. The github-pages
  environment allows master (added by API; the auto-created policy only
  allowed main). The action versions (checkout/setup-node v4) trigger a
  Node-20 deprecation annotation; bump when convenient. The index page tab
  title doubles the site name ("Chemistry Foundations for Medicine -
  Chemistry Foundations for Medicine") because index.md's H1 equals the site
  title; cosmetic.
- mystmd may ship `site.options.scripts` (myst-theme#437) — if it lands, the
  loader-injection step can be simplified away.

## Immediate next steps

1. **The widget shortlist is drained.** `{chem-steady}` (ch 17, commits
   bfaf8cd + 54ea0d2) and `{chem-hydrogens}` (ch 10, commit 1eed7ec) both
   landed in August 2026 — see the status section and the widget table.
   The established widget sequence held for both and is the recipe for
   any future one: read the sections concerned, mock up in the scratchpad
   as a plain HTML page served on its own port (a temporary `mockup` entry
   in `.claude/launch.json` pointing at the scratchpad dir works; revert
   it before committing), get the design approved via AskUserQuestion
   with a recommendation first, then build (component in
   `interactive/src/`, `WIDGETS` entry in `main.js`, directive in
   `plugins/widgets.mjs`, demo-page section, ledger check, full build,
   fresh-tab verification, commit). Deferred, not rejected: an
   auto-playing variant of `{chem-coupling}` with no clicking; its step
   state is a single index with advance()/back(), so a timer can drive it
   without restructuring, but it must respect the reduced-motion query
   already wired for the phosphate's transition. Rejected as duplicative: a
   Kd slider for ch 18, a 3D before-and-after for ch 14, an equation
   balancer for ch 4.
2. **The read-through, length check and pointer audit are done** (see the
   status section and REVIEW.md). What remains of M5, in rough priority:
   REVIEW §H (abstract section openers, ~a dozen, judgement pass); a
   re-read of the four chapters that gained new tables (2, 3, 16, 17) to
   check the tables read as maps and not as furniture; then the PRD's M5
   items — question bank, clinical verification of every anchor number,
   figure polish, external review. The deferred roadmap ideas (per-chapter
   MCQ progress on roadmaps, an end-of-part concept web, a book-wide
   "threads" map) become live once the text is stable. Delete REVIEW.md, or
   fold §H into WRITING.md, when it is closed.
3. Standing checklist per chapter or widget change: widgets only where
   they earn their place; static seaborn/RDKit figures otherwise (figure
   scripts in `scripts/figures/`, one per chapter); every named
   transformation gets its own scheme; five `{chem-mcq}` (length-matched
   options, correct answer at varied positions — the widget renders
   authored order) + one `{chem-progress}`; `/prose-sweep`; ledger sweep;
   full `npm run build` plus fresh-tab browser check before committing.
   Note the browser console buffer is cumulative per tab — an error may
   date from an earlier page load, so check against the load sequence
   before debugging. When driving a Svelte widget from `javascript_tool`,
   wait two animation frames after each synthetic event before reading
   the DOM; Svelte 5 flushes asynchronously and a synchronous read shows
   stale state, which looks like a broken widget and is not.
