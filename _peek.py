# -*- coding: utf-8 -*-
import re
s = open(r'F:\projetos_novos\sites\algoritmovivo\public\blog\ia-para-autopecas.html', encoding='utf-8').read()
i = s.find('servico-cta')
print('servico-cta:', s[i-50:i+400] if i>=0 else 'ausente')
i2 = s.find('class="related"')
print('related:', 'sim' if i2>=0 else 'nao')
if i2>=0: print(s[i2-60:i2+500])
i3 = s.find('margin-top:36px')
print('sobre ctx:', s[i3-60:i3+80] if i3>=0 else 'nao')
