# -*- coding: utf-8 -*-
# Corrige links irmaos nas LPs de nicho: href="<nicho>/" -> href="../<nicho>/"
# (a faixa "Segmentos atendidos" usa links filhos que so resolvem na LP-mae)
import io, glob, re, sys, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

NICHES = ['clinicas','advocacia','contabilidade','taxi','vestuario','construcao',
          'revendas','farmacias','academias','imobiliarias','educacao','provedores','turismo']
RX = re.compile(r'href="(' + '|'.join(NICHES) + r')/"')

files = set(glob.glob('algoritmovivo/public/lp/whatsapp/*/index.html')) | \
        set(glob.glob('algoritmovivo/public/*/lp/whatsapp/*/index.html'))
files = sorted(f for f in files
               if '/lp/whatsapp/index.html' not in f.replace('\\','/')
               and f.replace('\\','/').split('/')[-2] in NICHES)
tot_links = 0
for f in files:
    h = io.open(f, encoding='utf-8').read()
    n = len(RX.findall(h))
    if n:
        h2 = RX.sub(r'href="../\1/"', h)
        io.open(f, 'w', encoding='utf-8', newline='\n').write(h2)
        tot_links += n
        print('FIX', n, f.replace('\\','/'))
print('arquivos:', len(files), '| links corrigidos:', tot_links)
