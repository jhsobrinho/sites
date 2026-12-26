# -*- coding: utf-8 -*-
import io, re, glob, os
bad = 0
for f in glob.glob('algoritmovivo/public/*/solucoes/*.html'):
    loc = f.replace('\\', '/').split('/')[2]
    h = io.open(f, encoding='utf-8').read()
    for m in re.finditer(r'href="([^"]+)"', h):
        u = m.group(1)
        if u.startswith('../') and 'assets/' not in u:
            print('RELBAD', f, u); bad += 1
        if '/solucoes/' in u and u.startswith('/') and ('/' + loc + '/solucoes/') not in u:
            print('XLOCALE', f, u); bad += 1
    for m in re.finditer(r'href="([a-z0-9-]+\.html)"', h):
        tgt = os.path.join(os.path.dirname(f), m.group(1))
        if not os.path.exists(tgt):
            print('MISSING', f, m.group(1)); bad += 1
    # tags balance basicas
    if h.count('<article') != h.count('</article>'):
        print('ARTICLE UNBALANCED', f); bad += 1
    if '<nav__lang' in h or 'nav__lang' not in h:
        pass
print('bad:', bad)
