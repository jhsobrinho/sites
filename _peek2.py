# -*- coding: utf-8 -*-
import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

for label, path in [
    ('calc-inad', r'F:\projetos_novos\sites\algoritmovivo\public\ferramentas\calculadora-de-inadimplencia\index.html'),
    ('msg-conf',  r'F:\projetos_novos\sites\algoritmovivo\public\ferramentas\gerador-de-mensagem-de-confirmacao\index.html'),
    ('megazap',   r'F:\projetos_novos\sites\mavix\public\blog\alternativa-ao-megazap.html'),
    ('algo-idx',  r'F:\projetos_novos\sites\algoritmovivo\public\index.html'),
]:
    s = open(path, encoding='utf-8').read()
    print('='*10, label)
    # blocos genericos candidatos
    for pat in [r'<div class="[^"]*tool[^"]*"', r'<div class="[^"]*faq[^"]*"', r'<div class="[^"]*related[^"]*"',
                r'<div class="[^"]*servico-cta[^"]*"', r'<div class="[^"]*prose[^"]*"', r'<form', r'<article',
                r'<section', r'<main', r'<nav', r'<aside', r'<time']:
        n = len(re.findall(pat, s))
        if n: print(' ', pat, 'x', n)
    # divs de classe frequentes (candidatos a semantico)
    divs = re.findall(r'<div class="([^"]+)"', s)
    from collections import Counter
    print('  divs:', Counter(divs).most_common(12))
