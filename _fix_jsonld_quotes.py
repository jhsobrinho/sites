import io, re
p = r'mavix\public\blog\ia-para-autopecas.html'
s = io.open(p, encoding='utf-8').read()
s2 = s.replace('a Mavi responde "tem a peça?"', 'a Mavi responde \\"tem a peça?\\"')
io.open(p, 'w', encoding='utf-8').write(s2)
print(p, 'fixed' if s2 != s else 'NAO ACHOU')
