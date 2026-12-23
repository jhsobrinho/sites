# -*- coding: utf-8 -*-
import re, json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
ROOT = r'F:\projetos_novos\sites'
SEM = {'header','nav','main','article','section','aside','footer','figure','time','mark','details','h1','h2','h3','h4','h5','h6'}
for site, dom in [('algoritmovivo','algoritmovivo.com.br'),('mavix','mavix-ai.com.br')]:
    path = rf'{ROOT}\{site}\public\blog\atendimento-omnichannel.html'
    s = open(path, encoding='utf-8').read()
    lds = re.findall(r'application/ld\+json[^>]*>(.*?)</script>', s, re.S)
    for ld in lds: json.loads(ld)
    # balanced check on key tags
    bad = []
    for t in ['article','section','nav','aside','header','main','footer','time','ul','ol','li','h2']:
        o = len(re.findall(rf'<{t}[\s>]', s)); c = len(re.findall(rf'</{t}>', s))
        if o != c: bad.append(f'{t}:{o}/{c}')
    tags = [t.lower() for t in re.findall(r'<([a-zA-Z0-9]+)[\s>]', s)]
    sem = sum(1 for t in tags if t in SEM)
    ratio = sem / (len(tags) - sem) if len(tags) - sem else 99
    canon = f'https://{dom}/blog/atendimento-omnichannel.html' in s
    idx = open(rf'{ROOT}\{site}\public\blog\index.html', encoding='utf-8').read()
    cards = idx.count('class="post-card"')
    has_card = 'atendimento-omnichannel.html' in idx
    sm = open(rf'{ROOT}\{site}\public\sitemap.xml', encoding='utf-8').read()
    in_sm = 'atendimento-omnichannel.html' in sm
    print(f'{site}: jsonld={len(lds)}ok ratio={ratio:.3f} canon={canon} cards={cards} card={has_card} sitemap={in_sm} unbalanced={bad or "none"}')
