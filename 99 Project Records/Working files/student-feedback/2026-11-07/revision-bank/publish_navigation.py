from pathlib import Path
from urllib.parse import quote, urlsplit, unquote
from html.parser import HTMLParser
import hashlib
import json
import shutil

ROOT = Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK = Path(__file__).parent
PREVIOUS = WORK / 'previous'
PREVIOUS.mkdir(exist_ok=True)
bank = ROOT / '05 Recall and Workbooks/My Britain Revision Bank/My Britain Revision Bank'
log = ROOT / '06 My Answers and Feedback/Study Session Log/History Study Session Log'

def link(base, path):
    import os
    return quote(Path(os.path.relpath(path, base.parent)).as_posix(), safe='/')

for path in [ROOT/'00 Start Here/History IAL - Start here.html', ROOT/'04 Revision Booklets/Britain/Rebuilt teaching course/Britain - Course home.html']:
    text = path.read_text(encoding='utf-8')
    backup = PREVIOUS / path.name
    if not backup.exists():
        shutil.copy2(path, backup)
    if 'id="my-revision-and-log"' not in text:
        block = f'''<section id="my-revision-and-log" class="reading-start card"><h2>My revision and session log</h2><p><b>My Britain Revision Bank:</b> evidence and arguments used in actual study, with corrected facts, essay uses and limits. Started 7 November 2026 with 36 entries.</p><p><a href="{link(path,bank.with_suffix('.pdf'))}">Open my revision bank · PDF</a> · <a href="{link(path,bank.with_suffix('.html'))}">Reading view</a></p><p><b>My Study Session Log:</b> a study-time chart, topics covered, work produced and the next step. First session: approximately four hours, estimated by Chinua.</p><p><a href="{link(path,log.with_suffix('.pdf'))}">Open my graphical session log · PDF</a> · <a href="{link(path,log.with_suffix('.html'))}">Reading view</a></p></section>'''
        if path.parent.name == '00 Start Here':
            anchor = '<div class="card"><h2 style="margin-top:0">Start here</h2>'
        else:
            anchor = '<section class="reading-start"><h2>The whole course on one map</h2>'
        assert text.count(anchor) == 1, path
        text = text.replace(anchor, block + '\n' + anchor)
        path.write_text(text, encoding='utf-8')

handover = ROOT / '07 Shared Handover/HANDOVER.md'
text = handover.read_text(encoding='utf-8')
heading = '## Independent study and personal revision records — 7 November 2026'
if heading not in text:
    shutil.copy2(handover, PREVIOUS/'HANDOVER.md')
    text = heading + '''

Chinua completed an independent Britain session, estimated by him as approximately four hours. Core study covered Chapter 01 (background and the 1964 election) and Chapter 02 (Wilson in power to the 1966 election), with oral recall, targeted repairs and two independent handwritten paragraphs. Later-topic questions were brief clarifications, not later-chapter completion. No full essay or examination mark was recorded; retention still requires delayed recall.

New personal resources, linked from Start Here and the Britain course home:
- [My Britain Revision Bank](../05%20Recall%20and%20Workbooks/My%20Britain%20Revision%20Bank/My%20Britain%20Revision%20Bank.pdf): 36 entries from this session, each with evidence, use and limits; editable HTML and structured entries beside it. The existing whole-course Essential Evidence Bank is unchanged.
- [My Study Session Log](../06%20My%20Answers%20and%20Feedback/Study%20Session%20Log/History%20Study%20Session%20Log.pdf): graphical study-time record and activity sequence, coverage, outputs, repairs and next step; editable HTML and sessions.json beside it. Four hours is a user estimate, without measured start/finish or per-topic durations.

Next study: short delayed recall of the currency mechanism, election comparison and price-policy distinction, then Chapter 03 from the beginning. Preserve the original handwritten work and append to the bank/log in future sessions. The initial authoring script is a snapshot of this first session, not an append command: do not rerun it over later entries without updating it. This entry does not change course-production status below.

''' + text
    handover.write_text(text, encoding='utf-8')

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.ids=set()
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs: self.ids.add(attrs['id'])
        if tag in ['a','link','img']:
            ref=attrs.get('href') or attrs.get('src')
            if ref: self.links.append(ref)

checks=[]
for path in [bank.with_suffix('.html'),log.with_suffix('.html')]:
    parser=Links(); parser.feed(path.read_text(encoding='utf-8'))
    missing=[]
    for ref in parser.links:
        split=urlsplit(ref)
        if split.scheme or split.netloc: continue
        if not split.path:
            if split.fragment and split.fragment not in parser.ids: missing.append(ref)
        elif not (path.parent/unquote(split.path)).resolve().exists(): missing.append(ref)
    checks.append({'file':str(path),'missing_local_links':missing})
    assert not missing, checks[-1]

originals={
 '05 Recall and Workbooks/Britain - Essential evidence bank/Britain - Essential evidence bank.pdf':'35a885abb75053354db0554efade5fb880b7fdec65596f29a19f6ccebbcc3876',
 '05 Recall and Workbooks/Britain - Essential evidence bank/Britain - Essential evidence bank.html':'1b974293355695ca6ed4748c700a06e8125663b352b2bad8e4dcd74ff481a0cc',
}
for rel,expected in originals.items():
    got=hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
    assert got==expected, f'Existing bank changed: {rel}'

entries=json.loads((bank.parent/'entries.json').read_text(encoding='utf-8'))['entries']
sessions=json.loads((log.parent/'sessions.json').read_text(encoding='utf-8'))['sessions']
assert len(entries)==36 and len({e['id'] for e in entries})==36
assert len(sessions)==1 and sessions[0]['estimated_hours']==4
(WORK/'verification.json').write_text(json.dumps({'local_links':checks,'entries':len(entries),'sessions':len(sessions),'estimated_hours':4,'existing_bank_unchanged':True,'visual_review':'Pending final page inspection'},indent=2),encoding='utf-8')
print('Navigation and handover updated; both new documents have valid local links; original bank unchanged.')
