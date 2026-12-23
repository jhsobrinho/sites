import io, re, json
s = io.open(r'algoritmovivo\public\blog\ia-para-autopecas.html', encoding='utf-8').read()
for i, x in enumerate(re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)):
    try:
        json.loads(x)
        print(i, 'OK')
    except Exception as e:
        print(i, 'ERRO', e)
        print(x[:500])
