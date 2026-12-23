import io, re, os, json

SITES = r'F:\projetos_novos\sites'

NICHES = [('clinicas','Clínicas'),('advocacia','Advocacia'),('contabilidade','Contabilidade'),
          ('taxi','Táxi e apps'),('vestuario','Vestuário'),('construcao','Construção'),
          ('farmacias','Farmácias'),('revendas','Revendas'),('academias','Academias'),
          ('educacao','Educação'),('imobiliarias','Imobiliárias'),('provedores','Provedores')]

def segments_strip(prefix, self_niche=None, brand=''):
    links = []
    for slug, label in NICHES:
        if slug == self_niche:
            links.append('<b style="color:var(--teal)">'+label+'</b>')
        else:
            links.append('<a href="'+prefix+slug+'/" style="color:var(--muted);text-decoration:none">'+label+'</a>')
    return ('<section aria-label="Segmentos atendidos" style="padding:0 0 30px;text-align:center">'
            '<div class="container"><p style="font-size:13px;color:var(--muted);margin:0">'
            '<b style="color:var(--ink)">Segmentos atendidos:</b> ' + ' · '.join(links) + '</p></div></section>\n  ')

n_lp = 0
for site in ['algoritmovivo','mavix']:
    # LP raiz: depth /lp/whatsapp/ -> niches relative 'clinicas/'
    p = SITES + '\\' + site + r'\public\lp\whatsapp\index.html'
    s = io.open(p, encoding='utf-8').read()
    if 'Segmentos atendidos' not in s:
        s = s.replace('  <footer class="footer">', segments_strip('', None) + '<footer class="footer">', 1)
        io.open(p,'w',encoding='utf-8',newline='').write(s); n_lp += 1
    # niches: /lp/whatsapp/<n>/ -> '../<n>/'
    for slug, _ in NICHES:
        p = SITES + '\\' + site + r'\public\lp\whatsapp\\' + slug + r'\index.html'
        if not os.path.exists(p): continue
        s = io.open(p, encoding='utf-8').read()
        if 'Segmentos atendidos' not in s:
            s = s.replace('  <footer class="footer">', segments_strip('../', slug) + '<footer class="footer">', 1)
            io.open(p,'w',encoding='utf-8',newline='').write(s); n_lp += 1
    # es LP: /es/lp/whatsapp/ -> '../../../lp/whatsapp/<n>/'
    p = SITES + '\\' + site + r'\public\es\lp\whatsapp\index.html'
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8').read()
        if 'Segmentos atendidos' not in s:
            strip = ('<section aria-label="Segmentos" style="padding:0 0 30px;text-align:center">'
                     '<div class="container"><p style="font-size:13px;color:var(--muted);margin:0">'
                     '<b style="color:var(--ink)">Sectores:</b> ' +
                     ' · '.join('<a href="../../../lp/whatsapp/'+sl+'/" style="color:var(--muted);text-decoration:none">'+lb+'</a>' for sl,lb in NICHES) +
                     '</p></div></section>\n  ')
            s = s.replace('  <footer class="footer">', strip + '<footer class="footer">', 1)
            io.open(p,'w',encoding='utf-8',newline='').write(s); n_lp += 1
print('LPs com strip:', n_lp)

# ============ E) es homes: link pra es-LP no footer (de-orphan, mavix; simetria no algo) ============
for site, label in [('algoritmovivo','Automatización WhatsApp'), ('mavix','Landing WhatsApp')]:
    p = SITES + '\\' + site + r'\public\es\index.html'
    s = io.open(p, encoding='utf-8').read()
    if 'lp/whatsapp/' not in s.split('</footer>')[0].split('<footer')[-1]:
        s = s.replace('</footer>', '  <p style="text-align:center;font-size:13px;padding:0 0 20px"><a href="lp/whatsapp/" style="color:var(--teal)">'+label+' →</a></p>\n  </footer>', 1)
        io.open(p,'w',encoding='utf-8',newline='').write(s)
        print(site,'es home: link es-LP ok')

# ============ F) i18n blog index H1 localizados ============
h1s = {
 'algoritmovivo': {'en':'Automation & AI Blog','es':'Blog de automatización e IA','it':'Blog di automazione e IA','pt':'Blog de automação e IA'},
 'mavix':         {'en':'Mavi Blog — AI & WhatsApp','es':'Blog Mavi — IA y WhatsApp','it':'Blog Mavi — IA e WhatsApp','pt':'Blog Mavi — IA e WhatsApp'},
}
for site, m in h1s.items():
    for loc, h1 in m.items():
        p = SITES + '\\' + site + r'\public\\' + loc + r'\blog\index.html'
        s = io.open(p, encoding='utf-8').read()
        s = re.sub(r'<h1>[^<]*</h1>', '<h1>'+h1+'</h1>', s, count=1)
        io.open(p,'w',encoding='utf-8',newline='').write(s)
print('H1s i18n localizados')

# ============ G) JSON-LD nos 4 blog indexes i18n do algo ============
for loc in ['en','es','it','pt']:
    p = SITES + r'\algoritmovivo\public\\' + loc + r'\blog\index.html'
    s = io.open(p, encoding='utf-8').read()
    if 'application/ld+json' in s: continue
    graph = {"@context":"https://schema.org","@type":"CollectionPage",
        "@id":"https://algoritmovivo.com.br/"+loc+"/blog/","name":"Blog Algoritmo Vivo",
        "url":"https://algoritmovivo.com.br/"+loc+"/blog/","inLanguage":loc,
        "isPartOf":{"@id":"https://algoritmovivo.com.br/#website"},
        "publisher":{"@id":"https://algoritmovivo.com.br/#organization"}}
    s = s.replace('</head>', '  <script type="application/ld+json">\n'+json.dumps(graph,ensure_ascii=False,indent=2)+'\n  </script>\n</head>', 1)
    io.open(p,'w',encoding='utf-8',newline='').write(s)
    print('algo',loc,'blog index: JSON-LD ok')
