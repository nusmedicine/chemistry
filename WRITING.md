# Writing guide

House style for all chapter content. The goal is prose that reads like a good tutor
explaining something they know cold — not like generated text. Every chapter must
pass the checklist at the bottom before it is committed.

## Voice

- Address the reader as **you**. Use **we** only when genuinely working through
  something together ("if we substitute into Henderson–Hasselbalch…").
- Active voice by default. Passive only when the actor is irrelevant ("the ester is
  hydrolysed in the liver").
- Confident and plain. State facts without cushioning. Where there is genuine
  uncertainty or simplification, say so once, precisely ("this model breaks down for
  concentrated solutions; that won't matter in this book").
- Dry wit is allowed, sparingly — understated, never jokey, only where it helps
  something stick. Well under one instance per section; if in doubt, cut it.
- British English throughout (ionisation, metabolised, colour).
- Localise to Singapore practice: mmol/L and local lab reference ranges, SG
  formulary drug choices, locally relevant conditions (G6PD deficiency,
  thalassaemia) where they fit the chemistry being taught.

## Structure

- **Chapters open with the bridge alone — no scene-setting hook paragraph.**
  The opening is a recap plus a link (next bullet), and the learning
  objectives follow directly. Striking facts belong inside the sections that
  teach them, where their detail is controlled; a fact placed before the
  objectives inflates into a distractor. Sections still start concrete — a
  number, a substance, a measurement — never with a definition of the field
  or a survey of coverage. The book's first chapter, having nothing to
  recap, opens directly with a concrete fact.
- The bridge is written inside the `{chem-bridge}` directive: the argument
  names what is being recapped ("chapter 3", "chapters 6 and 7", "Part I")
  and renders as a small "From …" kicker; the body is a two-or-three-
  sentence plain-text recap (no MyST markup) of what the previous chapter
  established, **ending in a plain link that names this chapter's subject**
  ("…and the most reactive centre among them is the carbonyl. Its reactions
  are the subject of this chapter."). Because the kicker carries the
  attribution, the prose refers to concepts by name and never opens with
  "Chapter N…". No tour-guide narration ("Now that we have covered…") — the
  subject is the chemistry, never the reader or the book.
- **Chapter numbers live in exactly two places**: the bridge (kicker or
  prose), and the "Where this leads" pointers. Everywhere else, refer to concepts by name — "dispersion
  forces add up", never "chapter 3's dispersion forces add up". A term defined
  earlier is simply used; that is what the definition bought. Where a body
  sentence genuinely needs to gesture forward, name the topic ("their chemistry
  gets a chapter of its own", "the carbonyl chapter shows the reaction"), not a
  number. A body full of "chapter X's Y" reads as a catalogue of chapters, not
  a book.
- One idea per paragraph. Vary paragraph length deliberately — a one-sentence
  paragraph is a legitimate emphasis tool.
- Prose carries explanation, but a chapter is not a continuous story: use a
  **table** wherever a family of things is best compared side by side (a set
  of reactions, products, properties), and **bullets or numbered steps** for
  rules, procedures, and recognisable patterns. Structure the material for
  scanning and revision, not only for reading through. Never use a list just
  to avoid writing a connected paragraph, and no bolded lead-in phrases on
  every bullet — with one sanctioned exception: the "Where this leads" list
  closes each chapter as a bold-labelled enumeration of **two to four** items,
  one per clinical application. No lead-in sentence above the bullets, and
  the bold labels vary in shape.
- **Hierarchy made visible.** Wherever a section walks through three or more
  sibling categories (kinds of force, kinds of reaction, kinds of link, cases
  of ionisation), the reader gets three signposts, in this order:
  1. **A preview at the fork** — a short paragraph, or one bullet per member
     when there are three or more, naming every member with one
     distinguishing phrase and no data ("the hydrogen bond, the attraction
     water is built on"). It answers "how many are coming, and how do they
     differ?" and nothing more.
  2. **Headings that mirror the family** — when the members are
     section-length, a family heading with a `###` sub-heading per member,
     so the reader is never inside a member without seeing the family (a
     run of three short paragraphs needs only the preview); siblings at one level, sub-cases subordinate or
     folded in, never a sub-case dressed as a sibling.
  3. **The comparison table at the end** of the run, once every member has
     been met ("The three attractions, side by side:"): the detailed
     attributes belong here, as the summary, not at the fork. A table of
     unfamiliar terms under the first member's heading confuses more than
     it maps.
  Never a list only to avoid a paragraph; the preview bullets carry a
  phrase each and stop.
- **No protagonist molecules.** A single example (glucose, aspirin) may
  anchor a section; it must not thread through the whole chapter as its
  running story. The chapter's spine is the chemistry named in its learning
  objectives; examples serve sections, one at a time.
- Sentence-case headings ("Why buffers resist pH change"), no Title Case, no
  "Topic: Clever Subtitle" colon constructions. Most headings are plain
  nominal ("Activation energy"); an aphoristic sentence-heading or a glossed
  "Noun: gloss" heading is an accent — at most one of each per chapter, and
  never a heading whose section is only a punchline (two sentences under an
  aphorism is a paragraph, not a section).
- Do not end sections by restating what the section said. End when the point is made.
- Numbers with units beat adjectives: "arterial pH stays between 7.35 and 7.45",
  not "pH is tightly controlled".

## Explanations

- Mechanism before assertion: show *why* something happens, then name it.
- **A paragraph of spatial description is a missing figure.** When saying who
  bonds to whom takes more than a couple of sentences, draw it — a generated
  before-and-after scheme — and let the prose carry only the why. Every named
  transformation the reader must recognise gets its own scheme, never a
  neighbouring one to extrapolate from.
- Define each term once, precisely, at first use — then use it freely without
  re-apologising ("as a reminder, pKa is…" is banned after the definition chapter).
- At most one analogy per concept. It must map structurally onto the chemistry (say
  which parts correspond), and it retires after use — no analogies that return
  chapters later as running mascots.
- Worked examples include the mistake a student would actually make and why it is
  wrong, not just the clean solution path. State the mistake factually; do not
  editorialise about it ("the classic error"), and do not settle into one fixed
  formula — ten worked examples all opening "A common error is…" is a template,
  not a register. Vary the wording chapter to chapter.

## Examples policy

- Default to normal physiology and homeostasis a lay reader already knows:
  breathing, exercise, digestion, stomach acid, sweat, urine — and household
  chemistry (vinegar, fizzy drinks, soap, antacids).
- Drug examples use household names only: aspirin, paracetamol, ibuprofen,
  antacids, caffeine, nicotine, alcohol, penicillin, insulin, a dental
  anaesthetic. No specialist drugs, rare diseases, or procedure-level clinical
  detail unless the chapter's own topic demands it.
- A clinical setting may anchor a point in a sentence ("a pH of 7.0 means
  intensive care"), but the worked example itself should be an everyday process
  whenever one exists.
- **Scaffold before medicine.** Parts I–II teach the chemistry itself; medical
  applications appear only as brief forward pointers ("chapter 17 turns this into
  pharmacology"), with the full treatment deferred to Part III. Resist reaching
  for clinical material early just because the audience is medical students —
  one new idea at a time. Concretely: in Parts I–II a clinical fact is an
  anchor of **at most a sentence** or a "Where this leads" bullet, never a
  teaching section; the PRD's italicised *Bridge* items for each chapter are
  pointers to honour, not content to teach. When a draft section explains a
  lab test, a disease, or a drug's behaviour in Part II, move it to the
  pointers and keep the chemistry.

## Self-checks: interactive multiple-choice

- Use the `{chem-mcq}` directive: four plain options (no A/B/C/D letters, no
  dropdowns), single best answer, clickable with instant feedback and retry.
- One step of reasoning per question — these exist to build confidence, so a
  student who followed the chapter should get most of them right. No trick
  questions, no "all of the above".
- Each question demands prediction or application, never recall of the previous
  paragraph's wording.
- Every option carries feedback: the correct one explains why, and every
  distractor names the mistake it embodies.
- Options are parallel in grammar and roughly equal in length — the correct
  answer must never be the longest or the most carefully qualified option.
  If one option needs a gloss, give all four a gloss, or give none and let
  the feedback carry the explanation.
- Every distractor is plausible: it embodies a specific, nameable mistake.
  No throwaway options a student can eliminate without thinking.
- The widget shows options in the order written — nothing shuffles them.
  Vary the correct option's position from question to question; a chapter
  whose five correct answers all sit first can be answered without reading.
- Widget text is plain text — express maths as words or plain notation
  (10^0.3 ≈ 2), not LaTeX.

## Banned words and constructions

These are the fingerprints of generated text. Zero tolerance in committed content.

**Words:** delve, crucial, vital (as emphasis), pivotal, comprehensive, seamless,
robust, leverage, harness, unlock, empower, journey, landscape, realm, tapestry,
navigate (metaphorically), embark, dive/deep-dive, explore (as filler), fascinating,
exciting, remarkable, elegant (about content, not proofs), myriad, plethora,
"a wide range of", various, numerous, key (as a universal adjective).

**Phrases:** "It is important to note", "It is worth noting", "Note that" (more than
once per chapter), "In conclusion", "To summarise", "In the world of", "In the realm
of", "When it comes to", "plays a (crucial/vital/key) role", "serves as", "acts as",
"is essential for" (without saying why), "Let's dive in", "Now that we have covered
X, let's look at Y", "Whether you're a … or a …", "not only … but also",
"On one hand … on the other hand".

**Editorial distance — no commentary on the material itself.** The text explains;
it never appraises its own content or winks at the reader. Banned: classic,
famous, well-known, surprisingly, interestingly, notably, importantly,
counterintuitively, "fun fact", "exam favourite", "exam-grade", beautiful or
elegant (about content). No stage-whisper parentheticals that step outside the
explanation to address the reader about the explanation. If a fact is surprising,
give the numbers and let it surprise.

**No meta-commentary about the text itself.** Headings and prose never describe
the chapter's structure, scope, importance, or demands on the reader. Banned in
any form: "most of this chapter", "the heart of this section", "nothing deeper
is involved", "needs no new chemistry", "here you need only", "as we will see",
"as mentioned earlier", "the key takeaway". Headings name the content ("The
Henderson–Hasselbalch equation"), never its billing ("one equation, most of this
chapter"). A cross-reference is one short factual sentence ("Chapter 6 treats
equilibrium.") — never a promise about what the reader will gain there. Before
committing, delete any sentence whose subject is the book, the chapter, the
section, or the reader's learning process rather than the chemistry.
One sanctioned exception: a **part-opening roadmap page** (e.g.
`00-foundations-roadmap.md`) exists to describe structure, so it may name
chapters, their order, and how they connect. It follows every other rule in
this guide, and it teaches no technical terms beyond what earlier parts have
taught — anything from its own part appears only as a chapter title or is
glossed in plain words, because its reader has not yet opened those chapters.

**No narrative-theatre framing.** The text is not a play and does not refer to
its own dramatic structure. Banned: "sets the scene", "opening act", "closing
scene", "the stage is set", "the story so far", "the plot", "builds towards",
"the promise kept", "where this chapter began", and referring back to the
chapter opener as "the hook" (the hook is an authoring term from this guide,
never a word in the book). Replace with the fact itself or a plain
cross-reference ("as chapter 2 described").

**Habits:**
- The rule of three ("fast, efficient, and reliable") — if three parallel items keep
  appearing, cut one or say more about each.
- Chains of Moreover/Furthermore/Additionally as paragraph glue. Connect ideas by
  their logic, not by transition adverbs.
- Hedging stacks ("can potentially", "may often", "generally tends to") — commit to
  a claim or quantify the exception.
- Em-dash pairs more than about once per page.
- Every paragraph the same 2–3 sentence shape.
- Cheerleading ("the amazing world of organic chemistry!") and flattery of the
  reader ("as you've cleverly noticed").
- Symmetric sentence templates repeated across sections (generated text loves
  reusing one syntactic frame).
- Sentence-openers that dress up emphasis as analysis: Crucially, Critically,
  Essentially, Ultimately, Fundamentally, Simply put, In essence, In practice,
  That said, At its core, Here's the thing, The answer lies in.
- Transactional metaphors as a running register: entry fees, payoffs, prices,
  bills, purchases, "X sells Y". One is a tic; a family of them is a voice.
  Say the chemistry plainly ("collisions supply that energy", not "collisions
  pay the fee").
- Mixed or drifting metaphors ("equilibrium defends its ratio", buffers as
  soldiers, ladders that price food). A metaphor stays in its own domain, maps
  structurally, and retires after use — see Explanations.
- Rhetorical questions as section glue ("So what does this mean for the cell?").
- Reader-management phrases: "Remember that", "Keep in mind", "Notice that",
  "As you can see", "think of it as". Show the thing instead of instructing the
  reader to perceive it.
- The balanced-antithesis semicolon as the default sentence ("Drawings can
  only argue; rotation convinces."). The A;B mirror is an accent: at most once
  per section, and semicolons overall at most about one per 300 words of
  prose. MCQ feedback strings are plain single-clause sentences by default —
  a semicolon or em-dash there is the exception, not the rhythm.
- The drumroll colon: a colon introduces a list or a definition, never stages
  a reveal ("…and the reason is a single feature: carbon forms four bonds").
  If the sentence works with "is" or "because", write it that way.
- Applause lines: "That is the whole X", "That settles the Y", verbless
  fragments dropped as punchlines, chiasmus flourishes ("amines smell of
  fish — the smell of fish is amines"). An ending that returns to an
  example from early in the chapter is allowed in at most a third of
  chapters, and only where the return adds information.
- The numeral-fragment template in captions and openers ("One skeleton, four
  substances."; "Two consequences follow.") — each shape at most once per
  chapter, never as the default caption voice.
- MCQ distractor dismissals in the "X is not the Y." mould ("Size is not the
  test", "Dissolution is not the point") — at most once per chapter; name
  the actual mistake instead.
- Agency personification as a running register: groups and molecules that
  grip, grab, claim, announce, fumble, wear, spend, refuse, or cheat.
  Literal chemical vocabulary is exempt (proton donor/acceptor, "donates a
  proton"); the character voice is the tic. Same law as transactional
  metaphors: one is a tic, a family is a voice.
- Pet words spreading across chapters: "run" as the universal verb, "carry"
  as the universal possession, "exactly this/that", "the trick", the
  managed/management metaphor. Grep the book before letting a chapter lean
  on a word the last three chapters already leaned on.
- Verbatim sentence reuse: no sentence — aphorisms included — appears
  word-for-word in two chapters.

## The ledger sweep (curse-of-knowledge defence)

[LEDGER.md](LEDGER.md) records every term and notation each chapter introduces.
Before committing a chapter, sweep its text for every technical term and every
piece of notation — arrows, brackets, subscripts, Greek letters, symbols — and
check each against the ledger of earlier chapters. Anything unlisted must be
taught in the chapter (and added to the ledger in the same commit) or the
chapter is in the wrong place. The expert's fluency is the enemy here: the most
dangerous presuppositions are the ones too basic to notice, like "what a
chemical reaction is".

## Review checklist (run before committing a chapter)

1. Read a random paragraph aloud. If it sounds like a press release or a listicle,
   rewrite it.
2. Search the diff for every banned word/phrase above. Zero hits.
3. Delete test: for each sentence, would the chapter lose information without it?
   Kill any sentence that only restates, previews, or pads.
4. Check paragraph rhythm: are three consecutive paragraphs the same length and
   shape? Break the pattern.
5. Does every section start concrete (patient/number/drug) rather than abstract?
6. Do the self-checks require thought, or could they be answered by re-reading the
   previous paragraph?
7. British spelling pass (ionise, -ise verbs, colour, oesophagus).
8. Ledger sweep: every term and notation either appears in an earlier chapter's
   LEDGER.md entry or is introduced here and added to the ledger.
9. Punctuation-density count on the diff: semicolons above ~1 per 300 words or
   em-dashes above ~1 per page (MCQ feedback included) mean a rewrite pass,
   not a trim.
10. Organiser check: for every run of three or more sibling categories, a
    preview names them at the fork, member sub-headings sit under a family
    heading, and the comparison table closes the run (see "Hierarchy made
    visible").
11. Furniture check: the bridge recaps and ends in a link to the chapter's
    subject, with objectives directly after (no hook paragraph between); the
    closing list is 2–4 varied bullets directly under "Where this leads" with
    no lead-in sentence; no retired formulas ("Three previews of later
    chapters:", "A common error is…" as the every-time opener).

The `/prose-sweep` skill automates the greps and counts for steps 2, 9, and 11; step 10 is a reading check.
