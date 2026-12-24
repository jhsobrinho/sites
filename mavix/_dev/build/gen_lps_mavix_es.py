#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera LPs segmentadas /es/lp/whatsapp/<nicho>/ do mavix (base = mae ES).
Tambem normaliza a mae ES (msgs/wa ainda em PT)."""
import io, os, re, sys
from urllib.parse import quote

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "algoritmovivo", "_dev", "build"))
from lp_segments_es import SEG_ES

HERE = os.path.dirname(__file__)
PUB = os.path.join(HERE, "..", "..", "public")
BASE = os.path.join(PUB, "es", "lp", "whatsapp", "index.html")
OUT = os.path.join(PUB, "es", "lp", "whatsapp")
DOM = "mavix-ai.com.br"

# nomes ES curtos para a faixa "Sectores"
NAMES_ES = {
 "clinicas": "Clínicas", "advocacia": "Abogados", "contabilidade": "Contabilidad",
 "taxi": "Taxis y apps", "vestuario": "Moda", "construcao": "Construcción",
 "farmacias": "Farmacias", "revendas": "Concesionarios", "academias": "Gimnasios",
 "educacao": "Educación", "imobiliarias": "Inmobiliarias", "provedores": "Proveedores",
 "turismo": "Turismo",
}
ORDER = ["clinicas","advocacia","contabilidade","taxi","vestuario","construcao",
         "farmacias","revendas","academias","educacao","imobiliarias","provedores",
         "turismo"]

# wa links genericos da mae (ainda em PT) -> ES
WA_MAE = [
 ('text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20de%20WhatsApp%20funcionando%20na%20minha%20empresa',
  'text=' + quote('Quiero ver la automatización de WhatsApp funcionando en mi empresa')),
 ('text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando"',
  'text=' + quote('Quiero ver la automatización funcionando') + '"'),
 ('text=Quero%20saber%20da%20condi%C3%A7%C3%A3o%20piloto%20de%20implanta%C3%A7%C3%A3o',
  'text=' + quote('Quiero saber de la condición piloto de implementación')),
 ('text=Quero%20um%20diagn%C3%B3stico%20gratuito%20do%20meu%20atendimento',
  'text=' + quote('Quiero un diagnóstico gratuito de mi atención')),
]


def bump_depth(html):
    """Adiciona um nivel ../ a todos os caminhos relativos (mae d3 -> nicho d4)."""
    return re.sub(r'((?:\.\./)+)', lambda m: m.group(0) + '../', html)


def sectores(slug):
    parts = []
    for s in ORDER:
        if s == slug:
            parts.append('<b style="color:var(--teal)">' + NAMES_ES[s] + '</b>')
        else:
            parts.append('<a href="../%s/" style="color:var(--muted);text-decoration:none">%s</a>' % (s, NAMES_ES[s]))
    return ('<section aria-label="Sectores" style="padding:0 0 30px;text-align:center"><div class="container">'
            '<p style="font-size:13px;color:var(--muted);margin:0"><b style="color:var(--ink)">Sectores:</b> '
            + ' · '.join(parts) + '</p></div></section>')


def fix_mae(html):
    """Corrige a mae ES: msgs do demo, wa links ainda em PT e profundidade
    (mae esta em /es/lp/whatsapp/ -> raiz e ../../../; ../../ resolve em /es/)."""
    # assets e secoes da raiz PT (nao existem em /es/)
    html = html.replace('"../../assets', '"../../../assets')
    for sec in ('solucoes/', 'ferramentas/', 'privacidade', 'termos-uso'):
        html = html.replace('"../../' + sec, '"../../../' + sec)
    for old, new in WA_MAE:
        html = html.replace(old, new)
    d = SEG_ES['clinicas']  # mesma conversa demo da mae PT, em ES
    msgs_js = ",\n".join(
        "        { c: '%s', %stxt: '%s' }" % (c, ("t: '%s', " % t) if t else "", txt.replace("'", "\\'"))
        for c, t, txt in d['msgs'])
    html = re.sub(r"var msgs = \[.*?\];", "var msgs = [\n" + msgs_js + "\n      ];", html, count=1, flags=re.S)
    return html


def build(slug, d, base):
    html = base
    html = bump_depth(html)
    # title / desc / canonical / og:url / ld url / hreflang
    html = re.sub(r'<title>.*?</title>', '<title>%s</title>' % d['title'], html, count=1)
    html = re.sub(r'<meta name="description" content="[^"]*"',
                  '<meta name="description" content="%s"' % d['desc'], html, count=1)
    html = html.replace('https://%s/es/lp/whatsapp/' % DOM,
                        'https://%s/es/lp/whatsapp/%s/' % (DOM, slug))
    html = html.replace('https://%s/lp/whatsapp/"' % DOM,
                        'https://%s/lp/whatsapp/%s/"' % (DOM, slug))
    h1_plain = re.sub(r'<[^>]+>', '', d['h1'])
    html = re.sub(r'<meta property="og:title" content="[^"]*"',
                  '<meta property="og:title" content="%s"' % h1_plain, html, count=1)
    html = re.sub(r'<meta property="og:description" content="[^"]*"',
                  '<meta property="og:description" content="%s"' % d['desc'], html, count=1)
    html = html.replace('"name": "¿Cuántos clientes perdiste hoy?"', '"name": "%s"' % h1_plain, 1)
    # hero
    html = html.replace('Atención con IA en WhatsApp</span>',
                        'IA en WhatsApp para ' + d['biz'] + '</span>', 1)
    html = re.sub(r'<h1 class="hero__title">.*?</h1>', '<h1 class="hero__title">%s</h1>' % d['h1'], html, count=1)
    html = re.sub(r'<p class="hero__sub">.*?</p>', '<p class="hero__sub">%s</p>' % d['sub'], html, count=1)
    # wa links (a base ja vem com os textos genericos ES do fix_mae)
    diag = d['biz'].replace('tu ', 'de mi ', 1)
    html = html.replace(WA_MAE[0][1], 'text=' + d['wa'])
    html = html.replace(WA_MAE[1][1], 'text=' + d['wa'] + '"')
    html = html.replace(WA_MAE[2][1], 'text=' + d['wa_offer'])
    html = html.replace(WA_MAE[3][1], 'text=' + quote('Quiero un diagnóstico gratuito ' + diag))
    # demo head + foot
    html = html.replace('<b>Clínica Salud+</b>', '<b>%s</b>' % d['nome'])
    html = html.replace('→ reprogramación registrada y recepción avisada automáticamente', d['demo_foot'])
    msgs_js = ",\n".join(
        "        { c: '%s', %stxt: '%s' }" % (c, ("t: '%s', " % t) if t else "", txt.replace("'", "\\'"))
        for c, t, txt in d['msgs'])
    html = re.sub(r"var msgs = \[.*?\];", "var msgs = [\n" + msgs_js + "\n      ];", html, count=1, flags=re.S)
    # pains
    old_pains = re.findall(r'<article class="card">\s*<span class="card__icon">([^<]+)</span>\s*<h3>([^<]+)</h3>\s*<p>([^<]+)</p>', html)
    for i, (icon, t, p) in enumerate(old_pains[:3]):
        ni, nt, np_ = d['pains'][i]
        html = html.replace(
            '<span class="card__icon">%s</span>\n            <h3>%s</h3>\n            <p>%s</p>' % (icon, t, p),
            '<span class="card__icon">%s</span>\n            <h3>%s</h3>\n            <p>%s</p>' % (ni, nt, np_), 1)
    # faixa de sectores -> links irmaos ES
    html = re.sub(r'<section aria-label="(?:Sectores|Segmentos)[^"]*".*?</section>', sectores(slug), html, count=1, flags=re.S)
    return html


def main():
    mae = io.open(BASE, encoding='utf-8').read()
    mae_fixed = fix_mae(mae)
    if mae_fixed != mae:
        io.open(BASE, 'w', encoding='utf-8', newline='\n').write(mae_fixed)
        print('mae ES corrigida (msgs + wa ES)')
    for slug, d in SEG_ES.items():
        out = build(slug, d, mae_fixed)
        dest = os.path.join(OUT, slug, 'index.html')
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        io.open(dest, 'w', encoding='utf-8', newline='\n').write(out)
        print(slug, len(out))


if __name__ == '__main__':
    main()
