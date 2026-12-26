# -*- coding: utf-8 -*-
import io, re, glob
bad = 0
files = (glob.glob('algoritmovivo/public/en/**/*.html', recursive=True)
         + glob.glob('algoritmovivo/public/es/**/*.html', recursive=True)
         + glob.glob('algoritmovivo/public/it/**/*.html', recursive=True)
         + glob.glob('algoritmovivo/public/pt/**/*.html', recursive=True)
         + glob.glob('algoritmovivo/public/fr/**/*.html', recursive=True))
for f in files:
    if '/solucoes/' in f.replace('\\', '/'):
        continue
    h = io.open(f, encoding='utf-8').read()
    for pat, tag in [(r'href="(\.\./)+solucoes/', 'RELPT'), (r'href="/solucoes/', 'ABSPT')]:
        if re.search(pat, h):
            print(tag + ':', f); bad += 1; break
print('leftovers:', bad)
