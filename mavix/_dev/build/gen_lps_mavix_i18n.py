#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera LPs de nicho /{lang}/lp/whatsapp/<slug>/ do mavix a partir da mae do idioma.
Uso: python gen_lps_mavix_i18n.py en|it|pt"""
import io, os, re, sys
from urllib.parse import quote

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "algoritmovivo", "_dev", "build"))

HERE = os.path.dirname(__file__)
PUB = os.path.join(HERE, "..", "..", "public")
DOM = "mavix-ai.com.br"

ORDER = ["clinicas","advocacia","contabilidade","taxi","vestuario","construcao",
         "farmacias","revendas","academias","educacao","imobiliarias","provedores",
         "turismo"]

CFG = {
 "en": dict(
   seg_mod="lp_segments_en", seg_attr="SEG_EN",
   names={"clinicas":"Clinics","advocacia":"Law firms","contabilidade":"Accounting",
          "taxi":"Taxi &amp; rides","vestuario":"Fashion","construcao":"Construction",
          "farmacias":"Pharmacies","revendas":"Car dealers","academias":"Gyms",
          "educacao":"Education","imobiliarias":"Real estate","provedores":"ISPs",
          "turismo":"Tourism &amp; travel"},
   sect_aria="Industries served", sect_label="Industries",
   badge_old="AI customer service on WhatsApp", badge_new="AI on WhatsApp for ",
   ld_name="How many customers did you lose today?",
   demo_nome="Health+ Clinic",
   demo_foot="→ reschedule logged and front desk notified automatically",
   wa=[
    ('text=I%20want%20to%20see%20the%20WhatsApp%20automation%20working%20in%20my%20business', 'wa'),
    ('text=I%20want%20to%20see%20it%20working', 'wa2'),
    ('text=I%20want%20to%20know%20about%20the%20pilot%20implementation%20offer', 'wa_offer'),
    ('text=I%20want%20a%20free%20diagnosis%20of%20my%20customer%20service', 'diag'),
   ],
   diag_pre="I want a free diagnosis of ",
   biz_map=("your ", "my "),
 ),
 "it": dict(
   seg_mod="lp_segments_it", seg_attr="SEG_IT",
   names={"clinicas":"Cliniche","advocacia":"Studi legali","contabilidade":"Contabilità",
          "taxi":"Taxi e NCC","vestuario":"Moda","construcao":"Costruzioni",
          "farmacias":"Farmacie","revendas":"Concessionarie","academias":"Palestre",
          "educacao":"Istruzione","imobiliarias":"Immobiliari","provedores":"Provider",
          "turismo":"Turismo"},
   sect_aria="Settori", sect_label="Settori",
   badge_old="Assistenza con IA su WhatsApp", badge_new="IA su WhatsApp per ",
   ld_name="Quanti clienti hai perso oggi?",
   demo_nome="Clinica Salute+",
   demo_foot="→ spostamento registrato e reception avvisata automaticamente",
   wa=[
    ('text=Voglio%20vedere%20l%27automazione%20di%20WhatsApp%20funzionare%20nella%20mia%20azienda', 'wa'),
    ('text=Voglio%20vederla%20funzionare', 'wa2'),
    ('text=Voglio%20sapere%20della%20condizione%20pilota%20di%20implementazione', 'wa_offer'),
    ('text=Voglio%20una%20diagnosi%20gratuita%20del%20mio%20servizio%20clienti', 'diag'),
   ],
   diag_pre="Voglio una diagnosi gratuita ",
   biz_map=("la tua ", "della mia "),
 ),
 "pt": dict(
   seg_mod="lp_segments_pt", seg_attr="SEG_PT",
   names={"clinicas":"Clínicas","advocacia":"Advocacia","contabilidade":"Contabilidade",
          "taxi":"Táxis e TVDE","vestuario":"Vestuário","construcao":"Construção",
          "farmacias":"Farmácias","revendas":"Stands","academias":"Ginásios",
          "educacao":"Educação","imobiliarias":"Imobiliárias","provedores":"Operadores",
          "turismo":"Turismo"},
   sect_aria="Setores", sect_label="Setores",
   badge_old="Atendimento com IA no WhatsApp", badge_new="IA no WhatsApp para ",
   ld_name="Quantos clientes perdeu hoje?",
   demo_nome="Clínica Saúde+",
   demo_foot="→ remarcação registada e receção avisada automaticamente",
   wa=[
    ('text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20de%20WhatsApp%20a%20funcionar%20na%20minha%20empresa', 'wa'),
    ('text=Quero%20ver%20a%20funcionar', 'wa2'),
    ('text=Quero%20saber%20da%20condi%C3%A7%C3%A3o%20piloto%20de%20implementa%C3%A7%C3%A3o', 'wa_offer'),
    ('text=Quero%20um%20diagn%C3%B3stico%20gratuito%20do%20meu%20atendimento', 'diag'),
   ],
   diag_pre="Quero um diagnóstico gratuito ",
   biz_map=("a sua ", "da minha "),
 ),
 "fr": dict(
   seg_mod="lp_segments_fr", seg_attr="SEG_FR",
   names={"clinicas":"Cliniques","advocacia":"Cabinets d\u2019avocats","contabilidade":"Comptabilit\u00e9",
          "taxi":"Taxis &amp; VTC","vestuario":"Mode","construcao":"Construction",
          "farmacias":"Pharmacies","revendas":"Concessions auto","academias":"Salles de sport",
          "educacao":"\u00c9ducation","imobiliarias":"Immobilier","provedores":"FAI",
          "turismo":"Tourisme"},
   sect_aria="Secteurs servis", sect_label="Secteurs ",
   badge_old="Service client IA sur WhatsApp", badge_new="IA sur WhatsApp pour ",
   ld_name="Combien de clients avez-vous perdu aujourd\u2019hui ?",
   demo_nome="Clinique Sant\u00e9+",
   demo_foot="\u2192 changement enregistr\u00e9 et accueil pr\u00e9venu automatiquement",
   wa=[
    ('text=Je%20veux%20voir%20l%27automatisation%20WhatsApp%20fonctionner%20dans%20mon%20entreprise', 'wa'),
    ('text=Je%20veux%20la%20voir%20fonctionner', 'wa2'),
    ('text=Je%20veux%20conna%C3%AEtre%20l%27offre%20pilote%20d%27impl%C3%A9mentation', 'wa_offer'),
    ('text=Je%20veux%20un%20diagnostic%20gratuit%20de%20mon%20service%20client', 'diag'),
   ],
   diag_pre="Je veux un diagnostic gratuit pour ",
   biz_map=("votre ", "votre "),
 ),
}


def bump_depth(html):
    return re.sub(r'((?:\.\./)+)', lambda m: m.group(0) + '../', html)


def sectores(slug, cfg):
    parts = []
    for s in ORDER:
        if s == slug:
            parts.append('<b style="color:var(--teal)">%s</b>' % cfg['names'][s])
        else:
            parts.append('<a href="../%s/" style="color:var(--muted);text-decoration:none">%s</a>' % (s, cfg['names'][s]))
    return ('<section aria-label="%s" style="padding:0 0 30px;text-align:center"><div class="container">'
            '<p style="font-size:13px;color:var(--muted);margin:0"><b style="color:var(--ink)">%s:</b> '
            % (cfg['sect_aria'], cfg['sect_label']) + ' · '.join(parts) + '</p></div></section>')


def build(slug, d, base, cfg, lang):
    html = base
    html = bump_depth(html)
    html = re.sub(r'<title>.*?</title>', '<title>%s</title>' % d['title'], html, count=1)
    html = re.sub(r'<meta name="description" content="[^"]*"',
                  '<meta name="description" content="%s"' % d['desc'], html, count=1)
    html = html.replace('https://%s/%s/lp/whatsapp/' % (DOM, lang),
                        'https://%s/%s/lp/whatsapp/%s/' % (DOM, lang, slug))
    # hreflang pt-BR aponta pro irmao pt-BR
    html = html.replace('https://%s/lp/whatsapp/"' % DOM,
                        'https://%s/lp/whatsapp/%s/"' % (DOM, slug))
    h1_plain = re.sub(r'<[^>]+>', '', d['h1'])
    html = re.sub(r'<meta property="og:title" content="[^"]*"',
                  '<meta property="og:title" content="%s"' % h1_plain, html, count=1)
    html = re.sub(r'<meta property="og:description" content="[^"]*"',
                  '<meta property="og:description" content="%s"' % d['desc'], html, count=1)
    html = html.replace('"name": "%s"' % cfg['ld_name'], '"name": "%s"' % h1_plain, 1)
    html = html.replace(cfg['badge_old'] + '</span>', cfg['badge_new'] + d['biz'] + '</span>', 1)
    html = re.sub(r'<h1 class="hero__title">.*?</h1>', '<h1 class="hero__title">%s</h1>' % d['h1'], html, count=1)
    html = re.sub(r'<p class="hero__sub">.*?</p>', '<p class="hero__sub">%s</p>' % d['sub'], html, count=1)
    for old, kind in cfg['wa']:
        if kind == 'wa':
            html = html.replace(old, 'text=' + d['wa'])
        elif kind == 'wa2':
            html = html.replace(old, 'text=' + d['wa'])
        elif kind == 'wa_offer':
            html = html.replace(old, 'text=' + d['wa_offer'])
        elif kind == 'diag':
            diag = d['biz'].replace(cfg['biz_map'][0], cfg['biz_map'][1], 1)
            html = html.replace(old, 'text=' + quote(cfg['diag_pre'] + diag))
    html = html.replace('<b>%s</b>' % cfg['demo_nome'], '<b>%s</b>' % d['nome'])
    html = html.replace(cfg['demo_foot'], d['demo_foot'])
    msgs_js = ",\n".join(
        "        { c: '%s', %stxt: '%s' }" % (c, ("t: '%s', " % t) if t else "", txt.replace("'", "\\'"))
        for c, t, txt in d['msgs'])
    html = re.sub(r"var msgs = \[.*?\];", "var msgs = [\n" + msgs_js + "\n      ];", html, count=1, flags=re.S)
    old_pains = re.findall(r'<article class="card">\s*<span class="card__icon">([^<]+)</span>\s*<h3>([^<]+)</h3>\s*<p>([^<]+)</p>', html)
    for i, (icon, t, p) in enumerate(old_pains[:3]):
        ni, nt, np_ = d['pains'][i]
        html = html.replace(
            '<span class="card__icon">%s</span>\n            <h3>%s</h3>\n            <p>%s</p>' % (icon, t, p),
            '<span class="card__icon">%s</span>\n            <h3>%s</h3>\n            <p>%s</p>' % (ni, nt, np_), 1)
    html = re.sub(r'<section aria-label="%s".*?</section>' % re.escape(cfg['sect_aria']),
                  sectores(slug, cfg).replace('\\', '\\\\'), html, count=1, flags=re.S)
    return html


def main(lang):
    import importlib
    cfg = CFG[lang]
    seg = getattr(importlib.import_module(cfg['seg_mod']), cfg['seg_attr'])
    base_path = os.path.join(PUB, lang, "lp", "whatsapp", "index.html")
    out_dir = os.path.join(PUB, lang, "lp", "whatsapp")
    mae = io.open(base_path, encoding='utf-8').read()
    for slug, d in seg.items():
        out = build(slug, d, mae, cfg, lang)
        dest = os.path.join(out_dir, slug, 'index.html')
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        io.open(dest, 'w', encoding='utf-8', newline='\n').write(out)
        print(lang + '/' + slug, len(out))


if __name__ == '__main__':
    main(sys.argv[1])
