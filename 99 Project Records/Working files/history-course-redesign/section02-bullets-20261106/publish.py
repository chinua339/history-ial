from pathlib import Path
import hashlib, json, re, shutil

work=Path(__file__).parent
root=work.parents[2]
course=root/'04 Revision Booklets/Britain/Rebuilt teaching course'
archive=root/'work/history-course-redesign/previous-releases/ch01-before-section02-bullets-20261106'
stem='01 - The Britain Wilson inherited'
hashes=json.loads((work/'original-hashes.json').read_text())
for name,digest in hashes.items():
    assert hashlib.sha256((course/name).read_bytes()).hexdigest()==digest, f'Concurrent edit detected: {name}'
report=json.loads((work/'verification.json').read_text())
assert report['pages']==19 and not report['missing_or_duplicated_blocks']
original=(archive/(stem+'.html')).read_text(encoding='utf-8')
updated=(work/(stem+'.html')).read_text(encoding='utf-8')
start='<!-- ============ 2. POST-WAR SETTLEMENT ============ -->'
end='<!-- ============ 3. AFFLUENCE ============ -->'
restored=updated[:updated.index(start)]+original[original.index(start):original.index(end)]+updated[updated.index(end):]
restored=re.sub(r'<style>\n/\* Section 2: developed teaching points, requested 6 November 2026\. \*/.*?</style>','',restored, count=1, flags=re.S)
assert restored==original, 'Unexpected source change outside section 2'
for suffix in ('.html','.pdf'):
    shutil.copy2(work/(stem+suffix),course/(stem+suffix))
build=json.loads((work/(stem+'.build.json')).read_text(encoding='utf-8'))
build['source']=str(course/(stem+'.html'));build['output']=str(course/(stem+'.pdf'))
build['visual_review']='6 November 2026: all 19 pages rendered and reviewed in contact sheets; section 2 pages 4–5 inspected individually; no clipping or missing teaching blocks found.'
build['change']='Section 2 only: explanatory prose and five developed bullet points, preserving the historical content.'
(course/(stem+'.build.json')).write_text(json.dumps(build,ensure_ascii=False,indent=2),encoding='utf-8')
start_here=root/'04 Revision Booklets/Britain/START HERE - Britain in order/01a READ - The Britain Wilson inherited.pdf'
if start_here.exists():
    shutil.copy2(start_here,archive/start_here.name)
    shutil.copy2(course/(stem+'.pdf'),start_here)
    assert hashlib.sha256(start_here.read_bytes()).hexdigest()==build['output_sha256']
report['scope_check']='Original source outside section 2 and its scoped list style is unchanged.'
report['published_pdf_sha256']=build['output_sha256']
(work/'text-retention.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
review='''# Britain chapter 01: section 2 readability edit — 6 November 2026

User request: retain explanation, but show distinct points as bullets in passages such as the post-war settlement. This bounded edit applies that request to section 2; it is not a whole-course conversion or a new historical audit.

The introduction explains the post-war demand for security. Five developed bullets separate welfare, nationalisation, full employment, the mixed economy and working with trade unions. Connecting prose explains Conservative continuity after 1951 and the significance for the 1964 election. Definitions, dates, examples, causal explanation and the qualification about consensus remain. Shared CSS, other chapters and the tutor document were not edited.

The published chapter remains 19 pages. All 19 final pages were rendered and viewed in contact sheets; the changed section on pages 4–5 was also inspected individually. No clipping or unreadable overlap was observed. Pages 1–3 and 19 match the earlier rendered pages exactly; pages 4–18 reflow. All 85 teaching blocks occur once in the PDF after accounting for marginal glosses and running furniture. The source outside section 2 and its scoped list styling is unchanged.

Both the course PDF/HTML and the START HERE reading PDF now use the revision. The build manifest contains current hashes. Earlier versions are preserved in `previous-releases/ch01-before-section02-bullets-20261106/`. The 4 November checkpoint hashes are historical; this is a later, limited revision. No new learner mastery, independent reviewer sign-off or broader redesign is claimed.
'''
(work/'REVIEW.md').write_text(review,encoding='utf-8')
print(json.dumps({'published':str(course/(stem+'.pdf')),'pages':19,'sha256':build['output_sha256'],'start_here_updated':start_here.exists()},indent=2))
