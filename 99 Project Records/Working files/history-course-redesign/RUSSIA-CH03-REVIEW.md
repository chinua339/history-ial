# Russia Chapter 03 — authoring and review record

Claude (Claude Code desktop), 5 November 2026. Chapter: *Reform, stability and stagnation, 1953–85*.

## Sources actually read
- Issue 6 specification printed pp. 28–29 (rendered images `russia-spec-34.png`, `russia-spec-35.png`).
- Pearson *Communist States in the 20th Century* (2015) OCR, printed pp. 31–35 and 74–76.
- `RUSSIA-CH03-PREPARATION.md`, `RUSSIA-FIRST-FOUR-REVIEW-CHECKLIST.md`, `RUSSIA-LATE-PERIOD-SOURCE-CHECK.md`.
- WHI02 mark schemes: January 2025 Q3 and June 2023 Q4 (indicative content only). Both companion plans use these official questions.
- New index of official WHI02 essay questions: `RUSSIA-OFFICIAL-ESSAY-QUESTIONS.txt`. Extracted from 23 question papers; a few series did not parse.

## Independent review
A separate Claude subagent reviewed both drafts against the sources and preparation note. **This is a Claude-subagent review, not a Codex or tutor review.** All of its must-fix findings and most other findings were applied:
- **Police claim.** Removed the absolute claim that "no future leader could use the police". The new text says the police lost their independent arrest power, and notes that KGB chairmen were involved in 1957 and 1964.
- **"Last execution".** The claim was narrowed to Beria and his associates. Bagirov and Abakumov were later shot.
- **Amnesty date.** Approved 27 March 1953, published 28 March.
- **Khrushchev's fall.** Removed monocausal wording. Organisational reforms are now "the main source of officials' motive".
- **Death penalty.** The 1958 restriction is now qualified by its 1961–62 extension to economic crimes.
- **Khrushchev's dual role.** "First leader since Stalin" became "for a sustained period", because Malenkov held both posts briefly in 1953.
- **Andropov's promotions.** Gorbachev was already a Politburo member in 1980. Ryzhkov and Ligachev are the genuine Andropov promotions.
- **Shchelokov.** His 1966 office is now described without the anachronistic ministry name.
- **Central Committee retention figures.** These are now caveated as not like-for-like.
- **New "thaw beyond the leadership" subsection,** for the nominated source area: Ehrenburg 1954; the 1956 labour-law change; the 1957 restored nationalities; *Ivan Denisovich* 1962; Pasternak 1958; Manezh 1962; the 1958–64 anti-religious campaign.
- **Further additions to the reading:**
  - Khrushchev-era party membership expansion
  - a gloss distinguishing the two kinds of Presidium
  - a one-line explanation of Cuba
  - the Prague Spring
  - samizdat and dissent as evidence of declining belief
- **Companion Plan 1.** Now states its definitional choice, anchors the criterion in 1953–64, adds party expansion, and replaces "shallow" with "dependent on Khrushchev".
- **Companion Plan 2.** Evidence for declining belief added, Brezhnev-era corruption flagged as revealed only later, a fourth paragraph added on collective leadership, re-centralisation and illness, Article 6 wording corrected.
- **Tariffs.** Added: Q1(a) 10 marks, Q1(b) 15 marks, essays 25 marks.

**Not applied / held:** the reviewer notes that the enacted 1961 Rules (Article 25) match the draft quotas. The reading still attributes the quotas to the draft, because the final text was not opened in this session.

## Release checks
- Staged with `stage_russia_chapter.py`, rendered with `render_review_pages.py`. `check_text_retention.py` reports zero failures for either file.
- Final outputs: reading 20 pages, companion 18 pages. Every page was inspected via contact sheets, both after the first render and after the repairs. Some pages leave trailing space before headings or panels kept together, which is acceptable. No clipping, no orphaned headings, and the table does not split.
- Renderer: `.venv-claude` with Playwright Chromium, pypdf and reportlab.

## Limits
No line-by-line certification of every fact. Approximate figures are attributed to the textbook. This chapter is not evidence that Chinua has learned or mastered the material.
