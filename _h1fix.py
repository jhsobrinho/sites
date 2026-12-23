import io, re
SITES = r'F:\projetos_novos\sites'
# H1s unicos por nicho (aplica nos 2 sites - mavix tem mesmos H1s portados)
h1_new = {
 'farmacias':   ('Quantos atendimentos no balcão','você perdeu hoje?'),
 'imobiliarias':('Quantas visitas','você perdeu hoje?'),
 'revendas':    ('Quantas propostas','você perdeu hoje?'),
}
for site in ['algoritmovivo','mavix']:
    for niche, (span, rest) in h1_new.items():
        p = SITES + '\\' + site + r'\public\lp\whatsapp\\' + niche + r'\index.html'
        s = io.open(p, encoding='utf-8').read()
        s2 = re.sub(r'<h1 class="hero__title"><span class="grad">[^<]*</span>[^<]*</h1>',
                    '<h1 class="hero__title"><span class="grad">'+span+'</span> '+rest+'</h1>', s, count=1)
        if s2 != s:
            io.open(p,'w',encoding='utf-8',newline='').write(s2)
            print(site, niche, 'H1 ok')
        else:
            print(site, niche, 'H1 NAO CASOU')
