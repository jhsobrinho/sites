# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
s = open(r'F:\projetos_novos\sites\mavix\public\blog\golpe-atualizacao-falsa-whatsapp.html', encoding='utf-8').read()
i = s.find('</article>')
j = s.find('<footer')
print('=== entre article e footer:')
print(s[i:j+60])
k = s.find('GA4') if 'GA4' in s else s.find('window.MAVI')
print('=== tracking/footer tail:')
i2 = s.find('<footer')
print(s[i2:i2+4000])
