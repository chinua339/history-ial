from pathlib import Path
from bs4 import BeautifulSoup
import json, re

WORK = Path(__file__).resolve().parent
BEFORE = WORK.parent / 'previous-releases/russia-before-developed-points-20261107/course'

def normal(tag):
    return re.sub(r'\s+', ' ', tag.get_text(' ', strip=True)).strip()

def read(path):
    soup = BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')
    for el in soup.select('style,script,[data-format-lead]'):
        el.decompose()
    return soup

results = []
for path in sorted((WORK / 'staged').glob('*.html')):
    if path.name[:2] not in ('02', '03', '04', '05'):
        continue
    old, new = read(BEFORE / path.name), read(path)
    checks = {'all_text_in_original_order': normal(old) == normal(new)}
    for label, selector in [('paragraphs', 'p'), ('headings', 'h1,h2,h3,h4'), ('asides', 'aside'), ('tables', 'table'), ('superscripts', 'sup')]:
        checks[label] = [normal(x) for x in old.select(selector)] == [normal(x) for x in new.select(selector)]
    checks['links'] = [(normal(x), x.get('href')) for x in old.select('a')] == [(normal(x), x.get('href')) for x in new.select('a')]
    model_heads = [h for h in new.select('h2,h3,h4') if normal(h).lower() in ('model introduction', 'weighted conclusion')]
    checks['models_remain_prose'] = all(h.find_next_sibling().name == 'p' and h.find_next_sibling().find_parent('li') is None for h in model_heads)
    results.append({'file': path.name, 'checks': checks, 'passed': all(checks.values()), 'original_paragraphs': len(old.select('p')), 'model_prose_blocks': len(model_heads)})

assert len(results) == 8
out = WORK / 'CROSS-REVIEW-02-05-retention.json'
out.write_text(json.dumps(results, indent=2), encoding='utf-8')
for result in results:
    print(result['file'], result['passed'], result['checks'])
assert all(r['passed'] for r in results)
