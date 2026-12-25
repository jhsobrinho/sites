# -*- coding: utf-8 -*-
import io, glob, re, os, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

files = glob.glob('algoritmovivo/public/lp/whatsapp/*/index.html') + \
        glob.glob('algoritmovivo/public/*/lp/whatsapp/*/index.html')
files = [f for f in files if '/lp/whatsapp/index' not in f.replace('\\','/')]
tot = bad = 0
badfiles = []
for f in files:
    h = io.open(f, encoding='utf-8').read()
    i = h.find('egmentos atendidos')
    if i < 0:
        continue
    seg = h[i:i+2200]
    links = re.findall(r'href="([a-zA-Z.]+/)"', seg)
    tot += 1
    child = [l for l in links if not l.startswith('..')]
    if child:
        bad += 1
        badfiles.append(f)
print('nichos com faixa de segmentos:', tot, '| com links-filho (bug):', bad)
for f in badfiles[:5]:
    print('  ', f)

# conta tambem instancias totais de links quebrados potenciais
n = 0
for f in badfiles:
    h = io.open(f, encoding='utf-8').read()
    i = h.find('egmentos atendidos')
    seg = h[i:i+2200]
    n += len([l for l in re.findall(r'href="([a-zA-Z.]+/)"', seg) if not l.startswith('..')])
print('links a corrigir:', n)
