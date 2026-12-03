from pathlib import Path
import hashlib
import json
import shutil

root = Path(__file__).resolve().parents[2]
course = root / '04 Revision Booklets/Britain/Rebuilt teaching course'
work = root / 'work/history-course-redesign/section02-bullets-20261106'
archive = root / 'work/history-course-redesign/previous-releases/ch01-before-section02-bullets-20261106'
stem = '01 - The Britain Wilson inherited'
work.mkdir(exist_ok=True)
archive.mkdir(exist_ok=True)
hashes = {}
for suffix in ('.html', '.pdf', '.build.json'):
    original = course / (stem + suffix)
    saved = archive / original.name
    if saved.exists():
        raise RuntimeError('Archive already exists; do not overwrite a preserved version')
    shutil.copy2(original, saved)
    hashes[original.name] = hashlib.sha256(original.read_bytes()).hexdigest()
(work / 'original-hashes.json').write_text(json.dumps(hashes, indent=2), encoding='utf-8')
shutil.copytree(course / 'assets', work / 'assets', dirs_exist_ok=True)
source = (course / (stem + '.html')).read_text(encoding='utf-8')
start = source.index('<!-- ============ 2. POST-WAR SETTLEMENT ============ -->')
end = source.index('<!-- ============ 3. AFFLUENCE ============ -->')
section = '''<!-- ============ 2. POST-WAR SETTLEMENT ============ -->
<h2><span class="no">2</span>The post-war settlement</h2>
<p class="ctx">Background · 1945–1951, and why it still shaped politics in 1964</p>

<aside class="gloss"><b>Welfare state</b>State provision of health care, pensions, unemployment and sickness benefit and other support “from the cradle to the grave”.</aside>
<aside class="gloss"><b>Nationalisation</b>Taking an industry into public ownership, run by a state board rather than private shareholders.</aside>

<p>After the Second World War, voters elected a Labour government under Clement Attlee with a huge majority (1945). Having lived through the mass unemployment of the 1930s and the shared sacrifice of the war, many people wanted the state to guarantee security.</p>

<ul class="settlement-points">
<li><b>Welfare state:</b> Attlee’s government built the welfare state, including the National Health Service (1948), free at the point of use.</li>
<li><b>Nationalisation:</b> the state bought major industries and ran them through public boards instead of private owners. Coal (1947) and the railways (1948) are examples.</li>
<li><b>Full employment:</b> above all, post-war governments promised a job for almost everyone who wanted one. They believed government could achieve this by managing demand in the economy, raising or lowering taxes and spending to keep it growing steadily. This approach is often linked to the economist John Maynard Keynes.</li>
</ul>

<p>When the Conservatives returned to power in 1951, they did not tear this up. They kept the NHS, the welfare state, most nationalised industries and the goal of full employment.</p>

<aside class="gloss"><b>Mixed economy</b>An economy where some industries are state-owned and most are privately owned.</aside>
<aside class="gloss red"><b>“Consensus”</b>Historians’ word for the broad agreement between the two main parties on these aims. It is a useful label, but the parties still argued fiercely over details.</aside>

<ul class="settlement-points">
<li><b>Mixed economy:</b> some big industries were state-owned, but most businesses remained private.</li>
<li><b>Working with trade unions:</b> Britain had powerful trade unions, organisations of workers that bargain with employers over pay and conditions and can call strikes. Governments of both parties preferred to work with the unions rather than fight them.</li>
</ul>

<p>This shared ground is called the <b>post-war consensus</b>. It matters for 1964 because the election was not a contest between two completely different systems. Voters were asking which party could run the same kind of Britain better, and Wilson’s pitch was that Labour could make it more modern and efficient.</p>

'''
updated = source[:start] + section + source[end:]
style = '''<style>
/* Section 2: developed teaching points, requested 6 November 2026. */
.settlement-points{margin:0 0 3.4mm;padding-left:5.5mm}
.settlement-points li{padding-left:.7mm;margin:0 0 3.4mm;break-inside:avoid}
</style>'''
updated = updated.replace('</head>', style + '</head>', 1)
(work / (stem + '.html')).write_text(updated, encoding='utf-8')
print(json.dumps({'candidate': str(work), 'preserved': str(archive)}, indent=2))
