# -*- coding: utf-8 -*-
# Fix nav das páginas de blog do algo (369 páginas, 6 locales):
# 1) Menu reduzido (4 itens) -> menu principal completo (8 itens, labels do locale)
# 2) Links ../#ancora apontam pra home do LOCALE (persiste idioma) — antes
#    i18n usava ../../ (caia na home pt-BR)
# 3) Flags nav__lang -> hreflang alternate da PRÓPRIA página (troca de idioma
#    mantém o post), fallback /blog/ do locale
# 4) Fix brand/breadcrumb href="../../" -> "../" nos blogs i18n
import re, os, io, sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

BASE = r"F:\projetos_novos\sites\algoritmovivo\public"
LOCALES = ["", "en", "es", "it", "pt", "fr"]  # "" = pt-BR

# (label, anchor ou "BLOG" ou path absoluto, badge_opcional)
NAV = {
 "":  [("O que fazemos","#o-que-fazemos"),("Mavix","#mavix"),("Mavix Live","/live/","Novo"),
       ("Soluções","#solucoes"),("Integrações","#integracoes"),("Blog","BLOG"),
       ("Dúvidas","#faq"),("Contato","#contato")],
 "en":[("What we do","#o-que-fazemos"),("Mavix","#mavix"),("Mavix Live","/live/","New"),
       ("Solutions","#solucoes"),("Integrations","#integracoes"),("Blog","BLOG"),
       ("FAQ","#faq"),("Contact","#contato")],
 "es":[("Qué hacemos","#o-que-fazemos"),("Mavix","#mavix"),("Mavix Live","/live/","Nuevo"),
       ("Soluciones","#solucoes"),("Integraciones","#integracoes"),("Blog","BLOG"),
       ("Dudas","#faq"),("Contacto","#contato")],
 "it":[("Cosa facciamo","#o-que-fazemos"),("Mavix","#mavix"),("Mavix Live","/live/","Nuovo"),
       ("Soluzioni","#solucoes"),("Integrazioni","#integracoes"),("Blog","BLOG"),
       ("Domande","#faq"),("Contatti","#contato")],
 "pt":[("O que fazemos","#o-que-fazemos"),("Mavix","#mavix"),("Mavix Live","/live/","Novo"),
       ("Soluções","#solucoes"),("Integrações","#integracoes"),("Blog","BLOG"),
       ("Contacto","#faq"),("Contacto","#contacto")],
 "fr":[("Ce que nous faisons","#o-que-fazemos"),("Mavix","#mavix"),("Mavix Live","/live/","Nouveau"),
       ("Solutions","#solucoes"),("Intégrations","#integracoes"),("Blog","BLOG"),
       ("FAQ","#faq"),("Contact","#contato")],
}

CTA_HREF = {"":"#contato","en":"#contato","es":"#contato","it":"#contato","pt":"#contacto","fr":"#contato"}
CONTACT = CTA_HREF  # mesmo anchor pro item Contato e pro CTA

FLAGS = [
    ("pt-BR","🇧🇷","Português",""),
    ("en","🇺🇸","English","en"),
    ("es","🇪🇸","Español","es"),
    ("it","🇮🇹","Italiano","it"),
    ("pt-PT","🇵🇹","Português (PT)","pt"),
    ("fr","🇫🇷","Français","fr"),
]

def locale_prefix(loc):
    return f"/{loc}/" if loc else "/"

def blog_url(loc):
    return f"/{loc}/blog/" if loc else "/blog/"

def build_nav(loc):
    items = []
    for it in NAV[loc]:
        label, href = it[0], it[1]
        badge = it[2] if len(it) > 2 else None
        if href == "BLOG":
            href = blog_url(loc)
        elif href.startswith("#"):
            href = "../" + href  # ../#anchor -> home do locale
        cls = ' class="nav__link nav__link--live"' if badge else ' class="nav__link"'
        inner = f'{label}<span class="nav__new">{badge}</span>' if badge else label
        items.append(f'<li><a href="{href}"{cls}>{inner}</a></li>')
    return '<ul class="nav__list">\n          ' + "\n          ".join(items) + "\n        </ul>"

def build_lang(loc, html):
    # hreflang alternates da própria página -> flags apontam pra versão traduzida
    alts = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', html))
    out = ['<span class="nav__lang">']
    for hl, flag, name, locdir in FLAGS:
        cur = (locdir == loc)
        url = alts.get(hl) or (f"https://algoritmovivo.com.br/{locdir + '/' if locdir else ''}blog/")
        if cur:
            out.append(f'<b title="{name}">{flag}</b>')
        else:
            out.append(f'<a href="{url}" hreflang="{hl}" title="{name}" aria-label="{name}">{flag}</a>')
    out.append("</span>")
    return "".join(out)

changed = skipped = 0
for loc in LOCALES:
    d = os.path.join(BASE, loc, "blog") if loc else os.path.join(BASE, "blog")
    if not os.path.isdir(d):
        continue
    for fn in os.listdir(d):
        if not fn.endswith(".html"):
            continue
        p = os.path.join(d, fn)
        html = io.open(p, encoding="utf-8").read()
        orig = html

        # 1) nav__list -> menu completo
        html = re.sub(r'<ul class="nav__list">.*?</ul>', lambda m: build_nav(loc),
                      html, count=1, flags=re.S)

        # 2) CTA -> home do locale
        html = re.sub(r'(<a href=")[^"]*(" class="btn btn--primary nav__cta")',
                      lambda m: m.group(1) + "../" + CTA_HREF[loc] + m.group(2),
                      html, count=1)

        # 3) nav__lang -> flags com hreflang da página; injeta se não existir
        lang = build_lang(loc, html)
        if '<span class="nav__lang">' in html:
            html = re.sub(r'<span class="nav__lang">.*?</span>', lambda m: lang,
                          html, count=1, flags=re.S)
        else:
            html = re.sub(r'(<a href="[^"]*" class="btn btn--primary nav__cta">[^<]*</a>)',
                          lambda m: m.group(1) + " " + lang, html, count=1)

        # 4) ../../ -> ../ em links de home/breadcrumb (i18n apontava pra raiz pt-BR)
        if loc:
            html = html.replace('href="../../"', 'href="../"')
            html = html.replace('href="../../#', 'href="../#')
            html = html.replace('href="../../index.html', 'href="../index.html')

        if html != orig:
            io.open(p, "w", encoding="utf-8", newline="").write(html)
            changed += 1
        else:
            skipped += 1

print(f"OK: {changed} páginas ajustadas, {skipped} sem mudança")
