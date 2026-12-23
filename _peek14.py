# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
s = open(r'F:\projetos_novos\sites\mavix\public\blog\golpe-atualizacao-falsa-whatsapp.html', encoding='utf-8').read()
i = s.find('</section>\n    </article>')
if i < 0: i = s.find('Perguntas frequentes')
print(s[i:i+2600])
