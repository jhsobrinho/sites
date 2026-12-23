# -*- coding: utf-8 -*-
# Mede a razao de tags semanticas num post tipico (como o audit calcula)
import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

SEM = {'article','section','main','nav','header','footer','aside','figure','figcaption','time','address','details','summary','h1','h2','h3','h4','h5','h6','ul','ol','li','dl','dt','dd','blockquote','p','table','thead','tbody','tr','td','th','form','fieldset','label','button','a','img','video','audio','em','strong','b','i','mark','small','code','pre','abbr','cite','q','hr','br'}

# tentativa: o que o audit conta como "semantica"? provavelmente so tags estruturais
SEM_STRUCT = {'article','section','main','nav','header','footer','aside','figure','figcaption','time','address','details','summary'}

f = r'F:\projetos_novos\sites\algoritmovivo\public\blog\ia-para-autopecas.html'
s = open(f, encoding='utf-8').read()
tags = re.findall(r'<([a-zA-Z0-9]+)[\s>]', s)
total = len(tags)
struct = sum(1 for t in tags if t.lower() in SEM_STRUCT)
print(f'tags total={total} estruturais={struct} ratio={struct/total:.3f}')
from collections import Counter
print(Counter(t.lower() for t in tags).most_common(20))
