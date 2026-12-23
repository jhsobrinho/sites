# -*- coding: utf-8 -*-
# Mede ratio semantico REAL do audit (site_audit.py):
#   SEMANTIC_TAGS = header nav main article section aside footer figure time mark details h1-h6
#   ratio = sem / (all - sem)  >= 0.10   =>   sem >= all/11
import re, os, sys, io, math
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

SEM = {'header','nav','main','article','section','aside','footer','figure','time','mark','details',
       'h1','h2','h3','h4','h5','h6'}

for site in ['algoritmovivo','mavix']:
    pub = rf'F:\projetos_novos\sites\{site}\public'
    below = []
    for root,_,fs in os.walk(pub):
        for f in fs:
            if not f.endswith('.html') or f in ('404.html','admin.html'): continue
            s = open(os.path.join(root,f), encoding='utf-8').read()
            tags = [t.lower() for t in re.findall(r'<([a-zA-Z0-9]+)[\s>]', s)]
            total = len(tags)
            if not total: continue
            sem = sum(1 for t in tags if t in SEM)
            non = total - sem
            r = sem/non if non > 0 else 1.0
            if r < 0.10:
                rel = os.path.relpath(os.path.join(root,f), pub).replace(os.sep,'/')
                need = math.ceil(total/11 - sem)   # conversoes div->semantico (all nao muda)
                below.append((rel, total, sem, round(r,3), need))
    print(f'== {site}: {len(below)} paginas abaixo de 10%')
    for b in below[:60]: print('  ', b)
