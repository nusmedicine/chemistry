# M5 review pass — findings (August 2026)

Working brief for the M5 read-through. Produced by a four-way read (Parts I,
II, III with the "Hierarchy made visible" lens; plus a whole-book vocabulary-
drift and forward-pointer audit), each flagged item then verified against
the text. Line numbers are as of commit 136fd01 and will drift as fixes land;
quoted text is the anchor. Delete this file, or fold what remains into
WRITING.md / LEDGER.md, when the pass is closed (as AUDIT.md and PART3.md
were).

Status key: `[ ]` open · `[x]` fixed (commit) · `[-]` won't fix (reason).

## A. Organiser failures (the new rule) — done, then REDONE after the user sampled the result: the first pass put the detailed table at the fork, which confused (a table of unfamiliar terms under "The hydrogen bond"); the rule was reshaped to preview-at-the-fork → member sub-headings (###, first use in the book) → comparison table at the end, and ch 2, 3, 11, 12, 14, 15, 16, 17 were restructured to it (August 2026; ch 10 left: the hydrogen drill covers it, the figure caption stays; ch 19 section map not added, a sequence rather than siblings; ch 14 glucose-ring heading kept as an application section)

1. `[x]` **Ch 11** — six oxygen groups walked (L36–40: hydroxyl, ether,
   aldehyde, ketone, carboxyl, ester) with no map; "The ten groups at a
   glance" table (L55–68) arrives after both walks. Nitrogen/S/P section
   (L42–53) names its four in a caption but never previews amine vs amide.
   *Fix shape:* move the ten-groups table (or a slim names-only version of
   it) to the head of "The oxygen groups", so it is the map; keep the full
   behaviour table where it is if the slim version is used.
2. `[x]` **Ch 17** — "half a dozen chemical moves" (L25) vs five in
   objective 2 (L12) vs four section headings vs seven table rows (L80–86);
   the moves table (L76) is a closing summary; decarboxylation (L65),
   hydration/isomerisation (L72) and transamination (L74) are buried under
   "Carbon bonds change beside carbonyls" though transamination is not a
   C–C move. *Fix shape:* one count everywhere; a names-only list of the
   seven at L25 (or move the table up); either a heading for the last three
   or a parent heading that honestly covers them.
3. `[x]` **Ch 16** — the four families are named (bridge, objectives) but
   never mapped with attributes until the closing table (L135–142); sugars
   get two sibling headings (L17, L38) while each other family gets one;
   glycation (L59) sits under "Chains of rings"; "Three lipid anatomies"
   (L63) then "The first… The second… The third" with members unnamed up
   front. *Fix shape:* families table with attributes at the top; heading
   parity; name the three lipid anatomies where the count is given.
4. `[x]` **Ch 12** — the three-isomer comparison table (L72–78) comes after
   all three have been walked; L18 only hints ("the loosest kind"). "Naming
   the two hands" (L80) and "One-handed biology" (L84) are chirality
   sub-topics at the same level as the three isomer kinds. *Fix shape:*
   move the table (or a names-only list) to the head of "Structural
   isomers"; demote or fold the two chirality sub-sections.
5. `[x]` **Ch 15** — "The links at a glance" table (L78–86) follows the walk
   (ester L25, peptide L38, phosphate L51); "The peptide bond" heading names
   a sub-case of the amide link, which the section actually teaches;
   "Phosphate's links" folds two siblings under one parent. *Fix shape:*
   list/table of the link families at L25; heading "The amide link and the
   peptide bond".
6. `[x]` **Ch 2** — nonpolar / polar / ionic (objective 4) walked L80–87
   with no organiser and no thresholds; "nonpolar" first appears last, by
   example (L87). Also four ## sections for what the bridge calls "two
   arrangements". *Fix shape:* three-row table (gap range → bond type →
   example) at L78; consider folding the two uneven-sharing sections.
7. `[x]` **Ch 3** — four shapes walked in one paragraph (L21) with the
   figure as the only map, after the walk; hydrogen bond / dispersion /
   water's charged-face attraction never set out as a family ("one of the
   van der Waals forces", L63, names a family whose members are never
   listed); "like dissolves like" cases before the rule. *Fix shape:* a
   shapes table (molecule / bonding pairs / lone pairs / shape / angle) at
   L19; a forces table (what forms it / rough strength / where it appears —
   objective 3's own columns) at L48.
8. `[x]` **Ch 8** — "The bicarbonate system" (L114) is one buffer, a
   sub-case, at the same heading level as "Buffers" (L94), while phosphate
   is a note inside "Buffers". Two sections open definition-first (L17,
   L34). *Fix shape:* demote to a sub-heading or retitle to make the
   hierarchy honest.
9. `[x]` **Ch 19** — "Switched on by the body" (L136–149) hosts penicillin's
   β-lactam on a one-line pivot (L142) though it is not switched on; the
   chapter's eight sections have no map and run in a different order from
   the bridge's four-stage journey (L4). *Fix shape:* split the covalent
   pair (omeprazole's second half + penicillin) into their own heading, or
   retitle; consider a one-line map of the sections after the objectives.
10. `[x]` **Ch 14** — heading "One reaction, three products" (L42) over a
    four-row table; "Glucose's ring is a hemiacetal" is a sub-case at
    sibling level; the section under L42 is only a table, with no sentence
    mapping it onto the next three sections. Bold lead-ins on every bullet
    at L18–22 (banned outside Where this leads).
11. `[x]` **Ch 7** — objective 3's pair (temperature, catalysts): temperature
    buried as the last paragraph of "The barrier" (L51), catalysts a
    sibling section (L53); catalyst ⊃ enzyme ∋ catalase never drawn (L57,
    L73).
12. `[x]` **Ch 9** — three ways to tell an oxidation (L36–40) walked without
    a map until "the same count in disguise" (L40). Borderline.
13. `[-]` **Ch 10** — "Six carbons three ways" figure (L71) presents benzene
    as a sibling of chain and ring (it is a ring sub-case) and omits branch;
    the carbon kinds and their hydrogen counts (end 3, corner 2, three-bond
    corner 1, ring corner 1, C=O 0) are met piecemeal and named together
    only at L92 after the walk. Borderline; the new drill partly answers it.
14. `[x]` **Ch 18** — the three applications (folding / pairing / membranes)
    are named differently in bridge (L4 "holding molecules on receptors")
    and objective 2 (L12 "hold proteins in membranes"). Borderline.
15. `[x]` **Ch 1** — bold lead-ins on the three-ways list (L59–63); "routes
    one and two" (L65) refers to an unnumbered bulleted list. Minor.

## B. Correctness and internal contradictions — done (commits 2505e6c…c341e87, one chapter per commit)

- `[x]` **Ch 5 L90, L95 and ch 8 L25** — "five orders below sodium": 140
  mmol/L ÷ 40 nmol/L ≈ 3.5 × 10⁶, about 6.5 orders; ch 5 L86 itself says
  "six powers of ten". Three places, one wrong number.
- `[x]` **Ch 5 L25–27** — "mass numbers on the periodic table" then chlorine
  35.5; ch 1 L21 defined mass number as an integer (protons + neutrons).
  Needs relative atomic mass, or a clause. L21 gives 24 vs 3 atoms beside a
  10× mass claim (the ratio is 180/18, not 24/3).
- `[x]` **Ch 3 L19 vs L21** — "Four pairs spread to the corners of a
  tetrahedron" then CO₂ (four bonding pairs) is linear, with no statement
  that a double bond counts as one direction. Also "pyramid" used both for
  the tetrahedron and as ammonia's shape name (L19, L21, caption L25).
- `[x]` **Ch 4 L72–77** — the chapter's only reversible-reaction example is
  CO₂ dissolving, which L23 and MCQ L121 classify as physical change; the
  equation "CO₂ + H₂O ⇌ dissolved CO₂" has water doing nothing and differs
  from ch 8 L119's H₂CO₃ form. Replace the example (or make it CO₂ + H₂O ⇌
  H₂CO₃ with a clause).
- `[x]` **Ch 14 L40** — "no other functional group reacts with plain water
  at all" contradicts the chapter's own table (hemiacetal, imine undone by
  water), ch 13 (carboxyl + water) and ch 15 (hydrolysis). Heading L42
  "three products" over four rows.
- `[x]` **Ch 17 L65** — "every CO₂ molecule you exhale left its parent this
  way" (a carboxyl two carbons from a C=O): pyruvate and α-ketoglutarate
  lose CO₂ from a carboxyl adjacent to the C=O; only isocitrate fits the
  β-keto picture. Soften to "next to or one carbon from a C=O".
- `[x]` **Ch 17 L47** — "for a reason the ester chapter set up… an ordinary
  ester is calmed by its bridging oxygen": there is no ester chapter and no
  earlier chapter taught the ester version; ch 11 L148–151 taught it for
  amides only. Teach it here in a clause or point at the amide version.
- `[x]` **Ch 17 L85** — table row "hydration and isomerisation | water
  across a C=C | addition chemistry": addition to C=C was never taught (ch
  14 taught addition to C=O). Reword the "reuses" cell.
- `[x]` **Ch 19 L140 vs L149** — omeprazole "bonds covalently" (L140), then
  penicillin is "the deliberate exception" to reversible binding (L149) —
  two exceptions, one called "the". Also L142 "on a different enzyme" when
  the pump was never called an enzyme.
- `[x]` **Ch 19 L123/L127 vs L134** — phase II is defined as conjugating
  "the phase I product", then paracetamol "shows both stages" though its
  glucuronide and sulfate form directly on the phenol with no phase I step.
- `[x]` **Ch 19 L23 caption** — "the link that decides their fate in amber"
  for four drugs; only penicillin's is delivered. Aspirin's ester never
  returns (L107 "active form" unexplained; ch 11 L83/L113 promised its
  hydrolysis); paracetamol's amide and omeprazole's sulfoxide play no role.
- `[x]` **Ch 19 numbers** — "between twenty and forty atoms" (L19; penicillin
  41, omeprazole 43); phenol pKa 9.5 (L31, L50) vs "about 10" (L39);
  stomach pH 2 (L82, L85 alt) vs pH 1.5 in ch 8 L25 and ch 13 L89/L135;
  paracetamol 151 g/mol (L73) vs "about 150" (ch 5 L151) — left as is, "about" covers it.
- `[x]` **Ch 9 L44/L53 vs ch 17 L18** — carbohydrate 17 kJ/g vs "a gram of
  glucose releases about 16 kJ" (both defensible; pick one and say why).
- `[x]` **Ch 7 L79 vs L84** — ATP used as a known object before its bolded
  introduction; ADP never introduced ("recharges ADP back to ATP", L84).
- `[x]` **Ch 7 L20 vs ch 4 L68** — "negative ΔG… releases energy and happens
  unaided" leaves ch 4's cold pack (unaided, absorbs heat) unresolved. One
  clause separating "releases heat" from "downhill".
- `[x]` **Ch 12 L61 vs L90/L93** — superposition text "three of the four
  groups lie together" vs three-point contact "at best two groups reach
  their sites". Both true (the widget's three-anchor fit flips the molecule
  through the plane of the three tips; a surface forbids the flip) but the
  reader is not told why they differ. One bridging clause.
- `[x]` **Ch 16 L140** — lipids row "glycerol + fatty acids | ester" omits
  cholesterol, the third anatomy L79 counted; "carbohydrates" (L139) appears
  nowhere else in the book.
- `[x]` **Ch 1 L25** — "hospitals label molecules for scans" attached to
  carbon-14 (research radiolabelling; scans use short-lived isotopes).
  Verify and reword.
- `[x]` **Ch 6 L32 vs L42–46** — brackets declared "concentration in mol/L",
  then used with mmol/L. Harmless for a ratio; one word fixes it.

## C. Vocabulary drift — done (lone pair, sulfur, dissociated=ionised, reversible, H⁺=proton, alcohol, alkaline, carbon oxidation ladder, carrier, channel, conjugation, notation; hydrate/hydration and glycosidic bond/link left as they are)

- `[x]` **lone pair vs spare pair** — ch 3, 14 (body), 18 say "lone pair";
  ch 11, 13, 17, 19 and ch 14's MCQ say "spare pair". Never equated. Decide:
  keep "lone pair" (taught, ch 3) and replace, or equate once in ch 11.
- `[x]` **sulphur vs sulfur** — ch 1 L38, ch 2 L65/L72 vs sulfur everywhere
  from ch 11 on. Standardise on sulfur (IUPAC; SG medical usage).
- `[x]` **dissociated (ch 8) vs ionised (ch 13, 19) vs charged** — never
  bridged; ch 3 L90 promises "the ionisation of chapter 8" and ch 8 barely
  uses the word. One sentence in ch 13 equating them; consider the ch 3
  pointer's wording.
- `[x]` **two-way (ch 4) vs reversible (ch 6 on)** — ch 4 never says
  "reversible" though the ledger credits it. Introduce the word in ch 4.
- `[x]` **hydrogen ion vs proton** — H⁺ = a bare proton never stated (ch 5,
  8). One clause in ch 8 L36.
- `[x]` **alcohol as a class** — used in ch 11 L40, ch 14, ch 15, ch 17
  without ever being defined (only the drink sense, ch 11 L18). Define at
  ch 11 L40.
- `[x]` **alkali / alkaline / alkalinise** — ch 8 L92/L98, ch 13 L63, ch 19
  L95: never defined. Define at ch 8.
- `[x]` **"the ester chapter"** (ch 17 L47) — no referent.
- `[x]` **carbon ladder / carbon oxidation ladder** (ch 9 vs 17, 19);
  **carrier** broadened from electron carrier (ch 9) to ATP/acetyl-CoA (ch
  17) without comment; **channel** (ch 13 amino acids) vs ch 18's
  ions-only definition vs ch 19 "transport proteins"; **hydrate** (ch 14,
  C=O) vs **hydration** (ch 17, C=C); **conjugate pair** vs **conjugation**
  (ch 8 vs 19, unrelated senses, unflagged); **carboxylate** once,
  undefined (ch 18 L91); **amino group** vs amine (ch 17 L74); **hydrogen-
  bond donor/acceptor** (ch 18 L45) undefined; **glycosidic bond/link**.
- `[x]` **Chapter/part numbers in body prose** (against WRITING.md): ch 3
  L69 "as chapter 2 showed", ch 10 L108 "Part III returns", ch 11 L51 "Part
  III uses", ch 12 L47 "chapter 10 worked example".
- `[x]` **Notation** — p*K*a set as plain "pKa" in prose at ch 13 L4, all of
  ch 18, ch 19 L12 (MCQ stems are plain by rule and stay); **Kd** plain
  bold vs $K_\mathrm{a}$ math (ch 18); one-way arrows for buffer equilibria
  at ch 8 L98; kJ bolded as new in ch 9 L44 after ch 7 L47 introduced
  kJ/mol (move the joule sentence to ch 7 or drop the bold).

## D. Ledger mismatches — done (text glossed or ledger corrected, three commits: Parts I, II, III)

- `[x]` Ch 1: "10²¹-style powers of ten" credited but absent (first is ch 2
  L26 "10¹⁸", explained ch 5 L50); "chloride" as an ion name never defined
  (ch 1 L65, ch 2 L38); "group/column" (only "column").
- `[x]` Ch 2: "ΔEN" never written; "lattice" used, not defined.
- `[x]` Ch 3: "micelle" defined only in a caption; "hydrophobic" glossed via
  the effect ("water-fearing" attaches to the wrong noun, L75).
- `[x]` Ch 4: "reversible reaction" (says two-way).
- `[x]` Ch 5: "scientific notation refresher" covers bare powers only, not
  the 6.022 × 10²³ form.
- `[x]` Ch 7: "the shared intermediate" — word absent; ADP never introduced.
- `[x]` Ch 10: "condensed formula" only in alt text; "molecular formula" used
  (L56, L81) but defined only by use in ch 12 L18.
- `[x]` Ch 11: "amino acid" (L96) is the book's only definition and is in
  no ledger entry; "protein" never ledgered (closest definition ch 15 L49);
  "backbone" used (L53, L68) before ch 16 teaches it (also ch 15 L76).
- `[x]` Ch 12: COO⁻ / NH₃⁺ (L86, L89) a chapter before ch 13's notation
  (also ch 9 L56 "acetate (CH₃COO⁻)"); "receptor" as a working concept in
  body (L93) before ch 18; "ribosomes" (L82) never defined; "superimpose"
  used without a defining phrase.
- `[x]` Ch 14: "lactase" recorded as named in one anchor sentence but the
  enzyme is unnamed (L69); C1/C5 numbering rule not actually glossed (L81).
- `[x]` Ch 15: "phosphoanhydride" never appears (only "anhydride"); "methyl
  group" (L89) never defined; "haemoglobin" used (L49) though never
  introduced in body text.
- `[x]` Ch 16: galactose, fructose, steroid hormones, bile salts named, not
  ledgered; "bases" (L122) collides with ch 8's sense unmarked;
  "phosphodiester" in a caption (L128) before its definition (L131).
- `[x]` Ch 17: "phosphoryl transfer" (L12, L81) never defined (sections say
  "phosphate"); "R–C=O" (L43) R notation never taught; "phosphorylation"
  (L143); "central metabolism"; figure alt "ten small steps" vs prose
  "about thirty" (L21 vs L11/L18).
- `[x]` Ch 18: "hydrophobic core" recorded but chapter says "dry core";
  occupancy formula (L84) first appears inside a worked example; "mass
  action", "potency" (L103–104) undefined; the ch 8 see-saw returns twice
  (L72, L91) against the retire-after-use rule.
- `[x]` Ch 19: "esterase" named not defined; "proton pump" never named;
  "sulfoxide", "pyridine" (L22 alt, L33 table), "phenol" (L31 table before
  L39 definition), "activated donor" (L123, L127), "plasma", "tight
  junctions", "villi" undefined.

## E. Forward pointers — done (ch 18→19 and ch 6 pointers retargeted outside the book; ch 1, 4, 10, 11, 13, 16, 17 reworded to what the target delivers; Tamiflu named in ch 19; lactose reaches ch 16; formulation salts (ch 13) left as a pointer outside the book)

- `[x]` **Ch 18 L103–104 → ch 19**: dose–response as occupancy and
  competition for a ligand's site are promised "as chapter 19 shows"; ch 19
  defers both to later courses (L159). Either ch 19 delivers a paragraph or
  ch 18's bullets point outside the book.
- `[x]` **Ch 6 L63** haemoglobin O₂ at different balance points — no later
  chapter revisits O₂ binding.
- `[x]` **Ch 13 L95** formulation (hydrochloride salts, enteric coating) —
  never mentioned again.
- `[x]` **Ch 10 L108, L113** chains → membranes / chain packing → membranes
  and cholesterol — ch 16 never connects phospholipids to a bilayer (only
  L72 "amphipathic shape met with soap"); membranes appear in ch 18 alone.
- `[x]` **Ch 11 L83, L113** aspirin's ester "split by the liver" — ch 19
  never shows it (and places esterases in gut wall and blood, L138).
- `[x]` **Ch 15 L118** "medicines designed as esters" — ch 19 L138 names no
  medicine.
- `[x]` **Ch 17 L114** enzyme recognition "is chapter 18's subject" — ch 18
  gives one generic sentence (L79), no enzyme–substrate example.
- `[x]` Weak: ch 1 L80–81 (electrolytes across membranes; "Part II assembles
  the six" — assembly is ch 16, Part III); ch 2 L65 (phosphorus "more
  flexible" never explained); ch 16 L146 "rings opened" absent from ch 17;
  ch 14 L103 lactose absent from ch 16; ch 13 L94 "pharmacokinetics" label
  misfires (ch 19 defers the word); ch 4 L84 "Part III's centrepiece"
  overstates ch 17's stepwise-burn section.

## F. Sentence reuse and echoes — done (ch 8, 17 varied; the ch 12/18/19 three-point-contact family and the start-and-finish family are deliberate callbacks, each worded differently)

- `[x]` Near-verbatim: ch 7 L73 "Which ones run, and how fast, is decided by
  which enzymes are present and active" ↔ ch 17 L90; ch 8 L92 / ch 13 L87 /
  ch 17 L37 "charged molecules cannot cross the … oily interior"; ch 5 L95 ↔
  ch 8 L25 "40 nanomol/L, five orders below sodium"; ch 7 L132 ↔ ch 17 L133
  "Enzymes change speed, never…". Vary or make one an explicit callback.

## G. Chapter 19 length — the restating paragraph is cut; the body-water example stays (it cashes ch 5's Doses pointer); L26 now defines phenol/pyridine/sulfoxide so it earns its place; L149 rewritten (both covalent exceptions)

Verdict: mostly earning its place (charge, logP, partition rule and its
failure, trapping both ways, paracetamol overdose each teach one idea with
a number). Compressible: `[ ]` the body-water worked example (L72–78, off-
objective, deferred by L157); `[ ]` L91 restating paragraph; `[ ]` L149
closing sentence (also contradicts L140); `[ ]` L26 restating the table that
follows; `[ ]` L68 restating the figure band. Roughly 150–250 words.

## H. Abstract section openers — OPEN (left for a judgement pass; ch 12 L18 fixed by the restructure)

Ch 1 L17; ch 3 L19, L67; ch 5 L23; ch 6 L22, L49 (rule asserted before
mechanism); ch 7 L16; ch 8 L17, L34; ch 12 L18, L80; ch 14 L18, L30; ch 15
L53, L98; ch 16 L63; ch 18 L72, L91; ch 19 L138, L153. Ch 7 L32–51 alternates
two anchor examples (sugar bowl / gas hob) three times.

## Order of work (followed August 2026; sections A–G closed, H open)

1. Section B (correctness), one chapter per commit — no design decisions.
2. Section A (organisers), each with the fix shape above; where a table is
   new (ch 2, 3, 16, 17) show the drafted table before committing.
3. Sections C + D together (vocabulary decisions first, then ledger sweep).
4. Section E (pointers): decide per item whether ch 19/16/18 deliver or the
   pointer is retargeted outside the book.
5. Sections F, G, H as a final polish.
