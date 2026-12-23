# -*- coding: utf-8 -*-
import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from collections import Counter

for label, path in [
    ('sol-agentes', r'F:\projetos_novos\sites\algoritmovivo\public\solucoes\agentes-de-ia.html'),
    ('blogidx-en', r'F:\projetos_novos\sites\algoritmovivo\public\en\blog\index.html'),
    ('calc-algo', r'F:\projetos_novos\sites\algoritmovivo\public\calculadora.html'),
    ('calc-mavix', r'F:\projetos_novos\sites\mavix\public\calculadora.html'),
]:
    s = open(path, encoding='utf-8').read()
    print('='*14, label)
    print('divs:', Counter(re.findall(r'<div class="([^"]+)"', s)).most_common(18))
