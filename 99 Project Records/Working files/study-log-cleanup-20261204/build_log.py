"""Build the clean History Study Session Log (HTML + PDF).

Reads, from 05 Shared Guides and Study Log/03 Study Session Log/:
  sessions.json          - the study sessions (unchanged source of truth)
  marker-attempts.json   - essays marked in the Britain essay marker (optional)
Writes History Study Session Log.html and .pdf in the same folder.

Run from anywhere:  python build_log.py      (PDF needs Playwright + Chromium)
"""
import json, html, datetime, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FOLDER = ROOT / "05 Shared Guides and Study Log" / "03 Study Session Log"
NAME = "History Study Session Log"

e = lambda s: html.escape(str(s if s is not None else ""))
sessions = sorted(json.loads((FOLDER / "sessions.json").read_text(encoding="utf-8"))["sessions"], key=lambda s: s["id"])
mp = FOLDER / "marker-attempts.json"
attempts = json.loads(mp.read_text(encoding="utf-8")).get("attempts", []) if mp.exists() else []
attempts.sort(key=lambda a: a.get("created", ""))
examples = [a for a in attempts if (a.get("who") or "me") != "me"]
attempts = [a for a in attempts if (a.get("who") or "me") == "me"]

def d(iso, year=True):
    x = datetime.date.fromisoformat(iso[:10])
    return f"{x.day} {x:%B}" + (f" {x.year}" if year else "")

def hrs(h):
    if not h: return "0 h"
    m = round(h * 60)
    if m < 60: return f"{m} min"
    return f"{m // 60} h {m % 60:02d} min" if m % 60 else f"{m // 60} h"

def ind(s): return s.get("independent_hours", s.get("estimated_hours", 0) if "Tutor" not in s.get("mode", "") else 0) or 0
def tut(s): return s.get("tutor_hours", 0) or 0

def short_subject(s):
    t = s["subject"]
    b, r = "Britain" in t, "Russia" in t
    if "tutor lesson" in t.lower(): return "Tutor lesson"
    return "Britain + Russia" if b and r else "Britain" if b else "Russia" if r else "History"

total = sum(s.get("estimated_hours") or 0 for s in sessions)
t_ind = sum(ind(s) for s in sessions); t_tut = sum(tut(s) for s in sessions)
paras = sum(s.get("independent_paragraphs") or 0 for s in sessions)
essays = sum(s.get("full_essays_completed") or (1 if s.get("full_essay_completed") else 0) for s in sessions)
maxh = max((s.get("estimated_hours") or 0) for s in sessions) or 1
latest = next((s for s in reversed(sessions) if s.get("core_scope")), sessions[-1])

MAIN = {"id","date","subject","mode","estimated_hours","independent_hours","tutor_hours","core_scope","completed_work","assessment","carry_forward","next","tutor_scope","brief_extensions","evidence_entries_added"}
def notes_for(s):
    out = []
    for k, v in s.items():
        if k in MAIN or v in (None, [], "", False): continue
        label = k.replace("_", " ").capitalize()
        if isinstance(v, list): v = "; ".join(str(x) for x in v)
        elif isinstance(v, dict): v = "; ".join(f"{a}: {b}" for a, b in v.items())
        elif v is True: v = "Yes"
        out.append(f"<li><b>{e(label)}:</b> {e(v)}</li>")
    return out

def ul(items, cls=""):
    items = [x for x in (items or []) if x]
    return f"<ul{(' class=' + cls) if cls else ''}>" + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>" if items else ""

bars = "".join(
    f'<div class="bar"><span class="bd">{e(d(s["date"], False))}</span>'
    f'<span class="bt"><i class="bi" style="width:{ind(s)/maxh*100:.1f}%"></i><i class="bu" style="width:{tut(s)/maxh*100:.1f}%"></i></span>'
    f'<span class="bv">{e(hrs(s.get("estimated_hours")))}</span></div>' for s in sessions)

def focus(s):
    for k in ("core_scope", "tutor_scope", "completed_work"):
        v = s.get(k)
        if isinstance(v, list) and v: v = v[0]
        if v and not str(v).startswith("Attended the scheduled"): return v
    return "Tutor lesson (coverage not recorded)"

rows = "".join(
    f'<tr><td class="n">{e(d(s["date"], False))}</td><td>{e(short_subject(s))}</td><td class="n">{e(hrs(s.get("estimated_hours")))}</td>'
    f'<td>{e(focus(s))}</td></tr>' for s in reversed(sessions))

cards = []
for s in reversed(sessions):
    head = f'<h3>{e(d(s["date"]))} <span class="sub">· {e(s["subject"])} · {e(hrs(s.get("estimated_hours")))}</span></h3>'
    if not s.get("core_scope") and not s.get("carry_forward") and "Tutor" in s.get("mode", ""):
        cards.append(f'<section class="card thin">{head}<p>{e((s.get("completed_work") or [""])[0])}</p></section>')
        continue
    parts = [head, f'<p class="mode">{e(s.get("mode",""))}</p>']
    if s.get("core_scope"): parts.append("<h4>Covered</h4>" + ul(s["core_scope"]))
    if s.get("tutor_scope"): parts.append("<h4>Tutor lesson</h4>" + ul(s["tutor_scope"] if isinstance(s["tutor_scope"], list) else [s["tutor_scope"]]))
    if s.get("carry_forward"): parts.append("<h4>Carry forward</h4>" + ul(s["carry_forward"], "cf"))
    if s.get("next"): parts.append(f'<p class="next"><b>Next:</b> {e(s["next"])}</p>')
    cards.append('<section class="card">' + "".join(parts) + "</section>")

if attempts:
    arows = "".join(
        f'<tr><td class="n">{e(d(a["created"], False))}</td><td>{e(a.get("session",""))} Q{e(a.get("num",""))}: {e(a.get("claim",""))}</td>'
        f'<td class="n mk">{e(a.get("mark"))}/25 · L{e(a.get("level"))}</td><td>{e(((a.get("result") or {}).get("improvements") or [{}])[0].get("fix",""))}</td></tr>'
        for a in reversed(attempts))
    avg = sum(a.get("mark", 0) for a in attempts) / len(attempts)
    marked = (f'<h2>Essays marked in the Britain essay marker</h2><p>{len(attempts)} marked · average {avg:.1f}/25 · best {max(a.get("mark",0) for a in attempts)}/25. '
              f'Full answers and feedback are in <code>01 Unit 1 - Britain 1964-90/03 My Answers and Feedback/Essay marker</code>. Marks are Claude\'s estimates, not official Pearson marks.</p>'
              f'<table><thead><tr><th>Date</th><th>Question</th><th>Mark</th><th>Top repair</th></tr></thead><tbody>{arows}</tbody></table>')
else:
    marked = '<h2>Essays marked in the Britain essay marker</h2><p>None yet. Essays marked in the marker are copied here automatically each day.</p>'

def detail(s):
    out = f'<h3>{e(d(s["date"]))} <span class="sub">· {e(s["subject"])}</span></h3>'
    if s.get("completed_work"): out += "<h4>What I did</h4>" + ul(s["completed_work"], "small")
    if s.get("brief_extensions"): out += "<h4>Brief extras</h4>" + ul(s["brief_extensions"], "small")
    if s.get("assessment"): out += f'<h4>What it showed</h4><p class="small">{e(s["assessment"])}</p>'
    if s.get("evidence_entries_added"): out += "<h4>Added to my evidence bank</h4>" + ul(s["evidence_entries_added"], "small")
    if notes_for(s): out += f'<h4>Recording notes</h4><ul class="small">{"".join(notes_for(s))}</ul>'
    return '<section class="card">' + out + '</section>'
if examples:
    marked += (f'<p class="small" style="margin-top:12px"><b>Example attempts (not Chinua\'s work):</b> {len(examples)} essays by a demonstration profile, '
               f'marks {", ".join(str(a.get("mark")) for a in examples)}. They are kept in the Essay marker\'s Examples folder and are not counted in any total here.</p>')
notes = "".join(detail(s) for s in reversed(sessions))
today = datetime.date.today()

page = f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{NAME}</title>
<style>
:root{{--ink:#141414;--mute:#5b5b5b;--rule:#dcdad5;--tint:#f4f3f0;--red:#d7261e;--blue:#1d3c8f}}
*{{box-sizing:border-box}}
body{{margin:0;background:#fff;color:var(--ink);font:15px/1.5 "Inter","Segoe UI",system-ui,sans-serif}}
main{{max-width:900px;margin:0 auto;padding:32px 20px 60px}}
h1{{font-size:38px;line-height:1.05;letter-spacing:-.02em;margin:0}}
h2{{font-size:22px;margin:34px 0 10px;border-top:3px solid var(--ink);padding-top:10px}}
h3{{font-size:18px;margin:0 0 2px}} h3 .sub{{font-weight:500;color:var(--mute);font-size:15px}}
h4{{font-size:13px;color:var(--blue);margin:12px 0 2px}}
p{{margin:4px 0}} ul{{margin:2px 0;padding-left:20px}} li{{margin:2px 0}}
.lede{{color:var(--mute);margin-top:6px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(8em,1fr));gap:12px;margin-top:20px}}
.stats div{{border-top:2px solid var(--ink);padding-top:6px}} .stats b{{display:block;font-size:28px;line-height:1.1}} .stats span{{font-size:13px;color:var(--mute)}}
.now{{background:var(--tint);border-left:3px solid var(--red);padding:10px 14px;margin-top:18px}}
.bar{{display:grid;grid-template-columns:7em 1fr 5.5em;gap:10px;align-items:center;font-size:13px;margin:3px 0}}
.bt{{display:flex;height:14px;background:var(--tint)}} .bi{{background:var(--red)}} .bu{{background:var(--ink)}} .bv{{color:var(--mute);white-space:nowrap}}
.key{{font-size:13px;color:var(--mute);margin-top:6px}} .key i{{display:inline-block;width:10px;height:10px;margin:0 4px 0 10px;vertical-align:-1px}}
table{{border-collapse:collapse;width:100%;font-size:14px}} th,td{{text-align:left;padding:6px 8px;border-bottom:1px solid var(--rule);vertical-align:top}} th{{font-size:12px;color:var(--mute)}}
td.n{{white-space:nowrap}} td.mk{{color:var(--red);font-weight:700;white-space:nowrap}}
.card{{border-bottom:1px solid var(--rule);padding:16px 0;break-inside:avoid-page}} .card.thin{{padding:10px 0}} .card.thin p{{color:var(--mute);font-size:14px}}
.mode{{color:var(--mute);font-size:13px}} .cf li::marker{{color:var(--red)}} .next{{margin-top:10px;background:var(--tint);padding:6px 10px}}
.small{{font-size:12.5px;color:var(--mute)}} code{{font-size:12.5px;background:var(--tint);padding:1px 4px}}
@media print{{main{{padding:0}} h2{{break-after:avoid}}}}
</style></head><body><main>
<h1>My study log</h1>
<p class="lede">History IAL · Britain WHI01/1D, Russia WHI02/1C · updated {e(d(today.isoformat()))}. Newest sessions first. Hours are the estimates recorded at the time.</p>
<div class="stats"><div><b>{e(hrs(total))}</b><span>study time logged</span></div><div><b>{e(hrs(t_ind))}</b><span>independent</span></div><div><b>{e(hrs(t_tut))}</b><span>tutor lessons</span></div><div><b>{len(sessions)}</b><span>sessions</span></div><div><b>{len(attempts)}</b><span>essays marked in the marker</span></div></div>
<div class="now"><b>Last recorded next step ({e(d(latest["date"]))}):</b> {e(latest.get("next",""))}<br><span class="small">The live continuation point is <code>99 Project Records/Shared Handover/CURRENT-STATUS.md</code>.</span></div>
<h2>Time by session</h2>{bars}<p class="key"><i style="background:var(--red)"></i>Independent<i style="background:var(--ink)"></i>Tutor</p>
<h2>All sessions at a glance</h2><table><thead><tr><th>Date</th><th>Subject</th><th>Time</th><th>Main focus</th></tr></thead><tbody>{rows}</tbody></table>
{marked}
<h2>Session by session: what I covered and what to carry forward</h2>{"".join(cards)}
<h2 style="break-before:page">Full detail of each session</h2><p class="small">Everything else recorded for each session: the work done, what it showed and how the time was recorded. Nothing has been removed from the record; it has only been moved out of the summary above. The earlier narrative version of this log is preserved in <code>99 Project Records/Working files/study-log-cleanup-20261204/before</code>.</p>{notes}
</main></body></html>"""

(FOLDER / f"{NAME}.html").write_text(page, encoding="utf-8")
print("HTML written:", len(sessions), "sessions,", len(attempts), "marked essays")

if "--no-pdf" not in sys.argv:
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page()
            pg.goto((FOLDER / f"{NAME}.html").as_uri()); pg.pdf(path=str(FOLDER / f"{NAME}.pdf"), format="A4", margin={"top": "14mm", "bottom": "14mm", "left": "12mm", "right": "12mm"}, print_background=True)
            b.close()
        print("PDF written")
    except Exception as ex:
        import subprocess, os
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
              "await p.goto(process.argv[1]);await p.pdf({path:process.argv[2],format:'A4',margin:{top:'14mm',bottom:'14mm',left:'12mm',right:'12mm'},printBackground:true});await b.close()})();")
        r = subprocess.run(["node", "-e", js, (FOLDER / f"{NAME}.html").as_uri(), str(FOLDER / f"{NAME}.pdf")], capture_output=True, text=True)
        print("PDF written with node" if r.returncode == 0 else f"PDF skipped: {ex}; {r.stderr[:200]}")
