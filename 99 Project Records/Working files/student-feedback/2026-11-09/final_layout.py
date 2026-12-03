from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[4]
p=ROOT/'05 Shared Guides and Study Log/03 Study Session Log/History Study Session Log.html'
s=p.read_text(encoding='utf-8')
s=s.replace('</style>','@media print{#session-2026-11-09{break-before:page}.kicker{break-after:avoid}} </style>',1)
s=s.replace('<h2>Session 01 | 7 November 2026</h2>','<h2 style="break-before:page">Session 01 | 7 November 2026</h2>',1)
p.write_text(s,encoding='utf-8')
p=ROOT/'01 Unit 1 - Britain 1964-90/00 START HERE.html'
s=p.read_text(encoding='utf-8')
pattern=r'(<h3>Continue from today’s study</h3><p>).*?(</p>)'
text='9 November: Chapter 04 reforms, Jenkins, censorship and legal versus social change studied through discussion and oral recall. Next: brief delayed recall or independent application, then new material. Today’s two independent hours were shared with Russia.'
s,n=re.subn(pattern,lambda m:m[1]+text+m[2],s,count=1,flags=re.S)
assert n==1
s=s.replace('>Start Chapter 04</a>','>Review Chapter 04</a>',1)
p.write_text(s,encoding='utf-8')
