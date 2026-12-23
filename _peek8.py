# -*- coding: utf-8 -*-
import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
s = open(r'F:\projetos_novos\sites\algoritmovivo\public\blog\index.html', encoding='utf-8').read()
# pega 2 cards pra ver a estrutura
cards = re.findall(r'<a class="post-card[^"]*"[^>]*>.*?</a>', s, re.S)
print('cards:', len(cards))
if cards:
    print('--- ultimo card:')
    print(cards[-1])
    print('--- primeiro card:')
    print(cards[0])
sm = open(r'F:\projetos_novos\sites\algoritmovivo\public\sitemap.xml', encoding='utf-8').read()
i = sm.find('golpe')
print('--- sitemap entry:')
print(sm[i-200:i+200])
