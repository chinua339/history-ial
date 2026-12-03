from pathlib import Path
import hashlib,json,shutil

root=Path(__file__).resolve().parents[2]
work=root/'work/history-course-redesign/britain-developed-points-20261106'
archive=root/'work/history-course-redesign/previous-releases/britain-before-developed-points-20261106'
source=root/'04 Revision Booklets/Britain'
assert not archive.exists(), 'Preserved snapshot already exists'
work.mkdir(exist_ok=True)
shutil.copytree(source,archive/'Britain')
for rel in ['AGENTS.md','CLAUDE.md','07 Shared Handover/HANDOVER.md','07 Shared Handover/CURRENT-STATUS.md','07 Shared Handover/HISTORY-REBUILD-COORDINATION.md','work/history-course-redesign/course_manifest.json','work/history-course-redesign/skill-installation.json','work/history-course-redesign/teach-history-from-first-principles.zip']:
    p=root/rel
    if p.exists():
        q=archive/'records'/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
shutil.copytree(root/'07 Shared Handover/skills/teach-history-from-first-principles',archive/'skill')
shutil.copytree(source/'Rebuilt teaching course',work/'candidate')
hashes={str(p.relative_to(source)):hashlib.sha256(p.read_bytes()).hexdigest() for p in source.rglob('*') if p.is_file()}
(work/'original-hashes.json').write_text(json.dumps(hashes,indent=2),encoding='utf-8')
assert all(hashlib.sha256((archive/'Britain'/rel).read_bytes()).hexdigest()==h for rel,h in hashes.items())
print(json.dumps({'stage':str(work/'candidate'),'preserved_files':len(hashes),'archive':str(archive)},indent=2))
