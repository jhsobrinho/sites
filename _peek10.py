# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
s = open(r'F:\projetos_novos\sites\mavix\public\blog\golpe-atualizacao-falsa-whatsapp.html', encoding='utf-8').read()
lines = s.split('\n')
# header/topbar + body wrappers e footer + scripts
i = s.find('<body')
print('=== BODY->page-head:', s[i:i+2600])
