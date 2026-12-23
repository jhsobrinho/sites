# -*- coding: utf-8 -*-
import re, os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
for site in ['algoritmovivo','mavix']:
    d = rf'F:\projetos_novos\sites\{site}\public\blog'
    print('='*15, site)
    for f in sorted(os.listdir(d)):
        if not f.endswith('.html') or f == 'index.html': continue
        s = open(os.path.join(d,f), encoding='utf-8').read()
        t = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        title = re.sub(r'<[^>]+>','',t.group(1)).strip() if t else f
        print(f'  {f[:-5]:55s} | {title[:75]}')
