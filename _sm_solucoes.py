# -*- coding: utf-8 -*-
# sitemap.xml: alternates nos 6 pt-BR solucoes + 30 urls novas /<loc>/solucoes/
import io, re
F = r'algoritmovivo/public/sitemap.xml'
S = 'https://algoritmovivo.com.br'
SLUGS = ['whatsapp-chatbot', 'agentes-de-ia', 'integracao-erp',
         'sistemas-clinicas', 'telefonia-voip', 'voicebot']
LOCS = [('en', 'en'), ('es', 'es'), ('it', 'it'), ('pt', 'pt-PT'), ('fr', 'fr')]
DATE = '2026-12-26'

def alts(slug):
    out = ['<xhtml:link rel="alternate" hreflang="pt-BR" href="%s/solucoes/%s.html"/>' % (S, slug)]
    for l2, h2 in LOCS:
        out.append('<xhtml:link rel="alternate" hreflang="%s" href="%s/%s/solucoes/%s.html"/>' % (h2, S, l2, slug))
    out.append('<xhtml:link rel="alternate" hreflang="x-default" href="%s/solucoes/%s.html"/>' % (S, slug))
    return '\n'.join(out)

h = io.open(F, encoding='utf-8').read()
# 1) adiciona alternates nas urls pt-BR solucoes (sem alternates hoje)
for s in SLUGS:
    loc = '<loc>%s/solucoes/%s.html</loc>' % (S, s)
    i = h.find(loc)
    assert i >= 0, s
    j = h.find('</url>', i)
    blk = h[i:j]
    if 'xhtml:link' in blk:
        continue
    h = h[:j] + alts(s) + '\n' + h[j:]
# 2) urls novas por locale
new = []
for l2, h2 in LOCS:
    for s in SLUGS:
        new.append('<url><loc>%s/%s/solucoes/%s.html</loc><lastmod>%s</lastmod>\n%s\n</url>'
                   % (S, l2, s, DATE, alts(s)))
h = h.replace('</urlset>', '\n'.join(new) + '\n</urlset>')
io.open(F, 'w', encoding='utf-8').write(h)
import xml.dom.minidom
xml.dom.minidom.parse(F)
print('sitemap:', len(re.findall(r'<loc>', h)), 'urls | XML ok')
