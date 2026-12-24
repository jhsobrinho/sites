# -*- coding: utf-8 -*-
import re, json, sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
ROOT = r'F:\projetos_novos\sites\voipsimples\public'
SEM = {'header','nav','main','article','section','aside','footer','figure','time','mark','details','h1','h2','h3','h4','h5','h6','summary'}
allok = True
files = ['index.html','sobre.html','contato.html','privacidade.html','termos.html']
files += [f'artigos/{f}' for f in os.listdir(os.path.join(ROOT,'artigos'))]
for rel in files:
    s = open(os.path.join(ROOT, rel), encoding='utf-8').read()
    errs = []
    for ld in re.findall(r'application/ld\+json[^>]*>(.*?)</script>', s, re.S):
        try: json.loads(ld)
        except Exception as e: errs.append(f'jsonld:{e}')
    for t in ['article','section','nav','aside','header','main','footer','time','ul','ol','li','h1','h2','div','p','a','details','summary','details']:
        o = len(re.findall(rf'<{t}[\s>]', s)); c = len(re.findall(rf'</{t}>', s))
        if o != c: errs.append(f'{t} {o}/{c}')
    # links internos
    for href in re.findall(r'href="([^"#]+)"', s):
        if href.startswith('http') or href.startswith('mailto') or href.startswith('tel'): continue
        if href.startswith('//'): continue
        path = href.lstrip('/')
        if not os.path.exists(os.path.join(ROOT, path)) and not os.path.exists(os.path.join(ROOT,'artigos',path)):
            errs.append(f'broken:{href}')
    if 'https://noticias.voipsimples.com.br' not in s: errs.append('canonical?')
    tags = [t.lower() for t in re.findall(r'<([a-zA-Z0-9]+)[\s>]', s)]
    sem = sum(1 for t in tags if t in SEM)
    ratio = sem/(len(tags)-sem) if len(tags)-sem else 9
    if ratio < 0.10: errs.append(f'ratio={ratio:.2f}')
    status = 'OK' if not errs else 'ERRS: '+'; '.join(errs)
    print(f'  {rel}: {status}')
    if errs: allok = False
# check no links to our domains (anti-footprint)
print('--- footprint check: links pros nossos dominios')
for rel in files:
    s = open(os.path.join(ROOT, rel), encoding='utf-8').read()
    hits = re.findall(r'(algoritmovivo|mavix-ai)\.com\.br[^"\']*', s)
    if hits: print(f'  {rel}: {hits}')
print('ALL OK' if allok else 'HAS ERRS')
