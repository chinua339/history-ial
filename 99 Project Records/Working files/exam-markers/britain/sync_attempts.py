"""Copy essays marked in the Britain essay marker into the project folder.

Input: a folder of attempt JSON files exported from the marker's database
(ArtifactData list of collection "attempts" with out_dir), i.e. <dir>/attempts/<id>.json,
or a single JSON export {"attempts": [...]}.

Output:
  01 Unit 1 - Britain 1964-90/03 My Answers and Feedback/Essay marker/<date> - <session> Q<n> - <mark>.md
  05 Shared Guides and Study Log/03 Study Session Log/marker-attempts.json
Then rebuilds the study log (build_log.py).

Usage: python sync_attempts.py <export dir or json file>
"""
import json, sys, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "01 Unit 1 - Britain 1964-90" / "03 My Answers and Feedback" / "Essay marker"
LOG = ROOT / "05 Shared Guides and Study Log" / "03 Study Session Log"
QS = {q["id"]: q for q in json.loads((Path(__file__).parent / "questions.json").read_text(encoding="utf-8"))}

src = Path(sys.argv[1])
if src.is_file():
    data = json.loads(src.read_text(encoding="utf-8"))
    attempts = data.get("attempts", data if isinstance(data, list) else [])
else:
    attempts = []
    for f in sorted(src.rglob("*.json")):
        doc = json.loads(f.read_text(encoding="utf-8"))
        doc = doc.get("data", doc) if isinstance(doc, dict) and "data" in doc and isinstance(doc["data"], dict) else doc
        if isinstance(doc, dict) and doc.get("qid") and "mark" in doc:
            attempts.append(doc)
attempts.sort(key=lambda a: a.get("created", ""))

GRADES = [("A", 38), ("B", 33), ("C", 29), ("D", 25), ("E", 21)]  # WHI01 June 2026, out of 50

def grade(m):
    return next((g for g, b in GRADES if m * 2 >= b), "U")

def md(a):
    r, q = a.get("result") or {}, QS.get(a.get("qid"), {})
    L = lambda k: r.get(k) or []
    ex = (a.get("who") or "me") != "me"
    lines = ([f"> EXAMPLE ATTEMPT by '{a.get('who')}', written to demonstrate the marker. This is not Chinua's work.", ""] if ex else []) + [f"# Britain WHI01/1D, {a['session']} Question {a['num']}: {a['mark']}/25 (Level {a['level']})", "",
             f"**Question:** {q.get('context','')} '{a.get('claim','')}' Assess this view using your own knowledge of the issue. (25 marks)", "",
             f"Marked {a.get('created','')[:10]} in the Britain essay marker · {a.get('words')} words · "
             f"{'timed, closed book' if a.get('timed') else 'conditions not stated'} · {'handwritten, transcribed by Claude' if a.get('source')=='photo' else 'typed'}", "",
             f"**Verdict:** {r.get('position','')}. {r.get('headline','')}", "",
             f"**Grade equivalent:** about {grade(a['mark'])}, if both essays on the paper scored {a['mark']}/25 ({a['mark']*2}/50), using the June 2026 WHI01 boundaries (A 38, B 33, C 29, D 25, E 21 out of 50). One question is only half the paper.", ""]
    lines += [f"- **{s.get('name')}** ({s.get('level')}): {s.get('comment')}" for s in L("strands")]
    lines += ["", f"Why not lower: {r.get('why_not_lower','')}", f"Why not higher: {r.get('why_not_higher','')}", "", "## To move up"]
    lines += [f"{i}. {f.get('fix')} ({f.get('why')}) [{f.get('kind','')}]" for i, f in enumerate(L("improvements"), 1)]
    lines += ["", "## Accuracy repairs"] + [f"- {x.get('wrote')} → {x.get('correct')}" for x in L("accuracy")]
    lines += ["", "## What earned marks"] + [f"- {s}" for s in L("strengths")]
    lines += ["", f"**Against the examiner report:** {r.get('examiner_watch','')}"]
    if r.get("caveat"): lines += ["", f"_Note: {r['caveat']}_"]
    lines += ["", "## My answer", "", a.get("answer", ""), "",
              f"_Indicative mark by Claude using the official {a['session']} WHI01/1D mark scheme and examiner report; not an official Pearson mark._", ""]
    return "\n".join(lines)

OUT.mkdir(parents=True, exist_ok=True)
written = 0
for a in attempts:
    name = f"{a.get('created','')[:10]} - {a['session']} Q{a['num']} - {a['mark']} of 25 [{a['id']}].md"
    name = re.sub(r'[<>:"/\\|?*]', "", name)
    who = a.get("who") or "me"
    folder = OUT if who == "me" else OUT / "Examples (not Chinua's work)" / who.replace("-", " ").title()
    folder.mkdir(parents=True, exist_ok=True)
    p = folder / name
    if not p.exists():
        p.write_text(md(a), encoding="utf-8"); written += 1

slim = [{k: v for k, v in a.items() if k != "answer"} for a in attempts]
(LOG / "marker-attempts.json").write_text(json.dumps({"attempts": slim}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(attempts)} attempts found, {written} new answer files written")
subprocess.run([sys.executable, str(ROOT / "99 Project Records/Working files/study-log-cleanup-20261204/build_log.py")], check=False)
