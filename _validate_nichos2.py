# -*- coding: utf-8 -*-
import re, json, sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
ROOT = r'F:\projetos_novos\sites'
SEM = {'header','nav','main','article','section','aside','footer','figure','time','mark','details','h1','h2','h3','h4','h5','h6'}
slugs = ['ia-para-farmacias','ia-para-transportadoras','ia-para-condominios','ia-para-oticas',
         'ia-para-escolas-de-idiomas','ia-para-moveis-planejados','ia-para-buffets-e-eventos']
bad_all = []
for site, dom in [('algoritmovivo','algoritmovivo.com.br'),('mavix','mavix-ai.com.br')]:
    idx = open(rf'{ROOT}\{site}\public\blog\index.html', encoding='utf-8').read()
    sm = open(rf'{ROOT}\{site}\public\sitemap.xml', encoding='utf-8').read()
    print(f'--- {site}: cards={idx.count("post-card\"")} sitemap_urls={sm.count("<url>")}')
    for slug in slugs:
        s = open(rf'{ROOT}\{site}\public\blog\{slug}.html', encoding='utf-8').read()
        errs = []
        for ld in re.findall(r'application/ld\+json[^>]*>(.*?)</script>', s, re.S):
            try: json.loads(ld)
            except Exception as e: errs.append(f'jsonld:{e}')
        for t in ['article','section','nav','aside','header','main','footer','time','ul','ol','li','h2','div','p','a']:
            o = len(re.findall(rf'<{t}[\s>]', s)); c = len(re.findall(rf'</{t}>', s))
            if o != c: errs.append(f'{t} {o}/{c}')
        tags = [t.lower() for t in re.findall(r'<([a-zA-Z0-9]+)[\s>]', s)]
        sem = sum(1 for t in tags if t in SEM)
        ratio = sem / (len(tags) - sem) if len(tags) - sem else 99
        if ratio < 0.10: errs.append(f'ratio={ratio:.3f}')
        if f'https://{dom}/blog/{slug}.html' not in s: errs.append('canonical')
        if f'{slug}.html' not in idx: errs.append('no-card')
        if f'{slug}.html' not in sm: errs.append('no-sitemap')
        # internal hrefs in body must exist
        for href in re.findall(r'href="([a-z0-9\-/]+\.html)"', s):
            if href.startswith('http'): continue
            target = os.path.join(ROOT, site, 'public', 'blog', href)
            if not os.path.exists(target):
                target2 = os.path.join(ROOT, site, 'public', href)
                if not os.path.exists(target2): errs.append(f'broken:{href}')
        status = 'OK' if not errs else 'ERRS: '+'; '.join(errs)
        print(f'  {slug}: {status}')
        bad_all += [(site, slug, errs)] if errs else []
print('ALL OK' if not bad_all else f'{len(bad_all)} with errs')
