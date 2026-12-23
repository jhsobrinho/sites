# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
s = open(r'F:\projetos_novos\sites\algoritmovivo\public\blog\index.html', encoding='utf-8').read()
print('cards algo:', s.count('post-card"'))
i = s.find('cliente-nao-responde'); print(s[i-120:i+200])
sm = open(r'F:\projetos_novos\sites\algoritmovivo\public\sitemap.xml', encoding='utf-8').read()
print('sitemap urls:', sm.count('<loc>'))
sm2 = open(r'F:\projetos_novos\sites\mavix\public\sitemap.xml', encoding='utf-8').read()
print('sitemap mavix urls:', sm2.count('<loc>'))
s2 = open(r'F:\projetos_novos\sites\algoritmovivo\public\blog\ia-para-oficinas-mecanicas.html', encoding='utf-8').read()
i = s2.find('article-body'); print('--- post algo:'); print(s2[i:i+500])
s3 = open(r'F:\projetos_novos\sites\mavix\public\blog\ia-para-oficinas-mecanicas.html', encoding='utf-8').read()
i = s3.find('servico-prose'); print('--- post mavix:'); print(s3[i:i+400])
