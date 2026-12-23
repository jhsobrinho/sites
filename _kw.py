# -*- coding: utf-8 -*-
import re, os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
d = r'F:\projetos_novos\sites\algoritmovivo\public\blog'
for f in sorted(os.listdir(d)):
    if not f.endswith('.html') or f == 'index.html': continue
    s = open(os.path.join(d,f), encoding='utf-8').read()
    t = re.search(r'<title[^>]*>(.*?)</title>', s, re.S)
    title = t.group(1).strip() if t else ''
    md = re.search(r'name="description" content="([^"]+)', s)
    desc = md.group(1) if md else ''
    kw = re.search(r'name="keywords" content="([^"]+)', s)
    print(f'{f[:-5]}')
    print(f'   title: {title[:90]}')
    if kw: print(f'   keywords meta: {kw.group(1)[:120]}')
    print(f'   desc: {desc[:110]}')
