import io, re, json
for p in [r'algoritmovivo\public\blog\golpe-atualizacao-falsa-whatsapp.html',
          r'algoritmovivo\public\blog\vender-pecas-no-whatsapp-com-ia.html',
          r'mavix\public\blog\vender-pecas-no-whatsapp-com-ia.html',
          r'mavix\public\blog\golpe-atualizacao-falsa-whatsapp.html']:
    s = io.open(p, encoding='utf-8').read()
    lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    types = []
    ok = True
    for x in lds:
        try:
            d = json.loads(x)
            types.append(d.get('@type', 'graph'))
        except Exception as e:
            ok = False
            types.append('ERRO:' + str(e)[:40])
    print(p, '| blocos:', len(lds), '| tipos:', types, '| details:', s.count('faq__item')//2)
