from pathlib import Path
p=Path(r'C:\Users\chinu\Documents\Codex\History IAL\05 Shared Guides and Study Log\03 Study Session Log\History Study Session Log.html')
s=p.read_text(encoding='utf-8')
s=s.replace('<section class="session-detail pb" id="2026-11-08-extra-hour">','<section class="session-detail pb continuation" id="2026-11-08-extra-hour">')
s=s.replace('<h1>World role<br>and the 1970 defeat</h1>','<h1>World role and the 1970 defeat</h1>')
s=s.replace('</style>','@media print{.continuation h1{font-size:24pt;line-height:1.15;margin-bottom:5mm}.continuation h2{margin-top:5mm;margin-bottom:2mm}}\n</style>')
p.write_text(s,encoding='utf-8')
