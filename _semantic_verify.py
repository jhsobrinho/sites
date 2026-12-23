# -*- coding: utf-8 -*-
# Verifica: 1) ratio >=10% em todas as paginas  2) tags semanticas balanceadas (open==close)
import re, os, sys, io
from collections import Counter
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

SEM = {'header','nav','main','article','section','aside','footer','figure','time','mark','details',
       'h1','h2','h3','h4','h5','h6'}
SEM_TAGS = ['header','nav','main','article','section','aside','footer','figure','time','mark','details']

below, unbal, total_files = [], [], 0
for site in ['algoritmovivo','mavix']:
    pub = rf'F:\projetos_novos\sites\{site}\public'
    for root,_,fs in os.walk(pub):
        for f in fs:
            if not f.endswith('.html') or f in ('404.html','admin.html','google3a3bd6ad4b521e66.html'): continue
            path = os.path.join(root,f)
            s = open(path, encoding='utf-8').read()
            total_files += 1
            tags = [t.lower() for t in re.findall(r'<([a-zA-Z0-9]+)[\s>]', s)]
            total = len(tags); sem = sum(1 for t in tags if t in SEM)
            if sem/(total-sem) < 0.10:
                below.append((site, os.path.relpath(path,pub), round(sem/(total-sem),3)))
            for t in SEM_TAGS:
                o = len(re.findall(r'<'+t+r'[\s>]', s)); c = s.count('</'+t+'>')
                if o != c:
                    unbal.append((site, os.path.relpath(path,pub), t, o, c))
print('arquivos:', total_files)
print('abaixo de 10%:', len(below))
for b in below: print('  ', b)
print('tags desbalanceadas:', len(unbal))
for u in unbal[:30]: print('  ', u)
