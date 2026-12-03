import sys, glob, os, re, importlib.util
d = sys.argv[1]
html = open('template/head.html').read() + ''.join(open(f).read() for f in sorted(glob.glob(f'{d}/body*.html'))) + '</body></html>'
fp = f'{d}/figs.py'
if os.path.exists(fp):
    spec = importlib.util.spec_from_file_location('figs', fp); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    html = re.sub(r'\{\{FIG:(\w+)\}\}', lambda k: getattr(m, k.group(1)), html)
open(f'{d}/{os.path.basename(d)}.html', 'w').write(html)
