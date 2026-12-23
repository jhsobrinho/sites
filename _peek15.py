# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
s = open(r'F:\projetos_novos\sites\mavix\public\blog\vender-pecas-no-whatsapp-com-ia.html', encoding='utf-8').read()
print('servico-cta:', 'servico-cta' in s, '| related:', 'class="related"' in s, '| Sobre:', 'Sobre' in s)
i = s.find('Perguntas frequentes')
print(s[i-1500:i])
