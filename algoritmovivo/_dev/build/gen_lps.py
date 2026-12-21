#!/usr/bin/env python3
"""Gera LPs segmentadas /lp/whatsapp/<nicho>/ a partir do template base."""
import io, os, re
from urllib.parse import quote

from lp_segments import SEG


def build(slug, d, base, domain='algoritmovivo.com.br', brand='Algoritmo Vivo'):
    html = base
    # caminho assets: ../../ -> ../../../
    html = html.replace('href="../../', 'href="../../../').replace('src="../../', 'src="../../../')
    title = d['title'].replace('Algoritmo Vivo', brand)
    desc = d['desc']
    # head/meta
    html = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', html, count=1)
    html = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{desc}"', html, count=1)
    html = html.replace(f'https://{domain}/lp/whatsapp/', f'https://{domain}/lp/whatsapp/{slug}/')
    h1_plain = re.sub(r'<[^>]+>', '', d['h1'])
    html = re.sub(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{h1_plain}"', html, count=1)
    html = re.sub(r'<meta property="og:description" content="[^"]*"', f'<meta property="og:description" content="{desc}"', html, count=1)
    html = re.sub(r'"name": "Quantos clientes você perdeu hoje\?"', '"name": "%s"' % h1_plain, html, count=1)
    # hero
    html = html.replace('<span class="badge"><span class="badge__dot"></span> Atendimento com IA no WhatsApp</span>',
                        '<span class="badge"><span class="badge__dot"></span> IA no WhatsApp para ' + d['biz'] + '</span>')
    html = re.sub(r'<h1 class="hero__title">.*?</h1>', f'<h1 class="hero__title">{d["h1"]}</h1>', html, count=1)
    html = re.sub(r'<p class="hero__sub">.*?</p>', f'<p class="hero__sub">{d["sub"]}</p>', html, count=1)
    # wa links: 4 textos distintos -> textos do nicho
    html = html.replace('text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20de%20WhatsApp%20funcionando%20na%20minha%20empresa', 'text='+d['wa'])
    html = html.replace('text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando"', 'text='+d['wa']+'"')
    html = html.replace('text=Quero%20saber%20da%20condi%C3%A7%C3%A3o%20piloto%20de%20implanta%C3%A7%C3%A3o', 'text='+d['wa_offer'])
    diag_biz = d['biz'].replace('sua ', 'da minha ', 1).replace('seu ', 'do meu ', 1)
    html = html.replace('text=Quero%20um%20diagn%C3%B3stico%20gratuito%20do%20meu%20atendimento',
                        'text=' + quote('Quero um diagnóstico gratuito ' + diag_biz))
    # demo head
    html = html.replace('<b>Clínica Saúde+</b>', f'<b>{d["nome"]}</b>')
    html = html.replace('→ remarcação registrada e recepção avisada automaticamente', d['demo_foot'])
    # demo msgs
    msgs_js = ",\n".join(
        "        { c: '%s', %stxt: '%s' }" % (c, ("t: '%s', " % t) if t else "", txt.replace("'", "\\'"))
        for c, t, txt in d['msgs'])
    html = re.sub(r"var msgs = \[.*?\];", "var msgs = [\n" + msgs_js + "\n      ];", html, count=1, flags=re.S)
    # pains
    old_pains = re.findall(r'<article class="card">\s*<span class="card__icon">([^<]+)</span>\s*<h3>([^<]+)</h3>\s*<p>([^<]+)</p>', html)
    for i, (icon, t, p) in enumerate(old_pains[:3]):
        ni, nt, np_ = d['pains'][i]
        html = html.replace(
            f'<span class="card__icon">{icon}</span>\n            <h3>{t}</h3>\n            <p>{p}</p>',
            f'<span class="card__icon">{ni}</span>\n            <h3>{nt}</h3>\n            <p>{np_}</p>', 1)
    return html


def generate(base_path, out_dir, domain='algoritmovivo.com.br', brand='Algoritmo Vivo'):
    base = io.open(base_path, encoding='utf-8').read()
    for slug, d in SEG.items():
        out = build(slug, d, base, domain=domain, brand=brand)
        dest = os.path.join(out_dir, slug, 'index.html')
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        io.open(dest, 'w', encoding='utf-8', newline='\n').write(out)
        print(slug, len(out))
    print('done')


if __name__ == '__main__':
    HERE = os.path.dirname(__file__)
    generate(os.path.join(HERE, "..", "..", "public", "lp", "whatsapp", "index.html"),
             os.path.join(HERE, "..", "..", "public", "lp", "whatsapp"))
