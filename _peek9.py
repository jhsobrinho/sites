# -*- coding: utf-8 -*-
import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
s = open(r'F:\projetos_novos\sites\mavix\public\blog\golpe-atualizacao-falsa-whatsapp.html', encoding='utf-8').read()
print('=== HEAD (1-75):')
print('\n'.join(s.split('\n')[:75]))
