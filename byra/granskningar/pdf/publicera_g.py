"""Lägger en granskning som webbsida på fullthusbyra.se/g/<slug>/ (ej indexerad av Google).
Kör: python3 publicera_g.py <slug> [<slug> ...]   (kör pdfgen.py först så att <slug>.html finns)"""
import sys
from pathlib import Path
HERE = Path(__file__).parent
UT = HERE.parent.parent / 'hemsida' / 'publicera' / 'g'
for slug in sys.argv[1:]:
    html = (HERE / f'{slug}.html').read_text(encoding='utf-8')
    extra = ('<meta name="robots" content="noindex, nofollow">\n'
             '<meta name="viewport" content="width=820">\n'
             '<style>@media screen{body{background:#e9e6df}.page{margin:16px auto;box-shadow:0 2px 12px rgba(0,0,0,.12)}}</style>\n')
    html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + extra, 1)
    d = UT / slug; d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(html, encoding='utf-8')
    print('ok', f'https://fullthusbyra.se/g/{slug}/')
