# Style and flow audit — August 2026

Consolidated findings from a three-way sweep (language tics Part I, language tics
Part II, whole-book flow review) of chapters 1–13 plus both roadmap pages.
Working checklist for the pre-Part-III cleanup. Delete when done.

## STATUS — sweep executed 15 Aug 2026

All of section A (tics), B1 (reader-facing breaks), B2 (worked examples and
MCQs) and B3 (pacing/ordering) were fixed across chapters 1–13, one commit
per chapter, after the WRITING.md amendments (commit "Codify anti-tic
writing rules") and the 7↔8 resequence. The `/prose-sweep` skill encodes
the method for future chapters. Spot checks confirm zero hits for the old
heading, "Three previews", "A common error", the applause lines, the
agency-verb cluster, and chapter-subject meta-commentary; semicolon density
is down from 8.5–15/1k words to 2–10/1k gross (remaining instances are
audit-lists, single definitional pairs, and varied MCQ feedback, not the
A;B template).

Consciously left as-is (cosmetic tier):
- B4 hook-formula repetition: chapters 3, 7 (energy) and 12 still open on a
  two-similar-things contrast; each earns it individually. Revisit only if
  it grates on a full read-through.
- B4 kitchen-vs-clinic hook distribution — unchanged.
- Ch 11 "Same group, same behaviour" appears as heading, rule and MCQ
  feedback — kept: it is the chapter's named rule and a ledger term.
- Part II roadmap still describes stub chapters 14–15 (expected until they
  are drafted).

The banned-word list itself is clean (zero hits for delve/crucial/robust/
Moreover/Interestingly/Remember-that). What survives is syntax, rhythm, and
furniture — patterns WRITING.md does not yet name.

## A. Language tics, by severity

### A1. Punctuation rhythm — the #1 fingerprint

- **Semicolon antithesis** ("Drawings can only argue; rotation convinces.") is
  the book's default sentence: 8.5–15 semicolons per 1,000 words vs ~2–3 in
  published nonfiction. Worst: ch 9 (15.0/1k), ch 6 (13.8), ch 12 (13.4).
  **MCQ feedback is the extreme case: 137–140 of 260 option-feedback strings
  (53%) contain a semicolon**, nearly all the same A;B antithesis shape —
  ch 12 has ten consecutive feedback strings in the mould.
- **Em-dashes at 5–10× the stated once-per-page cap**: 20–35 per chapter,
  one per 54–88 words. Worst files: ch 11 (33/1794 words), ch 9, ch 2.
  92 of 260 MCQ option lines carry one.
- **Drumroll colons** ("…and the reason is a single feature: carbon forms
  four strong bonds") — 10–21 per chapter. Ch 11 lines 34–51: four consecutive
  group-definition paragraphs all built on `The **X** is [structure]: [gloss]`.
- Combined: ch 8 body prose has one marked punctuation event every 30 words.

Fixing this collapses several downstream tics (the twin-clause frame and the
`, not Y` tail ride on these marks).

### A2. Repeated chapter furniture (template seams)

- **"Three previews of later chapters:" appears verbatim in all 13 chapters** —
  the most visible seam in the book, and hard-codes rule-of-three.
  Recommendation: delete the line; the bullets stand alone.
- **Bridge template ×12**: every bridge opens with the literal word "Chapter N"
  and most end with "This chapter …" as the subject. Vary: open some bridges
  on the idea, let the number arrive in clause two.
- **"A common error is…" ×10** — WRITING.md *prescribes* this wording, so the
  guide itself created the formula. Amend the rule to require the factual
  register, not the fixed words.
- **Bold copular epigram bullets**: 22 of 36 Why-this-matters lead-ins are
  "AbstractNoun is AbstractNoun" ("Absorption is ionisation arithmetic.",
  "Enzymes are rate control.", "Digestion is bond accounting.").
- **MCQ distractor dismissal template ×12**: "X is not the Y." ("abundance is
  not the reason", "Size is not the test", "Dissolution is not the point").

### A3. Applause lines and echo structures

- **"That is the whole X" ×5** as paragraph-terminal applause (ch 3, 5, 8, 9, 12).
- **Caption/heading fragment template "One X, N Y." ×7** ("One skeleton, four
  substances.", "One carbon, five states of oxidation.") — every figure caption
  opens on the same numeral-fragment beat.
- **Numeric enumerative openers ×13**: "Two things never happen.", "Two
  consequences follow.", "Two working names complete the kit."
- **Setup–payoff hook echoes**: 7 of 9 Part-I chapters re-land the opening hook
  at the end (ch 3's 262-degree gap, ch 8's sugar bowl ×3, ch 9's half-kilogram,
  ch 13's "neutral form…lives in you" restated at line 27). Once is a
  technique; every chapter is a cadence.
- **Forward-pointer section closers**: ~10 sections in Part II and 12 in Part I
  end on a widening/teaser clause; combined with the previews list, every
  chapter previews its future twice. Duplicated closers within one chapter:
  "gets a chapter of its own" ×2 in ch 4; "is Part III's territory" ×2 in ch 8.
- Chiasmus flourish: "Small amines smell of fish — the smell of fish is amines"
  (11:47); "Chemistry counts; scales weigh" heading + "Weighing is what a
  balance can do; counting is what chemistry needs" four lines later (ch 5).

### A4. Personification as a running voice

Not desire-verbs (want/prefer/happy — zero hits) but an **agency lexicon**:
grip, grab, let go, hand over, claim, announce, fumble, wear, spend, refuse,
chase, itch to leave, two agendas, cheating both sides, job/habit. ~25 instances
in Part I; ch 3 lines 67–79 has five in fifteen lines; ch 13's proton chemistry
is told almost entirely in hold/let-go/grab-on verbs. Related: **"carry" ×64
book-wide** (37 in the four Part-II chapters) as the default verb.

Nuance to decide: "donates/accepts a proton" is literal chemistry vocabulary
(donor/acceptor) and stays; the character voice (fumbles, announces, wears,
spends, cheats) is the tic.

### A5. Live banned-list violations

- **Rule of three: ~36 tricolons in Part I body prose** plus more in Part II
  ("petrol, candle wax, and the chains inside every fat"; "rigid, stable, and
  hydrogen-bonding") plus explicit three-frames ("The grammar has three
  parts", "three prefixes carry this book").
- **Meta-commentary**: "the chapter's central fact" (13:27), "This chapter
  supplies the arithmetic" (13:68), "The label is announcing the chemistry of
  this chapter" (13:53), "you can read something useful from any structure in
  this book" (11:25), "this book only needs you to read them, not assign them"
  (12:64), "The rest of this chapter explains…" (01:38), "Three previews of
  later chapters:" ×13, "belong to your biochemistry course" (09:76).
- **Editorial appraisal**: "a special case worth knowing on sight" (10:69),
  "the one worth knowing by name" (11:34), "What makes organic chemistry
  learnable is…" (11:25).
- **Non-retiring analogy**: hand/glove in ch 12 returns five times
  (lines 3, 40, 68, 118, 119); "twin(s)" ×15 in ch 12 alone plus spillover
  into 00-organic and ch 13 — a mascot, not a term.
- **Verbatim reuse across chapters**: "A catalyst changes the route, never the
  destination" appears word-for-word in 08:56 and 09:67; "run under
  management" twice in one paragraph (07:136); "Same X, same Y" fragment ×7
  corpus-wide.

### A6. Lower-severity sweeps (do while passing through)

- "exactly this/that/why" ×13 as intensifier; "the trick" ×3;
  "run/runs/running" ×60 as universal verb; management/plumbing metaphor
  family (managed equilibrium, under management, enzyme-managed) ×6;
  "which is why / that is why" ×13.
- Heading register: 15 of 63 headings use the `Noun: gloss` colon template;
  most others are aphorisms. Mix in some plain nominal headings.
- Section 08:24 "Downhill says nothing about fast" is a heading plus two
  sentences — fold into the next section.

## B. Flow findings

### B1. Reader-facing breaks (fix now)

1. **Ch 4 bridge misattributes and misremembers ch 3** (04:3): "physical
   change" is never used in ch 3 (LEDGER.md:42 wrongly credits it), and ch 3
   actually ends on the hydrophobic effect, not boiling/melting. Fix bridge,
   teach the term in ch 3 (natural spot: 03:57), correct ledger.
2. **Ch 7 runs a titration without naming it** (07:116–120): the words
   *titration* and *equivalence point* never appear in prose; ledger claims
   both. One set-up sentence before the widget fixes it.
3. **Untaught terms in MCQs**: "heavy atoms" (13:110), "polymer" (13:113),
   "lipid" (13:119), "substrate" (12:117,119). One-word fixes.
4. **"Membranes are oily inside" is load-bearing but never taught** — promised
   in ch 3, asserted in ch 7, then made the basis of ch 13's payoff section
   and MCQ 5. Ch 13 needs two sentences of actual bilayer, or ch 3 delivers it.
5. **Ch 5 gestures at notation it never shows** (05:121): "these square
   brackets" — no brackets on the page; they arrive in ch 6.
6. **Ch 10 and ch 12 teach chain-packing/rigidity twice**: 10:71–82 and
   12:27–36 re-derive the same argument with separate figures. Ch 12 should
   assume ch 10 and open on the cis/trans labels + trans fats.
7. **Roadmap contradicts reading order**: Part I roadmap (and Roadmap.svelte)
   groups acts as 6+8 then 7+9, but TOC and bridges run 6→7→8→9. Annotate or
   regroup the acts (do not resequence chapters).

### B2. Worked examples and MCQs

- **No worked example at all in ch 1, 3, 6, 8, 12.** Acute where the chapter
  states a calculable objective: ch 6 (read K — no numeric example anywhere),
  ch 8 (ΔG↔K discharged in two sentences), ch 12 (spot a chiral centre —
  never modelled, then MCQ 3 asks it cold).
- **MCQs that replay the worked example** with identical numbers: 05:136
  (9 g water), 05:152, 09:100 (ethanol→acetaldehyde). Change the numbers/
  molecule so they transfer, not recall.
- **Duplicate MCQs across chapters**: glucose-solubility question in 03:113
  and 11:105. Ch 11's should test group recognition on an unfamiliar molecule.
- **Ch 1 tests isotopes twice** (01:91, 01:123); objective 4 (shells) untested.

### B3. Pacing and ordering

- **Ch 7 is the density outlier** (5 objectives, 3 interactives, 189 lines);
  its bicarbonate worked example (07:94) sits 35 lines before the bicarbonate
  section (07:128) — move it there.
- **Ch 6 is the thinnest chapter feeding the fattest** — the equilibrium
  chapter ch 7 leans on has no numeric practice at all. Add worked example +
  a K-computation MCQ (also fixes B2).
- **Ch 1 isotopes section interrupts the electrons arc** (01:38 hands off to
  electrons; 01:40 detours to neutrons). Move isotopes up next to mass number.
- **Ch 10 paracetamol worked example stranded** (10:84–96) after the fats
  section, separated from the lactic-acid example teaching the same skill —
  reunite them, close the chapter on chain-packing.
- **Ch 9 introduces oxidation state then abandons it** (09:36–40) — shorten
  or give it one use.
- **Ch 11 ends on five widgets in a row** (11:71–91) after six groups in five
  sentences (11:27–51) — re-pace: two widgets + prose, rest as practice.
- **Ch 4 ends pointing at ch 6** while ch 5 is next; the ch 5 hand-off is
  buried at 04:60.

### B4. Cosmetic

- Ch 2 hook is the only abstract opener ("Almost everything in your body is
  molecules…") — concrete alternative on hand: salt melts at 801 °C.
- "Two near-identical things behave differently" hook formula ×6 (ch 3, 6, 8,
  12 + section hooks in 10, 11). Rework two or three; ch 6's is easiest.
- Hooks skew kitchen over clinic: chapters 3→4→6→8 open in a kitchen four in
  a row.
- Ch 2 opening self-contradiction (02:5 "never joined anything, and never
  will" vs the lattice taught at 02:17).
- Salt-dissolving explained four times (01:65, 02:43, 02:93, 03:67).
- Ch 7 title over-promises water (one paragraph of it).
- 01:84 "next sixteen chapters" — book has 18, so seventeen follow.
- Ledger drift: "molarity" (ch 5) and "equivalence point" (ch 7) listed but
  never taught; *dissociate*, *protonated/deprotonated* used but unlisted.
- 03: CO₂ linearity lives only in a figure caption (03:25) but the polarity
  argument (03:44) builds on it — one clause of prose needed.
- Part II roadmap describes ch 14/15 as if written; they are stubs (expected,
  noted).

## C. Proposed WRITING.md amendments (to make the fixes stick)

1. **Punctuation budget** (new Habits entries): semicolons — at most ~1 per
   300 words of prose, and never as the balanced-antithesis A;B frame more
   than once per section; MCQ feedback strings default to plain single-clause
   sentences. Em-dash rule already exists — add that MCQ feedback counts.
   Colon-as-drumroll: a colon introduces a list or a definition, not a reveal.
2. **No fixed furniture sentences**: delete "Three previews of later
   chapters:" everywhere; the Why-this-matters bullets follow the heading
   directly. Bold bullet labels must not all be copular "X is Y" abstractions.
3. **"A common error…"**: reword the rule to demand the factual register, any
   phrasing; forbid one fixed formula.
4. **Bridge variety**: at most half the bridges may open with the word
   "Chapter"; "This chapter" as final-sentence subject at most occasionally.
5. **Agency personification** added to the metaphor-family ban alongside
   transactional: grip/grab/claim/announce/fumble/wear/spend/refuse/cheat as
   a running register. Literal chemistry usage (donate/accept a proton,
   electron donor) is exempt.
6. **Applause-line ban**: "That is the whole X", terminal echo of the chapter
   hook, chiasmus flourishes, "One X, N Y." caption openers as a template.
7. **Distractor feedback**: vary the dismissal shape; "X is not the Y." at
   most once per chapter.
8. **No verbatim sentence reuse across chapters** (aphorisms included).

## D. Decisions — RESOLVED (15 Aug 2026)

1. Personification: thin, keep literal donor/acceptor, kill character verbs.
2. Why-this-matters: heading becomes **"Where this leads"**, 2–4 bullets,
   varied labels, no lead-in sentence.
3. Roadmap: **resequence chapters to the thematic story** — swap 7↔8 so
   Part I runs 6 equilibrium → 7 energy/rates → 8 acids/bases/buffers →
   9 redox, matching the acts.
4. Hook echoes: ration (≤ ⅓ of chapters, only where the return adds
   information). Additionally: bridges must flow into hooks, not sit as
   implants.
5. Order of work: WRITING.md amendments → `/prose-sweep` skill → resequence
   commit → per-chapter sweeps (tics + flow fixes, one commit each) → full
   build + fresh-tab check → HANDOVER/LEDGER updates.

## D2. Original decision points (for the record)

1. How hard to cut personification — full retirement of the agency voice, or
   thin to ~1 per section? (Recommendation: thin; keep literal donor/acceptor
   language; kill the character verbs entirely.)
2. Keep the three-bullet Why-this-matters structure (CLAUDE.md template) with
   varied lead-ins, or allow 2–4 bullets? (Recommendation: allow 2–4 to break
   the hard-coded triad.)
3. Roadmap acts vs chapter order: regroup Part I acts to match 6→7→8→9, or
   add an interleaving note? (Recommendation: regroup the acts — cheaper and
   cleaner than a disclaimer.)
4. Hook-echo endings: ban outright or ration (say, at most a third of
   chapters)? (Recommendation: ration; it's a good technique wrecked by
   uniformity.)
5. Order of work: WRITING.md amendments → mechanical sweeps (punctuation,
   furniture, banned-list violations) chapter by chapter → flow fixes
   (B1 first, then B2/B3) → full build + ledger sweep → commit per chapter
   or per sweep?
