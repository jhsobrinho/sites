import io, re, json
for site in ['algoritmovivo','mavix']:
    for sl in ['vender-pecas-no-whatsapp-com-ia','cobranca-automatica-para-contadores','automacao-de-marketing-imobiliario']:
        p = r'F:\projetos_novos\sites\\'+site+r'\public\blog\\'+sl+'.html'
        s = io.open(p, encoding='utf-8').read()
        n = 0
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            json.loads(m.group(1)); n += 1
        print(site, sl, n, 'ld+json blocks ok')
