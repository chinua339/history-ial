from pathlib import Path
import hashlib,json,sys
from urllib.parse import unquote,urlsplit
from review_document import soup_of
W=Path(__file__).resolve().parent;ROOT=W.parents[2]
r=json.loads((W/'release-verification.json').read_text())
for rel,h in r['final_hashes'].items():assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==h,rel
home=ROOT/'04 Revision Booklets/Britain/Rebuilt teaching course/Britain - Course home.html'
links=[]
for a in soup_of(home).find_all('a',href=True):
 u=urlsplit(a['href'])
 if not u.scheme:
  p=home.parent/unquote(u.path);assert p.exists(),p;links.append(str(p))
skill=ROOT/'07 Shared Handover/skills/teach-history-from-first-principles'
installation=json.loads((W.parent/'skill-installation.json').read_text())
assert installation['version']=='1.3.0'
for rel,h in installation['hashes'].items():
 for parent in [skill]+[Path(x) for x in installation['mirrors']]:assert hashlib.sha256((parent/rel).read_bytes()).hexdigest()==h,(parent,rel)
rows=r['documents'];pairs={}
for d in rows:pairs.setdefault(d['file'][:2],{})['companion' if 'Recall' in d['file'] else 'reading']=d['pages']
table='\n'.join(f"| {n} | {d['reading']} | {d['companion']} |" for n,d in sorted(pairs.items()))
reports=[p.name for p in sorted(W.glob('*.md')) if p.name!='REVIEW.md']
review=f'''# Britain explanation and developed bullet points — 6 November 2026

## Released result

Replaced the existing 16 teaching PDFs/HTMLs and 16 recall/reasoning PDFs/HTMLs in `04 Revision Booklets/Britain/Rebuilt teaching course`. Replaced all 32 matching PDFs in `START HERE - Britain in order`. Filenames are unchanged. Current total: **{r['reading_pages']} reading + {r['companion_pages']} companion = {r['total_pages']} pages**.

The user approved explanatory context followed by developed bullet points in chapter 01 section 2 and requested the approach throughout Britain. Every teaching chapter was read and restructured at meaningful sentence/idea boundaries. Bullets retain full explanations, examples, consequences and qualifications. Connecting interpretation remains prose. Companions use developed planning points and retain complete model introductions/conclusions and independent tasks.

## Preservation and scope

The exact previous Britain tree ({r['original_archive_verified']} files) is preserved in `../previous-releases/britain-before-developed-points-20261106/Britain/`, with its original hashes, plus prior method and release records. The older single-section archive is also retained. Original textbooks, official papers, Russia and the shared tutor Google Doc were not edited. The context map and interactive story overview remain as previously supplied; these are separate overview aids, not teaching sections.

For all 32 documents, the whole original body text was compared in order after normalising punctuation/spacing and excluding explicitly marked new bullet labels. All original wording is retained. Independent checks confirmed links, images, SVG diagrams and table counts were preserved. The PDF check verified intended paragraph/list blocks appear without loss or duplication, accounting for marginal glosses and running page furniture. Final renderer records retain document outlines/structure and embedded-font checks.

This is a presentation revision. Historical references and existing qualifications were retained; no new claim of rereading every textbook, independently verifying every historical statement or reassessing learner mastery is made.

## Actual page inspection and repairs

Root inspected all chapter 01 reading pages 1–23 and companion pages 1–12 at full size as well as every contact sheet. All text, figures, notes and page furniture were legible. An apparent missing-header issue in full-page tool previews was checked against a crop of the actual pixels: both running headers exist on all 23 pages.

Three Codex reviewers edited and inspected chapters 02–06, 07–11 and 12–16 respectively. Their final per-document `review/*/checks.json` records cover contact sheets and individual full-size pages. They fixed specific detached headings, short paragraph carryovers and sparse spill pages, then rerendered/rechecked the affected documents. These are Codex reviews, not Claude reviews.

Root independently sampled the revised reading text and page layouts in chapters 04, 08 and 13, plus companion pages in chapters 02, 08 and 13, and inspected all 13 full-size pages and four contact sheets of the chapter 16 companion. The chapter 02–06 reviewer independently sampled chapter 01 reading/companion pages and confirmed explanation, figures and model prose were clear. The global preservation check and guarded publication rechecked all 32 final sources. The 1.3.0 worked example was rendered separately; all 23 PNG pages are pixel-identical to the fully inspected chapter 01 release.

Detailed reviewer reports: {', '.join(reports) if reports else 'see each document’s checks.json and agent review records'}.

## Current page counts

| Chapter | Teaching | Companion |
|---|---:|---:|
{table}

## Navigation and shared method

The course manifest, home links/page counts, START HERE copies and readme, project Start Here page, AGENTS.md, CLAUDE.md, current status and handover were updated. Shared History method 1.3.0 records the Britain-specific format and preserves the full-depth teaching requirement. Its canonical files, Codex and Claude mirrors and portable ZIP were synchronised and hash-checked. No change to Russia production or learner progress is implied.

Final proof: `release-verification.json` contains the released files' hashes and all 32 content/layout check records. All {len(links)} local links from the regenerated Britain course home resolve. The complete prior tree was hash-verified before replacement to detect concurrent edits. No remaining format defects were reported for this release.
'''
(W/'REVIEW.md').write_text(review,encoding='utf-8')
r['final_link_count']=len(links);r['skill_mirrors_verified']=True;r['review_record']=str(W/'REVIEW.md')
(W/'release-verification.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'final_hashes_verified':len(r['final_hashes']),'local_links_verified':len(links),'skill':'1.3.0','pages':r['total_pages']}))
