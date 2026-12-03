from pathlib import Path
w = Path(__file__).resolve().parent / 'codex-russia'
p = w / 'ch02-reading.html'
s = p.read_text(encoding='utf-8')
assert s.count('<section class="endnotes wide pb">') == 1
p.write_text(s.replace('<section class="endnotes wide pb">', '<section class="endnotes wide">'), encoding='utf-8')
p = w / 'ch02-companion.html'
s = p.read_text(encoding='utf-8')
old = '<section class="part"><div class="kicker">Authored question'
assert s.count(old) == 1
p.write_text(s.replace(old, '<section class="part pb"><div class="kicker">Authored question', 1), encoding='utf-8')
print('Kept essay opener together; flowed sources after conclusion.')
