from pathlib import Path
root = Path(__file__).resolve().parent
p = root / 'codex-drafts/ch11-world.html'
s = p.read_text(encoding='utf-8')
s = s.replace('<section class="endnotes pb">', '<section class="endnotes">')
s = s.replace('European Parliament, <a href="https://www.europarl.europa.eu/summits/luxembourg2/lux2_en.pdf">Single European Act provisions</a>, internal-market deadline and voting changes.', 'Geoffrey Howe, <a href="https://api.parliament.uk/historic-hansard/commons/1986/mar/05/european-community">Commons statement, 5 March 1986</a>, the Act’s 31 December 1992 internal-market deadline and extension of majority voting. This checks the contemporary provisions; the government’s claims about their benefits remain arguments to assess.')
s = s.replace('Geoffrey Howe, <a href="https://api.parliament.uk/historic-hansard/commons/1986/mar/05/european-community">', 'Lynda Chalker, <a href="https://api.parliament.uk/historic-hansard/commons/1986/mar/05/european-community">')
p.write_text(s, encoding='utf-8')
p = root / 'codex-companions/ch11-body.html'
s = p.read_text(encoding='utf-8')
s = s.replace('<section class="part pb">', '<section class="part">', 1)
p.write_text(s, encoding='utf-8')
