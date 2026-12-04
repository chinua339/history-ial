"""Build questions.json for the recall quiz from the two evidence banks plus questions_src.py.

Usage: python3 build.py <britain entries.json> <russia entries.json> <usa entries.json> <superpowers entries.json> <out questions.json>
Core facts (ids like BK01, RK01, UK01, SK01) live in the banks with a "topic" field; their questions are in core_src.py.
To update: add cards to the banks, add question lines to questions_src.py, rerun, republish questions.json.
"""
import json, sys, collections, importlib.util, os, datetime

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("qs", os.path.join(here, "questions_src.py"))
qs = importlib.util.module_from_spec(spec); spec.loader.exec_module(qs)
spec2 = importlib.util.spec_from_file_location("core", os.path.join(here, "core_src.py"))
core = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(core)

TOPICS = {
    "background": ("Britain", "Before 1964"), "conservatives": ("Britain", "Before 1964"), "labour": ("Britain", "Before 1964"),
    "governing": ("Britain", "Wilson in power 1964–66"), "cabinet": ("Britain", "Wilson in power 1964–66"),
    "election1966": ("Britain", "Wilson in power 1964–66"), "clarifications": ("Britain", "Wilson in power 1964–66"),
    "social": ("Britain", "Wilson in power 1964–66"),
    "economy": ("Britain", "Economy 1964–70"), "modernisation": ("Britain", "Economy 1964–70"),
    "crises": ("Britain", "Economy 1964–70"), "recovery": ("Britain", "Economy 1964–70"),
    "unionreform": ("Britain", "Union reform 1968–69"),
    "reforms1960s": ("Britain", "Permissive society"), "censorship-recall": ("Britain", "Permissive society"),
    "world1970": ("Britain", "World role and 1970"),
    "heath1974": ("Britain", "Heath 1970–74"), "heath-social": ("Britain", "Heath 1970–74"),
    "labour1974": ("Britain", "Wilson and Callaghan 1974–78"),
    "europe-imf": ("Britain", "Referendum and IMF 1974–77"),
    "background_R": ("Russia", "1917"), "ideas": ("Russia", "1917"), "revolutions": ("Russia", "1917"),
    "government": ("Russia", "Bolshevik power 1917–18"), "assembly": ("Russia", "Bolshevik power 1917–18"),
    "peace": ("Russia", "Bolshevik power 1917–18"),
    "lenin-control": ("Russia", "Lenin’s control 1918–24"), "stalin": ("Russia", "Stalin 1924–53"),
    "khrushchev": ("Russia", "Khrushchev"), "education": ("Russia", "Education 1917–85"),
    "overview": ("Russia", "Gorbachev to 1991 (overview)"),
}

UNIT_OF = {"B": "Britain", "R": "Russia", "U": "USA", "S": "Superpowers"}
def load(path, prefix):
    out = {}
    for e in json.load(open(path, encoding="utf8"))["entries"]:
        if e.get("core"):
            unit, topic = UNIT_OF[prefix], e["topic"]
        else:
            sec = e["section"] + ("_R" if prefix == "R" and e["section"] == "background" else "")
            unit, topic = TOPICS[sec]
        out[e["id"]] = dict(unit=unit, topic=topic, date=e["date"], title=e["title"],
                            evidence=e["evidence"], use=e["use"], limit=e["limit"])
        if e.get("core"): out[e["id"]]["core"] = True
    return out

cards = {}
for path, prefix in zip(sys.argv[1:5], "BRUS"): cards.update(load(path, prefix))
OUT = sys.argv[5]

questions, errs, seen = [], [], set()
counter = collections.Counter()
for q in qs.Q + core.Q:
    c = cards.get(q["card"])
    if not c: errs.append(f"unknown card {q['card']}"); continue
    key = (q["card"], q["q"], q["kind"])
    if key in seen: errs.append(f"duplicate {key}")
    seen.add(key)
    counter[q["card"]] += 1
    qid = f"{q['card']}-{counter[q['card']]}"
    item = dict(id=qid, card=q["card"], unit=c["unit"], topic=c["topic"], kind=q["kind"], q=q["q"], a=q["a"])
    if q["kind"] != "year":
        if len(q["wrong"]) != 3: errs.append(f"{qid}: needs 3 wrong options")
        if str(q["a"]) in map(str, q["wrong"]): errs.append(f"{qid}: answer among wrong options")
        item["wrong"] = q["wrong"]
    if q["kind"] == "name": item["accept"] = q["accept"] or [str(q["a"]).lower()]
    if q.get("unit"): item["unitLabel"] = q["unit"]
    if q.get("src"): item["src"] = q["src"]
    questions.append(item)

if errs:
    print("\n".join(errs)); sys.exit(1)

# Topic order: bank order, with each unit's core topics slotted in chronologically.
ORDER = {
    "Britain": ["Before 1964", "Wilson in power 1964–66", "Economy 1964–70", "Union reform 1968–69", "Permissive society",
                "World role and 1970", "Heath 1970–74", "Northern Ireland 1968–79", "Wilson and Callaghan 1974–78",
                "Referendum and IMF 1974–77", "Labour’s fall 1977–79", "Thatcher at home 1979–90", "Unions and the miners 1979–86",
                "Thatcher abroad 1979–90", "Elections and fall 1981–90", "Society: women, education, crime, culture"],
    "Russia": ["1917", "Bolshevik power 1917–18", "Lenin’s control 1918–24", "Economy 1917–28", "Stalin 1924–53",
               "Stalin’s economy 1928–53", "Khrushchev", "Government 1957–82", "Economy 1953–91", "Culture 1917–64",
               "Religion and dissent", "Women, family and work", "Education 1917–85", "Gorbachev to 1991 (overview)"],
}
topics = []
for c in cards.values():
    if (c["unit"], c["topic"]) not in topics: topics.append((c["unit"], c["topic"]))
def rank(ut):
    u, t = ut; units = ["Britain", "Russia", "USA", "Superpowers"]
    order = ORDER.get(u, [])
    return (units.index(u), order.index(t) if t in order else 100 + first_seen.index(ut))
first_seen = list(topics)
topics.sort(key=rank)
used = {q["card"] for q in questions}
data = dict(
    updated=datetime.date.today().isoformat(),
    topics=[dict(unit=u, topic=t) for u, t in topics],
    cards={k: v for k, v in cards.items() if k in used},
    questions=questions,
)
json.dump(data, open(OUT, "w", encoding="utf8"), ensure_ascii=False, indent=0)
kinds = collections.Counter(q["kind"] for q in questions)
units = collections.Counter(q["unit"] for q in questions)
print(len(questions), "questions", dict(units), dict(kinds))
print("cards with no question:", sorted(set(cards) - used, key=lambda s: (s[0], int(s[1:]))))
