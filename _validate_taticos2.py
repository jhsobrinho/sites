# -*- coding: utf-8 -*-
import re, json, sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
ROOT = r'F:\projetos_novos\sites'
SEM = {'header','nav','main','article','section','aside','footer','figure','time','mark','details','h1','h2','h3','h4','h5','h6'}
slugs = ['selo-verde-whatsapp','whatsapp-flows','templates-meta-whatsapp','api-oficial-vs-baileys']
allok = True
for site, dom in [('algoritmovivo','algoritmovivo.com.br'),('mavix','mavix-ai.com.br')]:
    idx = open(rf'{ROOT}\{site}\public\blog\index.html', encoding='utf-8').read()
    sm = open(rf'{ROOT}\{site}\public\sitemap.xml', encoding='utf-8').read()
    print(f'--- {site}: cards={idx.count("post-card\"")} sitemap={sm.count("<url>")}')
    for slug in slugs:
        s = open(rf'{ROOT}\{site}\public\blog\{slug}.html', encoding='utf-8').read()
        errs = []
        for ld in re.findall(r'application/ld\+json[^>]*>(.*?)</script>', s, re.S):
            try: json.loads(ld)
            except Exception as e: errs.append(f'jsonld:{e}')
        for t in ['article','section','nav','aside','header','main','footer','time','ul','ol','li','h2','div','p','a','details','summary']:
            o = len(re.findall(rf'<{t}[\s>]', s)); c = len(re.findall(rf'</{t}>', s))
            if o != c: errs.append(f'{t} {o}/{c}')
        tags = [t.lower() for t in re.findall(r'<([a-zA-Z0-9]+)[\s>]', s)]
        sem = sum(1 for t in tags if t in SEM)
        ratio = sem / (len(tags) - sem) if len(tags) - sem else 99
        if ratio < 0.10: errs.append(f'ratio={ratio:.3f}')
        if f'https://{dom}/blog/{slug}.html' not in s: errs.append('canonical')
        if f'{slug}.html' not in idx: errs.append('no-card')
        if f'{slug}.html' not in sm: errs.append('no-sitemap')
        for href in re.findall(r'href="([a-z0-9\-/]+\.html)"', s):
            if href.startswith('http'): continue
            t1 = os.path.join(ROOT, site, 'public', 'blog', href)
            t2 = os.path.join(ROOT, site, 'public', href)
            if not (os.path.exists(t1) or os.path.exists(t2)): errs.append(f'broken:{href}')
        print(f'  {slug}: {"OK" if not errs else "ERRS: "+"; ".join(errs)}')
        if errs: allok = False
print('ALL OK' if allok else 'HAS ERRS')
