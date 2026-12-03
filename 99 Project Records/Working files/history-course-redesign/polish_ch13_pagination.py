from pathlib import Path
w=Path(__file__).resolve().parent
p=w/'codex-drafts/ch13-women.html';s=p.read_text(encoding='utf-8');old='<section class="endnotes wide"><h2>Sources and notes</h2><p>';assert old in s;s=s.replace(old,'<section class="endnotes wide"><h2>Sources and notes</h2><p style="break-inside:avoid">',1);p.write_text(s,encoding='utf-8')
p=w/'codex-companions/ch13-body.html';s=p.read_text(encoding='utf-8');old='<section class="part pb essay">';assert old in s;s=s.replace(old,'<section class="part essay">',1);p.write_text(s,encoding='utf-8')
