# Independent format review: Russia 06–09

Reviewed 7 November 2026 by the 02–05 editor, independently of the 06–09 editor. This is a bounded presentation, semantic-organisation and text-retention review. It is not a fresh historical fact audit or a claim about learner mastery, and it does not extend availability to chapters 10–13.

## Scope and evidence

Read `format_06_09.py` and `06-09-EDITORIAL-NOTES.md`; compared the resulting organisation against the original wording and section structure. Independently checked all eight staged HTML files against the preserved originals using `cross_verify_06_09.py`, without executing the author's formatting maps. Results are in `06-09-independent-retention-verification.json`.

All eight files passed: complete original text after removing only marked added lead labels; individual paragraph text and order; all headings and hyperlinks; glosses, tables and footnote markers. The 16 complete model introductions/conclusions remain paragraphs outside lists. Original paragraph counts: 06 reading 42 / companion 48; 07 reading 37 / companion 45; 08 reading 39 / companion 43; 09 reading 29 / companion 38.

Viewed every initial rendered page at full original image detail through `view_image(detail='original')`, not solely through contact sheets. Exact initial page ranges:

| Rendered folder | Full-size pages viewed | Contact sheets viewed |
|---|---:|---|
| `rendered/06-reading` | 1–14 | 01–02 |
| `rendered/06-companion` | 1–14 | 01–02 |
| `rendered/07-reading` | 1–14 | 01–02 |
| `rendered/07-companion` | 1–13 | 01–02 |
| `rendered/08-reading` | 1–13 | 01–02 |
| `rendered/08-companion` | 1–13 | 01–02 |
| `rendered/09-reading` | 1–13 | 01–02 |
| `rendered/09-companion` | 1–12 | 01 |

Total: **106 initial full-size PDF pages**, plus all 15 contact sheets. A truncated attempt to display 09 reading 1–7 was not counted; these pages were subsequently displayed successfully in smaller batches. Apparent glyph/header disappearance at default image detail was not treated as a document defect. Original-detail pages show the text and markers correctly.

## Semantic organisation

- **06:** new points distinguish industrial resources/workforce, mobilisation/coercion, gains/costs, wartime experience/losses and postwar recovery. Inherited problems, planning institutions, agricultural chronology and final judgement remain connected prose. The return from industrial policy to the earlier collectivisation chronology is explicit. Qualifications about output and human cost remain attached to the relevant claims.
- **07:** the leader sequence, inherited consumer/agricultural problems, reform explanation and distinction between policy gains and systemic limits remain prose. Selected points separate concrete achievements and later policy mechanisms; existing explanations of slowdown and perestroika laws receive consistent list treatment. This avoids turning the whole chapter into a fact list.
- **08:** the chapter's thematic organisation remains clear, including the dates when it returns to religion. Points distinguish newspapers/news selection, communication media, later leader cults and Gorbachev's changes. The narrative of religious policy and judgements about propaganda's reach remain prose. Existing Stalin-cult methods already suit the list form.
- **09:** the institutional and chronological narrative remains prose. Limited new points distinguish elite/mass terror and release/legal change from continuing surveillance. Existing lists already organise liberalisation and its limits, dissident groups and Andropov's methods; extensive new bullets would duplicate that structure. The final change/continuity synthesis remains prose.
- **Companions:** the added decision/criterion bullets identify separate analytical steps. Developed evidence lists preserve their explanations and question links. Complete model introductions and conclusions, evaluations, arrangement guidance and source-method content remain prose. The formatting does not substitute evidence fragments for reasoning.

No clipping, overlap, unreadable text, missing content or semantically misleading grouping was found in the reviewed pages.

## Concrete layout findings sent to the publisher

Page references below are to the **initial renders** and may change after repair. The reviewer did not edit another editor's HTML.

| File and page | Finding | Local remedy |
|---|---|---|
| 06 reading p7 | Heading date `1929–33` breaks before `33`, leaving the end year alone on the second line. | Keep the date range together with a no-break span. |
| 07 companion p8–9 | Page 8 contains only four lines continuing the second alternative-route bullet; the next question is forced to p9. This is an avoidable almost-empty page. | Remove only the second question's forced page break; retain its red section rule and spacing. |
| 08 companion p5–6 | A short Brezhnev explanation splits, leaving only `supervision rather than campaigns.` at the top of p6. | Keep that short explanation paragraph together locally. |
| 08 companion p12–13 | The independent task spills just its final three lines onto p13. | Use the existing standard `.wide` width for this final task section at unchanged body type size; test that the complete task fits on p12. |
| 09 reading p3 | Heading date `1938–53` breaks before `53`, leaving the end year alone. | Keep the date range together with a no-break span. |
| 09 companion p7–8 | Page 7 holds only the two short alternative-route bullets and their heading; a forced page break moves the second question to p8. | Remove only the second question's forced break while preserving its visible red boundary. |

These are local layout repairs, not reasons to change the text or redesign the course. Natural source-note spill pages in 07 and 09 are acceptable: their preceding pages are full, and shrinking type or reflowing teaching merely to remove a notes page is unwarranted. Whole interpretation boxes and short points sometimes leave modest bottom whitespace; their intact explanations justify it.

## Disposition

The format choices and text retention pass this bounded review. The six local findings above were reported to the publisher for repair and rerender. The initial 106-page inspection is complete. Any subsequent repair check must be recorded separately below with the exact revised page ranges inspected; the initial inspection alone does not certify later rerenders.

## Final repair check and signoff — 7 November 2026

Inspected the following **24 affected current pages at original image detail** after the publisher's targeted repairs:

| Current render | Revised pages inspected | Result |
|---|---:|---|
| 06 reading | 7–8 | `1929–33` stays together in the heading; following page flow remains sound. |
| 07 companion | 8–13 | Second question begins under a clear red boundary on p8. Its reasoning remains intact. Final alternative routes and the complete independent comparison form a purposeful closing p13. |
| 08 companion | 5–13 | The short Brezhnev explanation stays whole on p6. Final alternative routes and the complete independent task form a coherent closing p13, replacing the three-line tail page. |
| 09 reading | 3–4 | `1938–53` stays together in the heading; following page flow remains sound. |
| 09 companion | 7–11 | Second question begins below the alternative routes with a clear red boundary. The model introduction and conclusion cross pages with substantial text on each side; no orphaned tail, clipping or disrupted list flow. Complete independent task finishes on p11. |

The final closing-page solution for 07 and 08 supersedes the initial suggested attempt to fit the task onto the preceding page. Retaining 13 pages is appropriate: complete alternatives and tasks now read together, with unchanged body size and no content compression. No further layout repair is required within this bounded review.

Reran the independent original-versus-staged HTML verification after these repairs: all eight files again pass all checks, including complete original paragraph wording/order, headings, links, glosses, notes and the 16 complete model introductions/conclusions retained in prose. `06-09-independent-retention-verification.json` reflects this final run.

The current reviewed set contains **105 pages: 54 reading + 51 companion**. The review consists of the complete initial 106-page inspection plus the 24 affected-page checks above; unchanged pages rely on the initial full inspection. All six reported layout findings are resolved. This signoff covers presentation, semantic organisation and preservation only; it is not a new historical-content audit.

### Current staged PDF SHA-256 identifiers

These identify the exact PDFs present at final signoff, under `staged/`:

| PDF | SHA-256 |
|---|---|
| `06 - Recall and reasoning.pdf` | `C2D3B9A4C83C5665CE7D487DBAF6CD70EBEC52564BAC88DAE188F45E25C1ADE5` |
| `06 - Stalin's economic transformation 1928-53.pdf` | `A1BF00B9E96F2FD6CA4F92772D343A0E35FEEAD54532ADA97A3617A9A931CCA2` |
| `07 - Economic reform and its limits 1953-91.pdf` | `0A2234B21589FBB4A39E29C05847595AF97DEA0067276A50753696B41465FD1F` |
| `07 - Recall and reasoning.pdf` | `7C3DB63866A0685F68B29403DF012F27F8F9C92203AD30F87AD73BF3B75FB19A` |
| `08 - Media, propaganda and religion 1917-91.pdf` | `1994803D1F6D38F91C3C169BB687EDC1BA1D05265120FE86A9487FEF3EB061E6` |
| `08 - Recall and reasoning.pdf` | `54B95255C6B39FFD28D5B8CC843FD081440901C7D79FB54665A402E6A2876A89` |
| `09 - Police, terror and dissent 1917-91.pdf` | `3CE23FB7EF2982109D8BEFF1BCB448D21682C37698571891A3299CEC951DEDA2` |
| `09 - Recall and reasoning.pdf` | `EDCEB3ACB23128BFA1C1C3CDAEB3521E7846F6D8E4F80F96F46800F36797EE69` |
