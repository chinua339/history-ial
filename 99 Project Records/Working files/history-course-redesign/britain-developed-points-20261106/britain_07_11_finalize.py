from pathlib import Path
import sys,json,hashlib
work=Path(__file__).resolve().parent
root=work.parents[2]
sys.path.insert(0,str(work/'vendor'))
from bs4 import BeautifulSoup
edits=json.loads((work/'britain_07_11_edits.json').read_text(encoding='utf-8'))
repairs=json.loads((work/'britain_07_11_layout_repairs.json').read_text(encoding='utf-8'))
changed=json.loads((work/'britain_07_11_changed_pages.json').read_text())
original=root/'work/history-course-redesign/previous-releases/britain-before-developed-points-20261106/Britain/Rebuilt teaching course'
out=['# Britain chapters 07–11: developed-points formatting review',
 '','Reviewer/editor: `/root/britain_07_11`, 6 November 2026.',
 '', 'Scope: the five reading chapters and their five recall/reasoning companions in the staged candidate folder. No active release, shared stylesheet, source textbook or official PDF was edited.',
 '', '## Method and retained prose',
 '', 'Read every section and used chapter 01 section 2 as the format model. Context and setting remain prose. Distinct policies, causes, mechanisms, examples and results are separated into developed bullets with bold labels. Connecting explanation, historical qualifications and overall judgements remain prose where they form one continuous argument. New labels are explicitly marked with data-added-label; all original historical words, dates, evidence, inline links and references are retained.',
 '', 'Companions retain full model introductions and conclusions in prose. Point–Explanation–Evidence units and counterarguments become developed bullets; existing individually explained evidence lists remain. Recall prompts, instructions, source notes and questions are kept in their existing useful forms. Continuous judgement and essay-route commentary is not mechanically turned into bullets.',
 '', '## Verification',
 '', 'All ten files passed exact original-body-text retention after excluding new labels, and all final PDF paragraph/list retention checks. Missing blocks and gloss extraction issues are empty. This was a formatting-only review, not a new historical factual audit. All 182 pages were inspected individually as full-size 1400 px page images, plus all-page contact sheets for each final document. Pages changed by pagination repairs were re-inspected; unchanged image hashes identify the already-inspected pages. No clipping, overlap, missing evidence or unreadable table was found. Occasional white space preserves whole tables, explanations or list units. Apparent missing characters in some tool previews were confirmed present in actual cropped image pixels.',
 '', '## Files and sections changed']
total=0
for entry in edits:
    filename=entry['file'];stem=Path(filename).stem
    folder=work/'review'/stem
    data=json.loads((folder/'checks.json').read_text())
    html=work/'candidate'/filename;pdf=html.with_suffix('.pdf')
    assert hashlib.sha256(html.read_bytes()).hexdigest()==data['html_sha256'],filename+' html hash'
    assert hashlib.sha256(pdf.read_bytes()).hexdigest()==data['pdf_sha256'],filename+' pdf hash'
    assert data['source_text_preserved'] and not data['missing_blocks'] and not data['gloss_extraction_issues']
    pcount=data['pages'];total+=pcount
    descriptions=[f'{tag}: {prefix} — {style}' for tag,prefix,style in repairs.get(filename,[])]
    data['visual_review']=f'Complete: pages 1–{pcount} individually inspected at 1400 px, plus final all-page contact sheet; every changed page re-inspected after pagination repairs. No unresolved clipping, overlap or missing text.'
    data['visual_review_pages']=list(range(1,pcount+1))
    data['visual_review_rechecked_pages']=changed[stem]
    data['visual_review_repairs']=descriptions
    data['visual_reviewer']='/root/britain_07_11'
    (folder/'checks.json').write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf-8')
    soup=BeautifulSoup(html.read_text(encoding='utf-8'),'html.parser')
    sections=[]
    for ul in soup.select('ul.teaching-points'):
        h2=ul.find_previous('h2');h3=ul.find_previous('h3')
        title=h2.get_text(' ',strip=True) if h2 else 'Chapter opening'
        if h3 and h3.find_previous('h2')==h2: title+=' / '+h3.get_text(' ',strip=True)
        if title not in sections: sections.append(title)
    out+=['',f'### {filename}', '', f'Final PDF: {pcount} pages (previous {data["previous_pages"]}); {data["teaching_bullets"]} developed teaching bullets. All pages 1–{pcount} visually checked.', '', 'Sections containing new developed lists:', '']
    out+=['- '+s for s in sections]
    if descriptions:
        out+=['','Pagination repairs (no text changes):','']+['- '+s for s in descriptions]
        out+=['', 'Re-inspected changed pages: '+', '.join(map(str,changed[stem]))+'.']
    else: out+=['','No pagination repair required.']
out+=['','## Review artefacts','', '- `britain_07_11_edits.json`: exact original paragraph indices and start phrases for the structural edits.', '- `britain_07_11_layout_repairs.json`: final local pagination adjustments.', '- `britain_07_11_changed_pages.json`: changed image pages after repairs.', '- Each document review folder contains final checks.json, full-size page PNGs, four-page contact sheets, and `britain_07_11_all_pages_contact.jpg`.', '',f'Total inspected final pages: {total}. Ready for the root agent’s independent checks and publication.']
assert total==182
(work/'britain_07_11_review.md').write_text('\n'.join(out)+'\n',encoding='utf-8')
print('Finalized 10 checks files; 182 reviewed pages; hashes match. Report: '+str(work/'britain_07_11_review.md'))
