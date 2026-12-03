# Russia Chapters 02–05: staged presentation revision

Date: 7 November 2026. Scope: four existing reading chapters and their four recall/reasoning companions. No historical text was rewritten, no chapter was authored, and no new historical audit or learner progress is claimed. The live course is untouched by this editor.

## Reading and decisions

Read the current AGENTS.md, canonical method 1.4.0, the current handover/coordination entries and publishing guidance. Read the complete original teaching and companion content, including existing lists, tables, glosses and sources, from the preserved pre-format course. Paragraph indices are explicit in `format_02_05.py` and per-file decision records.

- **02: Stalin.** Keep succession, policy alliances, Kirov uncertainty, the police-chief sequence, constitutional practice and overall interpretation in prose. Developed points distinguish economic sabotage from party purges, the trial groups, army/mass/camp repression, institutional and public-image mechanisms, wartime methods and selected postwar mechanisms. Preserve immediately connected paragraphs together within the same point.
- **03: Khrushchev and Brezhnev.** The existing subheadings already separate the three organisational reforms and three stagnation mechanisms. Preserve those compact teaching units, the succession narrative, the thaw's uneven progress, and the final comparison. Add points for the three practical forms of de-Stalinisation and two aspects of Brezhnev's settlement. Give the existing four-cause list on Khrushchev's removal developed spacing. Preserve the table and the distinction between the two Presidiums.
- **04: Gorbachev and collapse.** The order of events and the difference between party, Union and Russian authority are essential. Retain the narrative sequence, treaty negotiation and dissolution in prose. Use points for two effects of the 1989 political opening, two consequences of Yeltsin's mandate and two reasons for coup failure. Retain the existing dated office sequence as a list with developed spacing, and keep the limits/aftermath outside the new points.
- **05: the economic return to 1917.** Preserve the inherited setting, Bolshevik aims, early decrees, emergency/ideology explanation, requisitioning/peasant-response chain, revolt/famine, scissors crisis and final grain-crisis sequence in prose. Use points for industry versus labour, trade versus money, and Left versus Right. Preserve and restyle the existing NEP-feature and unresolved-problem lists. Existing backward and forward chapter links remain.
- **Companions.** Existing evidence lists are already useful and fully explained. Restyle them and their alternative-route lists, and make each question's decision/criterion (and Chapter 03's definition choice) distinct planning bullets using existing labels. Retain question wording, full model introductions/conclusions, Point/Explanation connections, evaluation and mini-judgements as prose. Recall questions remain separate.

## Staged outputs

All are under `staged/` in this task directory:

| File | New groups | New points | Original paragraphs retained |
|---|---:|---:|---:|
| 02 - How Stalin built personal rule 1928-53.html | 6 | 15 | 51 |
| 02 - Recall and reasoning.html | 1 | 2 | 26 |
| 03 - Reform, stability and stagnation 1953-85.html | 2 | 5 | 66 |
| 03 - Recall and reasoning.html | 2 | 5 | 49 |
| 04 - Reform and the end of the USSR 1985-91.html | 3 | 6 | 59 |
| 04 - Recall and reasoning.html | 2 | 4 | 48 |
| 05 - War Communism and the NEP 1917-28.html | 3 | 6 | 41 |
| 05 - Recall and reasoning.html | 2 | 4 | 48 |

The intentionally lower conversion count in Chapters 03–05 is an editorial choice, not incomplete processing. Their existing subheading and list organisation does not need a bullet before every paragraph.

## Verification

`verify_02_05.py` passed on all eight files. It confirms each original paragraph's wording and order, complete document text (ignoring only new neutral lead labels), every original hyperlink, gloss/table/footnote-marker text, and all fourteen full model introductions/conclusions still as prose. The formatting helper separately confirmed full original-text retention while constructing each file. Detailed output is in `02-05-retention-verification.json`.

Rendering, page inspection, cross-review and publication are assigned to the parent editor. These staged HTML files are ready for that gate; this record does not claim that PDFs have been inspected.
