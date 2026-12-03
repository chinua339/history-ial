# Chapter 16 — final candidate content and page review

Independent Codex review, 4 November 2026. This is not a Claude review. No teaching source or PDF was edited or published.

## Result

**Final content and visual review: PASS.** All 34 pages were individually inspected in the full pass; after the final two small edits, reading pp.12–22 and companion pp.10–12 were individually inspected again. The reading and companion are clear, continuous and consistently styled. No clipping, overlapping text, missing glyph, missing teaching passage, duplicated paragraph, stranded heading or blank page was found.

Both small points from the initial pass are resolved. **Channel 4** now appears together at the start of companion p.11. Reading p.12 now explains the Alf Garnett example once, without the repeated phrase. The subsequent pages flow cleanly, and the complete weighted conclusion and alternative answers remain intact. There is no remaining chapter 16 content or layout repair from this review.

The source-only final reading page is sparse. It contains notes 26–27 and the closing source statement; it does not strand a lesson, argument or question. I would retain readable source notes rather than reduce type or compress the teaching to remove that page.

## Exact candidates inspected

Directory: `work/history-course-redesign/release-candidates/16/`.

| File | Pages | SHA-256 of inspected PDF |
|---|---:|---|
| `16 - Culture media and social change 1964-90.pdf` | 22 | `444f8628d215c21dbb1a60788663155e8f4a56f392f06ae8a168d6921a4619ba` |
| `16 - Recall and reasoning.pdf` | 12 | `19491ba2d293beabd9eecfcb920aa04b51f4548817cc411bceed66df2a8a8d89` |

Both actual PDF hashes and staged HTML hashes match their build records. The staged stylesheet matches the canonical 1.2.0 stylesheet, SHA-256 `6e1e36cf052664bed47164f6eaef497a70da1f7413035d87c473aa71c7491b48`. All inspected page PNGs were produced after the matching PDFs. This clearance does not silently extend to a later changed file.

The final staged HTML hashes are `e92e8a9ec6324d6baff1528e45a6a4bdabacc1f087bde75b94a39f5a02b72ba5` for the reading and `7ffad8b372e469d1978cd646d5ac45718ed6dc41d87087247fb9e8070549ecd9` for the companion. These were verified against the actual files, not copied without checking from the build records.

## Visual work actually completed

Viewed all six reading contact sheets and all three companion contact sheets. Then opened every individual full-page PNG: reading **1–22**, companion **1–12**. These were individual page views, not inference from contact sheets or extracted text alone.

After the final polish and regeneration, rechecked reading contact sheets 3–6 and companion contact sheet 3, then every individual reading page **12–22** and companion page **10–12**. These cover the changed passage/name break and all subsequent flow. Earlier unaffected pages retain the full-pass visual clearance; the final PDFs remain 22 and 12 pages.

| Pages | Inspection observations |
|---|---|
| Reading 1–4 | Clear opening, readable setting and Beatles explanation; Swinging Sixties addition flows across pp.3–4 without loss. Section 2 has sufficient text below its heading. |
| Reading 5–8 | Television and satire sections have comfortable leading and paragraph space. Programme titles, dates and superscripts render cleanly. Page 6's unused lower space precedes a clear section start rather than a stranded fragment. |
| Reading 9–12 | Punk, 2 Tone, Band Aid/Live Aid, acid house and representation are legible. All additions are present. Channel 4/IBA expansion and The Tube example fit normally. The final p.12 wording is concise and flows into section 7. |
| Reading 13–16 | Broadcasting provisions, voice restrictions and sport retain the same hierarchy. Names and figures are readable. Section 9's opening is kept with substantial prose. |
| Reading 17–19 | Whitehouse examples, video classification, HIV/AIDS, the campaign and Section 28 are fully present. No cramped insert, missing source marker or broken legal distinction. |
| Reading 20–22 | Synthesis ends naturally. Source heading has entries beneath it; notes are smaller but legible, and red links are distinct. P.22 is a short source-note tail. |
| Companion 1–3 | Recall is visibly separate from the worked plan. The new prompts are present. Questions 3 and 8 continue across pages, but neither loses its wording or becomes an isolated spill page. |
| Companion 4–6 | Model introduction, recommended route, first argument and individually separated programme evidence are easy to locate. The World at War/Live Aid options are explicitly selectable. |
| Companion 7–9 | Music alternatives, evaluation and commercial argument have clear labels and spacing. Evidence is explained rather than reduced to names. |
| Companion 10–12 | Legal argument, Section 28 evidence, weighted conclusion, alternative lines and independent comparison are intact. Channel 4 now stays together at the start of p.11. The ending is readable and balanced. |

The warm cream covers the complete page; black prose, red section numbers and restrained headings remain consistent. Body type is comfortably readable in the supplied full-page views, with no crowded card layout. Long paragraphs sometimes continue onto the next page; these are ordinary continuous-reading breaks, not evidence of truncation.

## Content integration verified in the actual output

- The Swinging Sixties now has a positive definition and fashion/commercial context before its limits are evaluated.
- 2 Tone and ska are explained, with the 1979 label and Ghost Town (1981). Band Aid's record is distinguished from Live Aid's concerts. Acid house is taught as activity and identity rather than an archive description.
- IBA is expanded in plain language; Channel 4's public-service/independent commissioning model remains accurate. The 1990 Act has concrete provisions and keeps later awards/operation outside the completed 1990 record. The quota wording refers to qualifying programme time rather than every minute of broadcasting.
- Festival of Light, the Gay News case and Life of Brian are explained as events with aims, mechanisms and limits. The 1977 date applies to prosecution, not the poem's original publication.
- HIV/AIDS and Section 28 are now taught directly. The false chapter 13 cross-reference is absent. Definitions, ordinary-contact correction, campaign chronology, council scope, disease-prevention exception and competing 1988 positions remain clear.
- The companion separates the social dramas and satire programmes into individual evidence items, adds the 1970s/1985 television choices, strengthens the music explanation and adds the late-period law evidence. Its full-plan structure, explicit ranking and alternative routes survive the additions.

The substantive source checks remain those recorded in CH16-INDEPENDENT-REVIEW.md, CH16-SOURCE-REVIEW.md and CH16-HIV-SECTION28-SUPPLEMENT.md. This pass verifies integration; it does not pretend to reread every external source again.

## Text and navigation checks

The initial full pass's paragraph/heading/list-item comparison against PDF extraction checked **118 reading nodes and 81 companion nodes**. After normalising whitespace and equivalent apostrophe glyphs, every checked staged node appeared and no long node was duplicated. The final build's separate `text-retention.json` reports **106 reading blocks and 62 companion blocks**, with no failures; I checked that this record identifies the exact final PDF hashes above. These are different parser/counting scopes, not a claim that content disappeared. The retention checks supplement the visual inspection; they do not replace it.

The authored teaching/companion nodes are retained in the staged documents. The only omitted reading-source node is the separate trailing navigation instruction, “Use the separate recall and reasoning companion”, which is outside the teaching and sources. The companion itself exists and is reviewed here.

Both PDFs retain outlines and structure trees. The reading contains 32 link annotations; the companion has no external-link annotations. Source labels and links were visually inspected. This was a PDF structure check, not an interactive click-through of every bookmark or URL.

## Final disposition

The two earlier polish points have been corrected and their affected flow rechecked. No further chapter 16 repair is requested. These exact candidate files pass this independent content-integration and visual review. Publication, course-wide navigation and Claude's separately recorded review remain the parent's responsibilities; this report does not claim those actions occurred.
