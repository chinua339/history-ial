from pathlib import Path
import hashlib, json, shutil, zipfile, re
root = Path(__file__).resolve().parents[2]
skill = root / '07 Shared Handover/skills/teach-history-from-first-principles'
mirrors = [Path.home()/'.codex/skills'/skill.name, Path.home()/'.claude/skills'/skill.name]
files = [p for p in skill.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
version = re.search(r'version: "([^"]+)"', (skill/'SKILL.md').read_text(encoding='utf-8')).group(1)
hashes = {str(p.relative_to(skill)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
for dest in mirrors:
    shutil.copytree(skill, dest, dirs_exist_ok=True)
    for rel, digest in hashes.items():
        assert hashlib.sha256((dest/rel).read_bytes()).hexdigest() == digest
with zipfile.ZipFile(root/'work/history-course-redesign/teach-history-from-first-principles.zip','w',zipfile.ZIP_DEFLATED) as z:
    for p in files: z.write(p, Path(skill.name)/p.relative_to(skill))
(root/'work/history-course-redesign/skill-installation.json').write_text(json.dumps({'version':version,'canonical':str(skill),'mirrors':[str(p) for p in mirrors],'verified_files':len(files),'hashes':hashes},indent=2),encoding='utf-8')
print(f'Synced and verified {len(files)} files, version {version}')
