# Independent cross-review: Russia 02–05

Reviewer: Codex sub-agent responsible for 06–09; 7 November 2026.

## Scope and method

This is a bounded independent review of the format revision to the four reading chapters and four recall/reasoning companions. It checks the colleague's structural decisions, original-text retention and rendered layout. It is not a fresh historical, textbook, specification or official-mark-scheme audit and does not certify other Russia chapters.

Read the colleague's `02-05-EDITORIAL-REVIEW.md` and the eight individual decisions. Compared their decisions against the actual teaching organisation and full rendered sequence. Independently compared all eight staged HTML files with the preserved pre-format originals, removing only marked added format leads. All eight retain all original text in order, the complete paragraph sequence, headings, asides, tables, superscripts and links. Model introductions and weighted conclusions remain paragraphs outside lists. The independent result is saved in `CROSS-REVIEW-02-05-retention.json`; the check does not import or rerun the colleague's formatting script.

## Exact visual coverage

Every initial rendered page below was viewed separately using `view_image` at `detail: original`, forwarded at original detail. Both contact sheets were also inspected for every file except 02 companion, which has one. Total initial full-size pages: **127**. Default high-detail previews were not used to diagnose absent glyphs or headers.

| Render folder | Full-size pages viewed | Contact sheets viewed |
|---|---:|---|
| `rendered/02-reading` | 1–15 inclusive | 01–02 |
| `rendered/02-companion` | 1–10 inclusive | 01 |
| `rendered/03-reading` | 1–21 inclusive | 01–02 |
| `rendered/03-companion` | 1–18 inclusive | 01–02 |
| `rendered/04-reading` | 1–18 inclusive | 01–02 |
| `rendered/04-companion` | 1–17 inclusive | 01–02 |
| `rendered/05-reading` | 1–13 inclusive | 01–02 |
| `rendered/05-companion` | 1–15 inclusive | 01–02 |

## Structural judgement

- **02:** The succession bridge and chronological alliances/expulsions remain prose. The selected mechanisms of personal rule, trials, institutions and wartime/postwar control are useful separate points. Kirov uncertainty, different police chiefs, Stalin/local responsibility, constitutional qualifications and final synthesis retain their connected explanations.
- **03:** Selective bullets distinguish the practical aspects of de-Stalinisation and Brezhnev-era security/constitutional changes without disrupting the succession, thaw, removal or 1982–85 chronology. Existing thematic subheads do useful work without compulsory lists. The party/state comparison table and the two-Presidiums distinction remain readable.
- **04:** Preserving chronological prose is particularly appropriate to the interaction of party, Soviet Union and Russian institutions. The election, mandate and coup-resistance points provide useful signposts, while qualifications about authority and the final collapse remain connected.
- **05:** The setting, emergency/ideology explanation, requisition–peasant-response sequence, famine, scissors crisis and terminal grain crisis remain prose. Industry/labour and trade/money provide sensible pairs of developed points. The original NEP features and continuing problems lists remain useful. The Left/Right labels need the small de-duplication below.
- **Companions:** Decision/criterion bullets clarify what the exact question asks; explained evidence stays in developed lists. Full model introductions/conclusions, Point and Explanation prose, evaluation and mini-judgements retain their form and wording. Recall checks remain separate. No semantic restructuring beyond the listed small fixes is needed.

## Specific initial findings and remedies

1. **02 reading, pages 14–15:** Page 15 contains only the final short source note (approximately 293 characters). Keep the entire endnotes section together so it forms a coherent source page instead of a three-line spill. Parent accepted this targeted repair.
2. **03 companion, pages 2–3:** The final recall item splits with the single line “three elderly leaders significant?” at the top of page 3. Keep that entire final recall item together. Parent accepted this targeted repair.
3. **04 companion, pages 2–3:** Page 3 contains only the seven-line Source link box. Keep the preceding “A secure answer keeps three things apart” synthesis paragraph with that box, making the closing page contain the useful explanatory distinction as well as source context. This is a local pagination improvement, not a reason to change global spacing or new-question page breaks.
4. **05 reading, pages 12–13:** The endnotes heading and first two lines of note 1 sit at the foot of page 12; page 13 begins with the continuation of note 1 and the two remaining notes (about 523 characters total). Keep the full three-note endnotes section together.
5. **05 reading, page 10:** Added format leads duplicate the original bold openings, giving “The Left. The Left, including…” and “The Right. The Right, led…”. Remove just those two added `data-format-lead` spans, keeping the original bold openings and every original word.

No clipping, overlapping columns, stranded headings without following text, or further required list-break repairs were identified. Source-note continuations in 03 reading page 21 and 04 reading page 18 contain substantial coherent material and do not need the spill treatment. 05 companion page 9 contains two complete alternative routes; page 10 starts the next worked question cleanly. Its final page 15 contains a route, comparison practice and sources, so it is not an accidental source-only spill. These intentional section endings do not justify further redesign.

## Targeted recheck status

The initial 127-page inspection and independent text-retention check are complete. Parent owns repairs and rerendering. No colleague HTML, shared style sheet or live learner file was changed by this reviewer.

First targeted recheck, 7 November 2026, again at original detail:

- **02 reading 14–15:** passed. Page 14 closes with complete synthesis; page 15 now contains the endnotes heading and all five notes.
- **03 companion 2–3:** passed. The full final recall prompt is together on page 3, followed by the secure-answer distinction and source-context box.
- **05 reading 10–13:** passed. The two duplicate labels are removed; the complete original Left/Right openings remain. Page 12 closes the teaching; page 13 now contains the heading and all three complete notes.
- **04 companion 2–3:** the first targeted repair was incomplete: the synthesis split two lines on each page. Requested break-inside avoidance on the synthesis as well as keeping it with the following source box. Final inspection pending that correction.

Final targeted recheck, 7 November 2026:

- **04 companion 2–3:** passed after the additional local break-inside rule. The complete four-line synthesis and source-context box now sit together on page 3. Page 2 ends with a complete recall prompt.
- Reran the independent eight-file retention check against the final staged HTML: every check still passes.
- **Presentation sign-off: passed.** All five findings above are resolved. No outstanding material format or layout defect identified within these eight files. The approved page counts remain 15 + 10 + 21 + 18 + 18 + 17 + 13 + 15 = 127. This is presentation and retention sign-off only, not a fresh historical audit or a claim about learner mastery.

## Final staged PDF identity

SHA-256 hashes captured after the final targeted recheck. Paths are relative to this task's `staged` folder.

| PDF | SHA-256 |
|---|---|
| `02 - How Stalin built personal rule 1928-53.pdf` | `7F7C6E69F65C3972F383D4AFE5CCCF3535CDB69D8861AE2DB58A7C77B59DCB1B` |
| `02 - Recall and reasoning.pdf` | `1AD9CADD7CC153A4B78770F8FDDA1C9B78E0DF2B35AB07D6CBB22F7626E123F7` |
| `03 - Recall and reasoning.pdf` | `A3AFC5BAF2F80104E8B4F17D8C4CC54075D9200FFDD6EE8E780057B073742F5F` |
| `03 - Reform, stability and stagnation 1953-85.pdf` | `CF42E0C80F03487F019DE14577C7391E04D5446A55829DE2764CA530FC1F0F42` |
| `04 - Recall and reasoning.pdf` | `627005F029FB33C76881006FDEE62FEE71F9E824A8D553F6BEB7DA3BCE379BC6` |
| `04 - Reform and the end of the USSR 1985-91.pdf` | `A6A216D7D25429DC4B768EAE5EABCC79DAA683876CF185D5DA503D1957FDFEB9` |
| `05 - Recall and reasoning.pdf` | `1FEE3FFCBC8D736EB0F624BC05EF29A080F55F8421493CF947F4D3AC61963EF7` |
| `05 - War Communism and the NEP 1917-28.pdf` | `CA055BF1B8A7D6107AA95BF9980BEE37470623FA58E2A24BEFA2F93792918869` |
