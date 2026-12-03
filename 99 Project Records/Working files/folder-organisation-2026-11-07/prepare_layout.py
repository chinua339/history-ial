from pathlib import Path
import os,json,hashlib

ROOT=Path(r'C:\Users\chinu\Documents\Codex\History IAL')
WORK=ROOT/'work/folder-organisation-2026-11-07'
units={1:'01 Unit 1 - Britain 1964-90',2:'02 Unit 2 - Russia 1917-91',3:'03 Unit 3 - USA Civil Rights 1865-2009',4:'04 Unit 4 - Superpower Relations 1943-90'}
shared='05 Shared Guides and Study Log'
moves=[]
def add(old,new):
    source=ROOT/old; dest=ROOT/new
    assert source.exists(),old
    assert not dest.exists(),new
    assert source.is_relative_to(ROOT) and dest.is_relative_to(ROOT)
    moves.append({'source':old,'destination':new,'directory':source.is_dir()})

for n,short in [(1,'Britain'),(2,'Russia')]:
    unit=units[n]
    add(f'04 Revision Booklets/{short}/START HERE - {short} in order',f'{unit}/01 Lessons and Practice')
    add(f'04 Revision Booklets/{short}/Rebuilt teaching course',f'{unit}/99 Reading Views and Course Sources')
    add(f'02 Textbooks and Reading/Unit {n} {short}',f'{unit}/05 Textbooks and Reading')
for n,short in [(1,'Britain'),(2,'Russia'),(3,'USA'),(4,'Superpowers')]:
    add(f'03 Past Papers/Unit {n} {short}',f'{units[n]}/04 Past Papers and Mark Schemes')
    add(f'01 Official Specification and Guides/Unit {n} {short} - Topic guide.pdf',f'{units[n]}/06 Specification and Exemplars/Unit {n} {short} - Topic guide.pdf')
for file in sorted((ROOT/'01 Official Specification and Guides/Exemplars').glob('*.pdf')):
    import re
    n=int(re.search(r'Unit (\d)',file.name).group(1))
    add(file.relative_to(ROOT).as_posix(),f'{units[n]}/06 Specification and Exemplars/{file.name}')
add('05 Recall and Workbooks/My Britain Revision Bank',f'{units[1]}/02 Revision Banks/01 My Britain Revision Bank')
add('05 Recall and Workbooks/Britain - Essential evidence bank',f'{units[1]}/02 Revision Banks/02 Essential Evidence Bank')
add('05 Recall and Workbooks/Russia Evidence Bank.pdf',f'{units[2]}/02 Revision Banks/Russia Evidence Bank - earlier reference.pdf')
for file in sorted((ROOT/'06 My Answers and Feedback').glob('*.pdf')):
    add(file.relative_to(ROOT).as_posix(),f'{units[1]}/03 My Answers and Feedback/2026-11-07 - The 1964 election/{file.name}')
add('06 My Answers and Feedback/Originals',f'{units[1]}/03 My Answers and Feedback/Original handwritten pages')
add('06 My Answers and Feedback/Study Session Log',f'{shared}/03 Study Session Log')
add('04 Revision Booklets/Russia/Old booklets (still needed for chapters 03-13)',f'{units[2]}/90 Earlier Study Materials')
if (ROOT/'04 Revision Booklets/Russia/Superseded').exists():
    add('04 Revision Booklets/Russia/Superseded','90 Previous Versions/Russia - superseded material')
add('08 Previous History Resources/OCR Civil Rights 1865-1992 - supporting content only.pdf',f'{units[3]}/05 Textbooks and Reading/OCR Civil Rights 1865-1992 - supporting content only.pdf')
add('08 Previous History Resources/README.txt','90 Previous Versions/Earlier resources - original note.txt')
add('04 Revision Booklets/History IAL - How to answer every question.pdf',f'{shared}/01 Exam Method/History IAL - How to answer every question.pdf')
for file in sorted((ROOT/'01 Official Specification and Guides').glob('*.pdf')):
    if not file.name.startswith('Unit '):
        add(file.relative_to(ROOT).as_posix(),f'{shared}/02 Specification and Official Guides/{file.name}')
add('01 Official Specification and Guides/Training',f'{shared}/02 Specification and Official Guides/Pearson training')
add('03 Past Papers/Archive index.html',f'{shared}/04 Full Exam Archive/Archive index.html')
add('03 Past Papers/Archive manifest.json',f'{shared}/04 Full Exam Archive/Archive manifest.json')
add('00 Start Here/History IAL - Start here.html','00 START HERE.html')
add('00 Start Here/Shared tutor document.url',f'{shared}/Shared tutor document.url')
add('00 Start Here/Archive','90 Previous Versions/Earlier start pages')
add('00 Start Here/History IAL - Research and setup.pdf',f'{shared}/99 Setup and Source Records/History IAL - Research and setup.pdf')
add('00 Start Here/source-manifest.json',f'{shared}/99 Setup and Source Records/source-manifest.json')
add('02 Textbooks and Reading/Textbooks to obtain.json',f'{shared}/99 Setup and Source Records/Textbooks to obtain.json')
add('05 Recall and Workbooks/Old (reference only)','90 Previous Versions/Older recall notes')
add('07 Shared Handover','99 Project Records/Shared Handover')
add('work','99 Project Records/Working files')

# Snapshot all files, without traversing links. Immutable study files are hashed;
# large working/render directories are retained by a single same-volume move.
inventory=[]
for base,dirs,files in os.walk(ROOT,followlinks=False):
    dirs[:]=[d for d in dirs if not (Path(base)/d).is_symlink()]
    for name in files:
        file=Path(base)/name; rel=file.relative_to(ROOT).as_posix()
        if rel.startswith('work/folder-organisation-2026-11-07/'): continue
        row={'path':rel,'bytes':file.stat().st_size}
        if not rel.startswith(('work/','07 Shared Handover/')):
            row['sha256']=hashlib.sha256(file.read_bytes()).hexdigest()
        inventory.append(row)
plan={'root':str(ROOT),'units':units,'shared':shared,'moves':moves,'legacy_roots':[p.name for p in ROOT.iterdir() if p.is_dir() and p.name!='99 Project Records']}
(WORK/'move-plan.json').write_text(json.dumps(plan,indent=2),encoding='utf-8')
(WORK/'before-inventory.json').write_text(json.dumps(inventory,indent=2),encoding='utf-8')
print(json.dumps({'move_groups':len(moves),'files_recorded':len(inventory),'study_files_hashed':sum('sha256' in r for r in inventory),'planned_units':list(units.values())},indent=2))
