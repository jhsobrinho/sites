# -*- coding: utf-8 -*-
# Valida os 22 posts novos: JSON-LD parse, tags semanticas balanceadas, ratio >=10%, h1/desc/canonical
import re, os, json, sys, io, math
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from _postdata import POSTS_ALGO
from _postdata_mavix import POSTS_MAVIX

SEM = {'header','nav','main','article','section','aside','footer','figure','time','mark','details',
       'h1','h2','h3','h4','h5','h6'}
SEM_TAGS = list(SEM)

slugs = [p['slug'] for p in POSTS_ALGO]
probs = []
for site, dom in [('algoritmovivo','algoritmovivo.com.br'), ('mavix','mavix-ai.com.br')]:
    for slug in slugs:
        path = rf'F:\projetos_novos\sites\{site}\public\blog\{slug}.html'
        if not os.path.exists(path):
            probs.append((site,slug,'arquivo ausente')); continue
        s = open(path, encoding='utf-8').read()
        # JSON-LD parse
        for j, m in enumerate(re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)):
            try: json.loads(m.group(1))
            except Exception as e: probs.append((site,slug,f'jsonld[{j}] quebrado: {e}'))
        # canonical
        if f'https://{dom}/blog/{slug}.html' not in s: probs.append((site,slug,'canonical errado'))
        # h1
        if s.count('<h1') != 1: probs.append((site,slug,f'h1 count={s.count("<h1")}'))
        # tags balanceadas
        for t in SEM_TAGS:
            o = len(re.findall(r'<'+t+r'[\s>]', s)); c = s.count('</'+t+'>')
            if o != c: probs.append((site,slug,f'<{t}> {o}abre/{c}fecha'))
        # semantic ratio
        tags = [t.lower() for t in re.findall(r'<([a-zA-Z0-9]+)[\s>]', s)]
        sem = sum(1 for t in tags if t in SEM)
        r = sem/(len(tags)-sem)
        if r < 0.10: probs.append((site,slug,f'ratio {r:.3f}'))
        # faq
        if s.count('faq__item') != 4*2: probs.append((site,slug,f'faq items={s.count("faq__item")}'))  # 4 items x2 (html+class twice?) — na verdade details abre+fecha: count('faq__item')=4

print('problemas:', len(probs))
for p in probs: print('  ', p)
