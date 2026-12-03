from pathlib import Path
import shutil
import re

root = Path(__file__).resolve().parents[2]
skill = root / '07 Shared Handover/skills/teach-history-from-first-principles'
source = root / 'work/history-course-redesign/claude'
text = (source / 'chapter.html').read_text(encoding='utf-8')
replacements = {
    'there was no net swing to Labour, so Labour’s win depended heavily on the Conservative fall.':
    'Labour’s own share increased only slightly, while the much larger Conservative fall changed the balance between the main parties. That makes Conservative weakness a strong explanation to test.',
    'a proper majority': 'a larger majority',
    'Within days of taking office, Wilson and his ministers faced a large deficit and the first of many runs on the pound.':
    'Soon after taking office, Wilson and his ministers faced a large deficit and the first of many runs on the pound.',
    'Majorities in this course are counted as the governing party’s seats minus all other seats (100 in 1959, 4 in 1964, 96 in 1966); the Library’s own table excludes the Speaker and gives 99, 5 and 97.':
    'This lesson uses the familiar textbook majority of four in 1964 (317 minus 313). The Library gives five when the Speaker is excluded from the opposing total. Such counting conventions must not be mixed.',
    'Britain 1964–90 · Chapter 1, part 1 · Pilot section': 'Britain 1964–90 · Chapter 01',
    'Under first past the post, a fall in the Conservative vote in seats where Labour was close behind was enough to hand dozens of seats to Labour, even without a rise in Labour’s own support.':
    'Under first past the post, a fall in the Conservative vote could give Labour a seat where it was close behind, even if Labour’s local vote did not rise. This explains how the national pattern could produce a Labour victory; it does not prove what happened in every constituency.'
}
for old, new in replacements.items():
    if old not in text:
        raise RuntimeError('Missing expected edit: ' + old[:70])
    text = text.replace(old, new)
text = text.replace('<i>UK Election Statistics 1918–2023</i>', '<a href="https://researchbriefings.files.parliament.uk/documents/CBP-7529/CBP-7529.pdf"><i>UK Election Statistics 1918–2023</i></a>')
text = text.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">')
marker = '<!-- ============ AFTER READING ============ -->'
reading = text.split(marker)[0] + '\n</div></body></html>'
head = text.split('<body>')[0] + '<body><div class="page">'
practice = head + text.split(marker)[1]
practice = practice.replace('Close the section. Without looking, explain each of these in your own words, as if teaching someone else. Then reopen the section and check what you missed. Rough wording is fine: what matters is whether the explanation and links are right.',
    'Read one manageable subsection, cover it, and explain it freely in your own words before looking at the prompts below. Send the blurt to your tutor for feedback on what is correct, misunderstood or importantly missing. Typos and rough wording are fine. Repair the important gaps, explain the missing link again, then move on when the core is secure. These prompts are optional follow-up checks; you do not need to answer all seven after every reading.')
practice = practice.replace('<title>', '<title>Recall and reasoning — ', 1)
out = root / '04 Revision Booklets/Britain/Rebuilt teaching course'
out.mkdir(parents=True, exist_ok=True)
shutil.copytree(skill / 'assets', out / 'assets', dirs_exist_ok=True)
reading = reading.replace('<div class="page">', '<div class="page"><nav class="reading-nav"><a href="Britain - Course home.html">Course home</a><a href="01 - Recall and reasoning.html">Recall and reasoning</a></nav>', 1)
practice = practice.replace('<div class="page">', '<div class="page"><nav class="reading-nav"><a href="01 - The Britain Wilson inherited.html">Return to the lesson</a></nav>', 1)
(out / '01 - The Britain Wilson inherited.html').write_text(reading, encoding='utf-8')
(out / '01 - Recall and reasoning.html').write_text(practice, encoding='utf-8')
example = reading.replace('href="assets/history.css"', 'href="../assets/history.css"')
example = re.sub(r'<nav class="reading-nav">.*?</nav>', '', example, flags=re.S)
(skill / 'examples/britain-opening.html').write_text(example, encoding='utf-8')
print('Created reviewed release sources: ' + str(out))
