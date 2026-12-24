#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unifica o bloco hreflang de TODAS as LPs /lp/whatsapp/<nicho>/ nos 4 idiomas.
Cada pagina ganha: pt-BR, en, es, it, pt-PT + x-default -> pt-BR."""
import io, os, re

HERE = os.path.dirname(__file__)
PUB = os.path.join(HERE, "..", "..", "public")
DOM = "https://mavix-ai.com.br"

DIRS = [("", "pt-BR"), ("en", "en"), ("es", "es"), ("it", "it"), ("pt", "pt-PT"), ("fr", "fr")]
SLUGS = ["clinicas","advocacia","contabilidade","taxi","vestuario","construcao",
         "farmacias","revendas","academias","educacao","imobiliarias","provedores",
         "turismo"]


def url_for(lang_dir, slug):
    base = ("%s/%s/lp/whatsapp/" % (DOM, lang_dir)) if lang_dir else ("%s/lp/whatsapp/" % DOM)
    return base + (slug + "/" if slug else "")


def hreflang_block(slug):
    lines = ['  <link rel="alternate" hreflang="%s" href="%s" />' % (code, url_for(d, slug))
             for d, code in DIRS]
    lines.append('  <link rel="alternate" hreflang="x-default" href="%s" />' % url_for("", slug))
    return "\n".join(lines) + "\n"


def process(path, slug):
    html = io.open(path, encoding='utf-8').read()
    orig = html
    # remove bloco hreflang existente (todas as linhas rel=alternate)
    html = re.sub(r'[ \t]*<link rel="alternate" hreflang="[^"]*" href="[^"]*" ?/?>\n?', '', html)
    # insere bloco novo depois do canonical
    block = hreflang_block(slug)
    if '<link rel="canonical"' in html:
        html = re.sub(r'(<link rel="canonical"[^>]*>)', r'\1\n' + block, html, count=1)
    else:
        html = html.replace('<meta name="robots"', block + '  <meta name="robots"', 1)
    if html != orig:
        io.open(path, 'w', encoding='utf-8', newline='\n').write(html)
        return True
    return False


total = 0
for d, _ in DIRS:
    base = os.path.join(PUB, d, "lp", "whatsapp") if d else os.path.join(PUB, "lp", "whatsapp")
    mae = os.path.join(base, "index.html")
    if os.path.exists(mae):
        total += process(mae, "")
    for slug in SLUGS:
        p = os.path.join(base, slug, "index.html")
        if os.path.exists(p):
            total += process(p, slug)
print("arquivos hreflang unificados:", total)
