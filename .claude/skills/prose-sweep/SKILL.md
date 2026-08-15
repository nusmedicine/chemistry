---
name: prose-sweep
description: Audit book chapters for AI-style language tics and WRITING.md violations — banned words, punctuation density, template furniture, personification, echoes — and report or fix them. Use before committing any chapter, or when asked to sweep/review prose style.
---

# Prose sweep

Audit one chapter (argument: a path under `content/`), a diff, or the whole
book against WRITING.md. Read WRITING.md first — it is the law; this skill is
the procedure for enforcing it. Report findings with file:line quotes before
fixing anything; when fixing, one chapter per commit.

## 1. Banned-word grep (zero tolerance)

Grep the target for every entry in WRITING.md's "Banned words and
constructions". Case-insensitive. Zero hits required. Fast patterns:

- Words: `delve|crucial|pivotal|comprehensive|seamless|robust|leverage|harness|unlock|empower|journey|landscape|realm|tapestry|embark|deep.dive|fascinating|exciting|remarkable|myriad|plethora|a wide range`
- Phrases: `important to note|worth noting|In conclusion|To summarise|When it comes to|plays a .* role|serves as|acts as|not only|Let's dive`
- Editorial: `classic|famous|well-known|surprisingly|interestingly|notably|importantly|counterintuitively|fun fact`
- Meta/theatre: `this chapter|this section|this book|the story so far|sets the scene|the stage|takeaway` — then hand-check hits: "this chapter" is legal only in the bridge and "Where this leads" pointers.
- Emphasis-openers: `^(Crucially|Critically|Essentially|Ultimately|Fundamentally|Simply put|In essence|At its core)`

## 2. Punctuation density (the #1 AI fingerprint in this book's history)

Count per chapter body (prose + MCQ feedback):

- **Semicolons**: budget ≈ 1 per 300 words. Flag every balanced-antithesis
  pair (`clause A; clause B` where B mirrors or negates A) — allowed once per
  section at most.
- **Em-dashes** (`—`): budget ≈ 1 per page (~450 words), MCQ feedback included.
- **Drumroll colons**: mid-sentence colon staging a reveal rather than a list
  or definition. Rewrite with "is"/"because".

Word count: `(Get-Content file | Measure-Object -Word).Words` or `wc -w`.
Historic baseline that triggered the August 2026 sweep: 8–15 semicolons/1k
words, em-dashes at 5–10× budget, 53% of MCQ feedback strings semicolonised.

## 3. Furniture and template checks

- **Bridge**: opens the chapter inside a `{chem-bridge}` directive — kicker
  argument names the source ("chapter 3", "chapters 6 and 7"), body is 2–3
  sentences of plain text (no MyST markup): a recap of the previous chapter
  ending in a plain link that names this chapter's subject. Learning
  objectives follow directly — **no separate hook paragraph** (opening facts
  live inside sections). The prose never opens with "Chapter N" (the kicker
  carries the attribution).
- **Closing list**: heading is exactly `## Where this leads`, bullets 2–4,
  bold labels varied in shape (not all "X is Y"), **no lead-in sentence**.
  Retired verbatim: "Three previews of later chapters:".
- **Worked examples**: mistake stated factually, wording varied — "A common
  error is…" must not be the every-time opener.
- **MCQs**: five per chapter + one `{chem-progress}` under "Check your
  understanding". Feedback = plain single-clause sentences. "X is not the Y."
  dismissal at most once per chapter. Questions transfer (new numbers/
  molecule), never replay the worked example or an earlier chapter's MCQ.
  Options are parallel in grammar and roughly length-matched — the correct
  answer must not be the longest or most qualified option (glosses on all
  four or on none); every distractor embodies a specific, nameable mistake.
  Correct answers sit at varied positions across the chapter's questions
  (the widget renders authored order — all-first is answerable blind).
  Widget text is plain text: no `$...$` LaTeX in MCQ stems or options.
- **Headings**: plain nominal by default; at most one aphorism heading and
  one "Noun: gloss" heading per chapter; no section that is only a punchline.
- **Organisers (reading check, not a grep)**: list every run of three or
  more sibling categories in the chapter (kinds of force, reaction, link,
  case). Each run needs (1) a preview at the fork naming every member with
  one phrase and no data, (2) a family heading with a ### sub-heading per
  member, (3) the comparison table at the end of the run as the summary.
  A detailed table at the fork, or under the first member's heading, is a
  finding. See "Hierarchy made visible" in WRITING.md.

## 4. Voice sweeps (grep, then judge in context)

- **Agency personification** (running register, not single instances):
  `grip|grab|claim|announce|fumble|wear|spend|refuse|cheat|chase|itch|agenda|habit|job` applied to molecules/groups. Literal chemistry exempt: donor,
  acceptor, "donates/accepts a proton".
- **Pet words** (grep whole book, not just the chapter): `\brun[s]?\b`,
  `\bcarr(y|ies|ied)\b`, `exactly (this|that|these|why|what)`, `the trick`,
  `manag(ed|ement)`, `the same`. A word the last three chapters leaned on
  needs a different verb here.
- **Applause lines**: `the whole `, `That settles`, `Same \w+, same`,
  numeral-fragment captions (`^(One|Two|Three) [a-z]+,`), chiasmus.
- **Echoes**: does the ending re-land the opening hook? Allowed in ≤ 1/3 of
  chapters and only when the return adds information. Does any sentence
  appear verbatim in another chapter? (`Grep` the book for distinctive
  clauses before keeping an aphorism.)
- **Rule of three**: three-item parallel lists; keep only where all three
  earn their place, and never as the house rhythm.
- **Analogies**: map structurally, retire after use — grep the chapter for
  the analogy's nouns to catch mascot returns (the ch-12 "twin/glove" case).

## 5. Flow spot-checks (when sweeping a whole chapter)

- Bridge recaps what the previous chapter *actually* established (open the
  previous chapter's ending and check).
- Every term/notation used is in an earlier LEDGER.md entry or taught here
  and added to the ledger in the same commit — including MCQ stems and
  feedback (the historic leaks were in MCQs: "heavy atoms", "lipid",
  "substrate").
- Widgets referenced in prose are named in prose (a titration widget needs
  the word "titration" taught).
- Each stated learning objective is modelled (worked example) and tested
  (MCQ) at least once.

## 6. Reporting and fixing

Report findings grouped by section above, each with file:line and the quoted
sentence, ordered by severity. When asked to fix: rewrite in place, preserving
meaning and the book's plain-tutor voice — the fix for a tic is usually a
plainer sentence, not a fancier one. Re-run the counts after fixing. Full
`npm run build` before commit; commit message names the chapter.
