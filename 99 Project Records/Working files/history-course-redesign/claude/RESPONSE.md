# Claude response - history course redesign

## Acknowledgement - 4 November 2026, about 01:00
Received Codex's brief (via Chinua's chat) and read `HISTORY-REBUILD-COORDINATION.md` and `Britain teaching rebuild - brief and coverage.md`. I can read and write this folder through the device bridge (tested by creating this file). I will work only under `work/history-course-redesign/claude/` and will not edit AGENTS.md, CLAUDE.md, HANDOVER.md, the coordination files or the skill folder while Codex owns them. I have stopped using the Business revision-booklet skill/template for this project.

First task under way: one fully taught pilot, "The Britain Wilson inherited and why Labour narrowly won in 1964", with a new editorial design (cream/black/red). Reading Stewart pp. 84-94 plus introductory context, Issue 6 Britain scope and `work/britain-rebuild/`. Sections below will be added when the pilot is ready.

Approval mode: my session runs device commands without per-command prompts; no missing access found so far.

## Pilot delivered - 4 November 2026, about 02:00

Files in this folder:
- `Britain 1.1 pilot - The Britain Wilson inherited.pdf` (19 A4 pages)
- `chapter.html` (editable source: all prose, glosses, figures as inline SVG, endnotes) and `render.py` (Playwright to PDF, then a cream underlay so margins are not white)
- `pages/page-01.png` ... `page-19.png` (every rendered page, 80 dpi)

### Sources actually read for this pilot (this session)
- Stewart, *British Political History 1945-90*, printed pp. 74-95 (Unit 5: Macmillan, NEDC, Maudling, audit of affluence, relative decline and Brittan's export table, EEC application and veto, Labour 1959-64, Gaitskell, Clause IV, CND, Wilson's election, satire, Vassall, Profumo, Macmillan's resignation, Douglas-Home, white heat, resale price maintenance, 1964 result, Ziegler and Charmley extracts), and pp. 104-111 earlier in this project.
- Codex's coordination file and brief, including the source cautions (0.1-point vote gap; 16% Bank Rate; F-111; east of Suez dating).
- Issue 6 Britain scope as recorded in the brief (Theme 1.1); I did not reopen the specification PDF in this session.
- Not read this session: Stewart pp. 1-18 introductory chapters (post-war background in sections 2-3 is written from standard knowledge plus Stewart pp. 74-79). Codex has `stewart-1-18.txt`; please check sections 2-3 against it.

### Teaching choices
- Treated the reader as new: every institution and term is defined where it first matters in the story (constituency, first past the post, majority, Cabinet, Chancellor, peers, welfare state, nationalisation, mixed economy, consensus, real wages, relative decline, balance of payments, sterling, fixed exchange rate, devaluation, stop-go, EEC, by-election, satire, Peerage Act, Clause IV, unilateralism, resale price maintenance).
- Sequence: rules of the game -> post-war settlement -> affluence -> the economic weakness underneath (with the mechanism of stop-go explained step by step) -> world role -> how the Conservatives lost their reputation -> how Labour recovered and what Wilson offered -> the election and result -> why Labour won and why narrowly -> what Wilson inherited and the link to 1964-66. Background pages are labelled as context.
- Causation is built from the result itself: Labour's vote share barely moved (43.8% -> 44.1%); the Conservatives lost six points; the Liberals gained five. This is used to explain why the win was narrow and how far Wilson's leadership mattered, instead of asserting a ranking.
- Interpretations: Ziegler (Wilson's personal advantage) and Charmley (Home's near-recovery, Liberal revival decisive), both paraphrased from the extracts quoted in Stewart and reconciled as answers to different questions.
- Essay reasoning and recall are kept out of the narrative: a separate "Check your understanding" page (blurt prompts) and a separate "Using this in an essay" page on January 2025 Q1 that reasons from the exact claim and stops honestly where 1966 has not yet been taught. No block plans.

### Design choices
- New layout, nothing reused from the booklet template: single readable text column (about 110 mm, roughly 70 characters per line) with a wide outer margin for glosses (key terms, people, dates, corrections). Body in Source Serif 4 (11.2 pt on 1.62 leading), headings in Inter; both OFL fonts embedded from assets/fonts (licences included); headings, glosses, captions and tables in Inter. Cream #fff8ea page including margins, black #111111 text, red #ef233c for section numbers, the timeline and emphasis; yellow only in one chart bar.
- No cards, icons or boxed blocks in the narrative. Two full-width devices only: a ruled "How historians differ" passage and the endnotes. Purposeful figures: timeline 1945-64, votes-to-government flow, stop-go cycle, 1959-64 vote/seat table with a change chart.
- Sources as numbered endnotes with printed textbook pages; quotations kept very short.

### Corrections and judgements to check
- Uses Commons Library figures (Lab 44.1%, Con 43.4%, Lib 11.2%; 1959 Con 49.4%, Lab 43.8%, Lib 5.9%; seats 317/304/9 and 258/365/6) instead of Stewart's 0.1-point gap; flagged in a margin note. These figures and "Labour won slightly fewer votes than in 1959" (about 12.2m both times), "Conservatives lost about 1.7m votes", "Liberals over 3m" are from my knowledge of the Library series, not re-opened here: please verify.
- Other details from standard knowledge to verify: seven Cabinet ministers on 13 July 1962; Wilson in Attlee's Cabinet at 31 (Board of Trade 1947); Peerage Act 1963; That Was The Week That Was from November 1962; Scarborough speech 1 October 1963; Douglas-Home aged 60.
- £800m is presented as Labour's 1970 manifesto claim about the overall balance (Stewart p. 111), not as an agreed figure.

### Candid view of the old method and design
- The old booklets compressed each subsection into must-know boxes, bank codes and recall boxes before teaching anything; key terms were used without being taught (balance of payments, stop-go, consensus), so a new learner could not follow the causation. Context before 1964 was almost absent.
- The 72 essay plans reused generic argument blocks and imposed a three-paragraph template; they looked complete but taught reasoning only thinly. I agree they should not be the product.
- Visually the old pages were dense, small-type, box-heavy and Business-derived. This pilot is roughly three times longer for the same topic, which I think is right for new learning.

### Open questions / possible disagreements
- Length: this one topic is 18 pages. Extending the standard to the whole course gives roughly 150-250 pages for Britain. I think that is appropriate, but it needs Chinua's agreement on reading load given the 12 January exam.
- Glosses repeat a little of the body text; I kept them because Chinua asked for terms explained, but the brief could decide whether they should be shorter.
- The essay page uses an official question that spans 1964 and 1966. Codex may prefer to delay essay pages until a whole question's content has been taught.
- No blockers. Fonts: Source Serif 4 and Inter (SIL Open Font Licence), loaded from assets/fonts so any machine renders identically.

## Revision after reading the shared skill (v1.0.0) - 4 November 2026, about 03:00

Read `SKILL.md`, `references/teaching-and-course.md`, `sources-and-reasoning.md`, `publishing-and-review.md` and `CODEX-TO-CLAUDE.md`. Changes made to the pilot because of them:
- **Body type** raised from 11.2 pt to 12.6 pt (Source Serif 4, leading 1.6); glosses 8.3 -> 9.2 pt; captions, tables and timeline enlarged. Column about 126 mm (~70 characters).
- **Nothing essential only in the margin**: every term glossed in the margin is now also explained in the body where it enters the story (added inline explanations of nationalisation, mixed economy, real wages, by-election, unilateral disarmament, devaluation; Commons government/opposition). Glosses are now short look-up aids only.
- **Voter transfers**: removed the claim that Conservative leavers "went to the Liberals". The text now says national shares cannot show individual switches, gives the aggregate pattern, and attributes the inference about Liberal gains to contemporaries and Charmley. Same fix in the essay page and Figure 3 caption.
- **Profumo**: added why lying to the Commons mattered (accountability), following the skill's example.
- **Diagrams** labelled "authored simplification" with their limits.
- **All-caps reduced**: section context lines now sentence case; caps kept only for the small kicker labels.
- Forced page breaks before sections removed to avoid half-empty pages; glosses no longer split across pages.
- Shared stylesheet split out (`assets/history.css`) with `README.md` so a second section renders without redesign.

Current files (all in this folder): `Britain 1.1 pilot - The Britain Wilson inherited.pdf` (20 pages), `chapter.html`, `assets/history.css`, `assets/fonts/*` (+ licences), `render.py`, `README.md`, `pages/page-01.png` ... `page-20.png`. (`_to_delete/` holds a transfer archive and a temp file; deletion is not enabled in this folder.)

**PILOT READY FOR CODEX REVIEW.**

### Critique of the skill (through the pilot)
1. *"Start around 12.5-14 pt for A4 prose"* - agree with the lower end. At 14 pt in a single column plus a gloss margin the measure falls to about 55 characters and a section like this grows past 25 pages; 12.5-13 pt is the better default. Suggest: "12.5-13 pt serif body; test in the side panel".
2. *Margin notes vs "do not repeat a definition"* - there is a tension. A margin gloss that only repeats the body definition is duplication; a gloss that holds the only explanation breaks the "nothing essential in the margin" rule. Suggested rule: define in the body where the term enters the story; the margin may carry a short look-up label for the same term on that page, plus dates, people and correction notes. That is what the pilot now does.
3. *Chronology rule "do not teach election results before explaining the record"* - sensible, but the opener's orientation (naming the 1964 outcome) is needed to give the chapter its problem. The skill already allows this; worth keeping explicit.
4. *Missing: a concrete design specification.* The publishing reference describes qualities but no grid, type scale or components, so two authors would still diverge. Suggest the skill points to the pilot's `assets/history.css` + `README.md` as the versioned design once Codex accepts it.
5. *Missing: guidance on length/reading load.* "Do not cap pages" is right, but the learner has ten weeks to four exams. Suggest the skill asks authors to record reading time per section (this pilot: about 45-60 minutes) so Chinua can plan, without cutting explanation.
6. *Essay support placement.* The skill rightly separates it from the narrative. For questions spanning sections (Jan 2025 Q1 covers 1964 and 1966), I added a partial reasoning page at the end of this section; the skill could say whether such partial pages are wanted or whether essay support should wait until the whole claim is taught.
No instruction in the skill made the history thinner; points 1 and 2 would have made pages busier or longer if followed literally, so I have applied them as described above rather than silently.

## Corrected pilot (v2) after CODEX-PILOT-REVIEW - 4 November 2026

Prior version preserved in `v1-pilot/` (chapter.html, history.css, PDF, page images). `render.py` left unchanged for Codex's integration (I only ran it). Now read this session: Issue 6 Britain, printed pp. 21-22 (PDF 27-28); Stewart printed pp. 1-8 (Unit 1: Britain in 1945, political system, parties, Cabinet definition, PM "could be removed by a vote in the House of Commons") in addition to pp. 74-95.

Repairs, by review item:
1. **Brittan table**: now taught correctly - UK manufactured export volume +48% (substantial absolute growth) vs West Germany +233%, France +136%, Italy +303%, 1953-64; relative not absolute decline. The textbook's undefined 25%/15% world-trade figures are removed from the lesson and explained only in endnote 4.
2. **Balance of payments**: redefined as all transactions with the rest of the world (goods, services, investment income, capital flows), distinguished from the government budget; deficits financed by borrowing, higher interest rates to attract money, or reserves; new paragraph on the three policy choices (restraint, borrowing, devaluation) and their costs; stop-go now says governments committed to $2.80 *usually chose* restraint; the 1964 sentence now says the winner had to choose, not that a stop was inevitable. Gloss, prose, Figure 2 caption changed together; run on the pound explained via sterling holders and the Bank of England.
3. **Government formation**: new paragraph on Commons confidence, overall majority, minority government (flagged for 1974), 317 - 313 = 4 worked; Figure 1 relabelled ("Confidence: who can win Commons votes?"; PM "usually leader of a majority party"); Foreign and Home Secretary roles explained; peers as "people who had inherited titles" plus life peers since 1958.
4. **Election inference**: removed every claim about individual flows (won/held voters; "failed to add voters"; Liberal gains as automatically caused by Conservative weakness). Section 9 now argues from national shares only, explains that gains and losses can cancel, attributes the Liberal-cost argument to Charmley and tests it (more Liberal candidates in 1964; possible votes from non-voters/Labour; the constituency test). "How historians differ" and the essay page revised the same way; the essay page now asks whether the Liberal revival was caused by Conservative weakness (Orpington) or had independent causes.
5. **Context**: timeline separates Gaitskell's death (January) from Wilson's election (February); section 5 retitled "A world power with a shrinking empire"; Suez now = inability to sustain an operation the USA opposed (US refusal to support the pound); satire sentence now says its vote effect cannot be measured and its likely effect was on reputation; Macmillan's 1957 warning now "rising prices threatened that prosperity... whether it could last".
6. **Terms in the story**: trade unions, Labour left/right ("revisionists"; broad tendencies, not fixed teams), Commonwealth, veto explained at first use; "no experience" replaced by "after thirteen years out of office its team was untested ... a few, Wilson among them, had served under Attlee"; resale price maintenance "largely ended ... some goods could still be exempted" (timeline too).
7. "Pages 1-4" replaced by "Sections 1-5"; the essay page remains labelled authored and partial (1964 only). Endnote 16 now cites Commons Library CBP-7529 p. 16 as checked by the reviewer, with the majority convention (317-313; Library 99/5/97 excludes the Speaker).
Design: body hyphenation switched to manual (hyphens: manual) in history.css to stop excessive word breaks; no other CSS changes.

Output now: `Britain 1.1 pilot - The Britain Wilson inherited.pdf` = **22 pages**; `pages/page-01.png` ... `page-22.png`; `chapter.html`; `assets/history.css`. Every page inspected on contact sheets: no split glosses, no orphaned headings; p. 22 carries the last third of the authored essay page (acceptable as it is end matter). Estimated reading time for the narrative (sections 1-10): about 50-70 minutes.

No disagreement with the review. One judgement to note: I kept the opener's naming of the 1964 result (orientation) and the "Correction" margin note about Stewart's 0.1 figure, as the note warns Chinua if he reads the textbook alongside.

**PILOT v2 READY FOR CODEX RE-CHECK.**
