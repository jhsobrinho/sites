# -*- coding: utf-8 -*-
# Gera /en/ /es/ /it/ /pt/ do mavix: homes + 3 posts gap + blog index + LP es.
# Texto traduzido das versoes mavix PT-BR (ja reescritas) -> nao duplica o algo.
import os, re, io, json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
MV = os.path.join(ROOT, "mavix", "public")
SITE = "https://mavix-ai.com.br"

LOCALES = {
  "en": {"lang":"en","og":"en_US","flag":"🇺🇸","name":"English"},
  "es": {"lang":"es","og":"es_ES","flag":"🇪🇸","name":"Español"},
  "it": {"lang":"it","og":"it_IT","flag":"🇮🇹","name":"Italiano"},
  "pt": {"lang":"pt-PT","og":"pt_PT","flag":"🇵🇹","name":"Português"},
  "fr": {"lang":"fr","og":"fr_FR","flag":"🇫🇷","name":"Français"},
}
BR = {"lang":"pt-BR","flag":"🇧🇷","name":"Português"}

def lang_switcher(active, prefix=""):
    # nav: bandeiras; footer: nomes
    nav = ['<span class="nav__lang">']
    foot = ['<span class="footer__lang">']
    items = [("", BR["flag"], BR["name"], "pt-BR")] + [(k, v["flag"], v["name"], v["lang"]) for k, v in LOCALES.items()]
    for loc, flag, name, code in items:
        href = "/%s/" % loc if loc else "/"
        if loc == active:
            nav.append('<b title="%s">%s</b>' % (name, flag))
            foot.append('<b>%s %s</b>' % (flag, name))
        else:
            nav.append('<a href="%s" hreflang="%s" title="%s" aria-label="%s">%s</a>' % (href, code, name, name, flag))
            foot.append('<a href="%s" hreflang="%s">%s %s</a>' % (href, code, flag, name))
    nav.append('</span>'); foot.append('</span>')
    nav_s = "".join(nav)
    foot_s = "".join(foot).replace("</b><a", "</b> · <a").replace("</a><a", "</a> · <a").replace("</a><b", "</a> · <b")
    return nav_s, foot_s

def hreflang_block(loc_prefix=""):
    out = ['<link rel="alternate" hreflang="pt-BR" href="%s/%s" />' % (SITE, loc_prefix)]
    for loc, v in LOCALES.items():
        out.append('<link rel="alternate" hreflang="%s" href="%s/%s/%s" />' % (v["lang"], SITE, loc, loc_prefix))
    out.append('<link rel="alternate" hreflang="x-default" href="%s/%s" />' % (SITE, loc_prefix))
    return "\n  ".join(out)

def apply_t(html, tdict, loc):
    for pt, tr in tdict.items():
        tr = tr if isinstance(tr, str) else tr[loc]
        html = html.replace(">" + pt + "<", ">" + tr + "<")
        if '"' not in pt:
            html = html.replace('"' + pt + '"', '"' + tr + '"')
    return html

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n_dict import HOME_T, POST_T, META_T, BLOGIDX_T
from _fr_map import FR as FRMAP

LIVE_T, LIVE_META, LIVE_JS = {}, {}, {}
# posts traduzidos fora do i18n_dict (i18n_p_*.py)
import glob as _glob
for _f in sorted(_glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n_*.py"))):
    if not os.path.basename(_f).startswith(("i18n_p_", "i18n_live")):
        continue
    _mod = __import__(os.path.basename(_f)[:-3])
    POST_T.update(getattr(_mod, "POST_T", {}))
    META_T.update(getattr(_mod, "META_T", {}))
    if hasattr(_mod, "HOME_T"):
        HOME_T.update(_mod.HOME_T)
    if hasattr(_mod, "LIVE_T"):
        LIVE_T.update(_mod.LIVE_T)
        LIVE_META.update(_mod.LIVE_META)
        LIVE_JS.update(getattr(_mod, "LIVE_JS", {}))

def _inject_fr():
    missing = []
    def walk(d):
        for k, v in d.items():
            if isinstance(v, dict):
                if "en" in v:
                    if "fr" not in v:
                        if v["en"] in FRMAP:
                            v["fr"] = FRMAP[v["en"]]
                        else:
                            missing.append(v["en"])
                else:
                    walk(v)
    for d in (HOME_T, POST_T, META_T, BLOGIDX_T):
        walk(d)
    if missing:
        raise SystemExit("FR faltando p/ %d strings: %r" % (len(missing), missing[:5]))

_inject_fr()

SLUGS = {s: t["slug"] for s, t in POST_T.items()}

# data + tempo de leitura originais (PT) de cada post, p/ montar o meta do card
POSTDATE = {
 "varios-atendentes-whatsapp": ("21 de dezembro de 2026", "6 min de leitura"),
 "disparo-em-massa-whatsapp": ("21 de dezembro de 2026", "6 min de leitura"),
 "chatbot-whatsapp-sem-codigo": ("21 de dezembro de 2026", "6 min de leitura"),
 "ia-portugues-do-cliente": ("24 de dezembro de 2026", "6 min de leitura"),
 "reforma-tributaria-servicos-atendimento": ("24 de dezembro de 2026", "7 min de leitura"),
 "quanto-custa-automatizar-whatsapp": ("22 de dezembro de 2026", "6 min de leitura"),
 "chatbot-whatsapp-api-oficial": ("22 de dezembro de 2026", "6 min de leitura"),
 "templates-meta-whatsapp": ("24 de dezembro de 2026", "5 min de leitura"),
 "numero-banido-whatsapp": ("23 de dezembro de 2026", "5 min de leitura"),
 "cliente-nao-responde-whatsapp": ("23 de dezembro de 2026", "5 min de leitura"),
 "reduzir-faltas-clinicas": ("22 de dezembro de 2026", "5 min de leitura"),
 "ia-para-clinicas": ("20 de dezembro de 2026", "5 min de leitura"),
 "whatsapp-flows": ("24 de dezembro de 2026", "5 min de leitura"),
 "follow-up-de-orcamento-automatico": ("23 de dezembro de 2026", "4 min de leitura"),
 "mavix-como-funciona": ("22 de dezembro de 2026", "5 min de leitura"),
}

def _t(html, dicts, loc):
    # 1) text nodes (whitespace flexivel)  2) raw pass p/ strings longas (attrs, JSON-LD)
    for d in dicts:
        for pt, tr in sorted(d.items(), key=lambda kv: -len(kv[0])):
            if not isinstance(tr, dict) or loc not in tr:
                continue
            pat = re.compile(">(\\s*)" + re.escape(pt) + "(\\s*)<")
            html = pat.sub(lambda m: ">" + m.group(1) + tr[loc] + m.group(2) + "<", html)
    for d in dicts:
        for pt, tr in d.items():
            if not isinstance(tr, dict) or loc not in tr:
                continue
            if len(pt) >= 25:
                html = html.replace(pt, tr[loc])
                if '"' in pt:
                    html = html.replace(pt.replace('"', '\\"'),
                                        tr[loc].replace('"', '\\"'))
            elif len(pt) >= 8 and '"' not in pt:
                html = html.replace('"' + pt + '"', '"' + tr[loc] + '"')
    return html

def _links_home(h):
    for p in ["solucoes/", "blog/", "ferramentas/", "live/",
              "calculadora.html", "privacidade.html", "termos-uso.html", "admin.html"]:
        h = h.replace('href="' + p, 'href="../' + p)
    h = h.replace('"assets/', '"../assets/').replace('"../assets/', '"../assets/')
    h = h.replace('"../../assets/', '"../assets/')
    return h

def _switch(h, loc, prefix_depth):
    nav, foot = lang_switcher(loc)
    h = re.sub(r'(<a [^>]*nav__cta[^>]*>[^<]*</a>)',
               r'\1 ' + nav, h, count=1)
    h = h.replace('<span>Feito com 💚 por', foot + '\n          <span>Feito com 💚 por')
    return h

def _head_home(h, loc, L):
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = re.sub(r'\s*<span class="nav__lang">.*?</span>', '', h)
    h = re.sub(r'\s*<span class="footer__lang">.*?</span>', '', h)
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + META_T["home"]["desc"][loc] + '"', h, count=1)
    h = h.replace('<link rel="canonical" href="%s/" />' % SITE,
                  '<link rel="canonical" href="%s/%s/" />\n  %s' % (SITE, loc, hreflang_block()), 1)
    h = h.replace('og:url" content="%s/"' % SITE, 'og:url" content="%s/%s/"' % (SITE, loc))
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    h = re.sub(r'og:title" content="[^"]*"',
               'og:title" content="' + META_T["home"]["ogtitle"][loc] + '"', h, count=1)
    h = re.sub(r'og:description" content="[^"]*"',
               'og:description" content="' + META_T["home"]["desc"][loc] + '"', h, count=1)
    return h

def build_home(loc):
    L = LOCALES[loc]
    h = open(os.path.join(MV, "index.html"), encoding="utf-8").read()
    h = _head_home(h, loc, L)
    h = _links_home(h)
    # navegacao fica no idioma: /blog/ e ../blog/ -> /<loc>/blog/
    h = h.replace('href="/blog/"', 'href="/%s/blog/"' % loc)
    h = h.replace('href="../blog/"', 'href="/%s/blog/"' % loc)
    if loc in ("en", "es"):
        h = h.replace('href="/live/"', 'href="/%s/live/"' % loc)
        h = h.replace('href="../live/"', 'href="/%s/live/"' % loc)
    h = _switch(h, loc, 1)
    h = _t(h, [HOME_T], loc)
    if 'lp/whatsapp/"' not in h:
        h = h.replace('<span class="footer__nap">',
                      '<a href="lp/whatsapp/" class="footer__link-lp">Landing WhatsApp →</a>\n          <span class="footer__nap">', 1)
    h = re.sub(r'(assets/(?:css|js)/[a-z.-]+\.(?:min\.)?(?:css|js))(?!\?v=)', r'\1?v=20261222', h)
    d = os.path.join(MV, loc)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)

def build_post(slug, loc):
    L = LOCALES[loc]
    t = POST_T[slug]
    lslug = t["slug"][loc]
    h = open(os.path.join(MV, "blog", slug + ".html"), encoding="utf-8").read()
    # fonte pode ja estar patcheada (switcher/hreflang do patch_br_blog) -> limpa
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = re.sub(r'\s*<span class="nav__lang">.*?</span>', '', h)
    h = re.sub(r'\s*<span class="footer__lang">.*?</span>', '', h)
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + META_T[slug]["desc"][loc] + '"', h, count=1)
    h = re.sub(r'og:description" content="[^"]*"',
               'og:description" content="' + META_T[slug]["desc"][loc] + '"', h, count=1)
    h = re.sub(r'og:title" content="[^"]*"',
               'og:title" content="' + t["title"][loc] + '"', h, count=1)
    h = re.sub(r'<title>[^<]*</title>', '<title>' + t["title"][loc] + ' | Mavi</title>', h, count=1)
    # urls internas primeiro (canonical, og:url, JSON-LD)
    h = h.replace('%s/blog/%s.html' % (SITE, slug), '%s/%s/blog/%s.html' % (SITE, loc, lslug))
    # canonical + hreflang (pt-BR/x-default apontam pro post PT)
    old_can = '<link rel="canonical" href="%s/%s/blog/%s.html" />' % (SITE, loc, lslug)
    block = ['<link rel="alternate" hreflang="pt-BR" href="%s/blog/%s.html" />' % (SITE, slug)]
    for loc2 in LOCALES:
        block.append('<link rel="alternate" hreflang="%s" href="%s/%s/blog/%s.html" />'
                     % (LOCALES[loc2]["lang"], SITE, loc2, t["slug"][loc2]))
    block.append('<link rel="alternate" hreflang="x-default" href="%s/blog/%s.html" />' % (SITE, slug))
    new_can = old_can + '\n  ' + '\n  '.join(block)
    h = h.replace(old_can, new_can, 1)
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    # profundidade: /blog/ -> /loc/blog/
    h = h.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    h = h.replace('href="../../index.html"', 'href="/%s/"' % loc)
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
    for s2, m in SLUGS.items():
        h = h.replace('href="../../blog/%s.html"' % s2, 'href="/%s/blog/%s.html"' % (loc, m[loc]))
    # posts sem versao local -> aponta pro index do blog do idioma (evita 404)
    h = re.sub(r'href="\.\./\.\./blog/[a-z0-9-]+\.html"', 'href="/%s/blog/"' % loc, h)
    # links de posts irmaos no mesmo dir (href="slug-pt.html")
    loc_slugs = {m[loc] for m in SLUGS.values()}
    def _fix_rel(m):
        s = m.group(1)
        if s in SLUGS:
            return 'href="%s.html"' % SLUGS[s][loc]
        if s in loc_slugs:
            return m.group(0)
        return 'href="/%s/blog/"' % loc
    h = re.sub(r'href="([a-z0-9-]+)\.html"', _fix_rel, h)
    h = h.replace('"item": "%s/"' % SITE, '"item": "%s/%s/"' % (SITE, loc))
    h = h.replace('"item": "%s/blog/"' % SITE, '"item": "%s/%s/blog/"' % (SITE, loc))
    if loc in ("en", "es"):
        h = h.replace('href="../../live/"', 'href="/%s/live/"' % loc)
    h = h.replace('"inLanguage": "pt-BR"', '"inLanguage": "%s"' % L["lang"])
    h = _switch(h, loc, 2)
    h = _t(h, [HOME_T, t], loc)
    # JSON-LD: description + breadcrumb do post (value pode ter \" escapado)
    desc_esc = META_T[slug]["desc"][loc].replace('"', '\\"')
    h = re.sub(r'("description": ")(?:[^"\\]|\\.)*(")',
               lambda mm: mm.group(1) + desc_esc + mm.group(2), h)
    h = re.sub(r'("position":\s*3[^}]*?"name":\s*")[^"]*(")',
               lambda mm: mm.group(1) + t["title"][loc] + mm.group(2), h)
    d = os.path.join(MV, loc, "blog")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, lslug + ".html"), "w", encoding="utf-8").write(h)

from i18n_dict import LP_T

def build_blog_index(loc):
    L = LOCALES[loc]
    h = open(os.path.join(MV, "blog", "index.html"), encoding="utf-8").read()
    # fonte pode ja estar patcheada (switcher/hreflang do patch_br_blog) -> limpa
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = re.sub(r'\s*<span class="nav__lang">.*?</span>', '', h)
    h = re.sub(r'\s*<span class="footer__lang">.*?</span>', '', h)
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    h = re.sub(r'<title>[^<]*</title>', '<title>' + BLOGIDX_T["title"][loc] + '</title>', h, count=1)
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + BLOGIDX_T["desc"][loc] + '"', h, count=1)
    h = h.replace('<link rel="canonical" href="%s/blog/" />' % SITE,
                  '<link rel="canonical" href="%s/%s/blog/" />\n  %s'
                  % (SITE, loc, hreflang_block("blog/")), 1)
    h = h.replace('og:url" content="%s/blog/"' % SITE, 'og:url" content="%s/%s/blog/"' % (SITE, loc))
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    # remove cards de posts sem versao local (mantem so os 3 gap posts)
    keep = set(SLUGS.keys())
    def drop(m):
        return m.group(0) if m.group(1) in keep else ''
    h = re.sub(r'<a class="post-card" href="([a-z0-9-]+)\.html">.*?</a>', drop, h, flags=re.S)
    # profundidade + links
    h = h.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    h = h.replace('href="../../index.html"', 'href="/%s/"' % loc)
    for s2, m in SLUGS.items():
        t = POST_T[s2]
        dp, mp = POSTDATE.get(s2, ("22 de dezembro de 2026", "6 min de leitura"))
        datemeta = HOME_T[dp][loc] + " · " + HOME_T[mp][loc]
        newcard = ('<a class="post-card" href="%s.html">\n'
                   '          <span class="post-card__tag">%s</span>\n'
                   '          <h2>%s</h2>\n'
                   '          <p>%s</p>\n'
                   '          <span class="post-card__meta">%s</span>\n'
                   '        </a>' % (m[loc], t["tag"][loc], t["title"][loc],
                                    t["excerpt"][loc], datemeta))
        h = re.sub(r'<a class="post-card" href="%s\.html">.*?</a>' % re.escape(s2),
                   lambda mm: newcard, h, flags=re.S)
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
    h = h.replace('"item": "%s/"' % SITE, '"item": "%s/%s/"' % (SITE, loc))
    h = h.replace('"item": "%s/blog/"' % SITE, '"item": "%s/%s/blog/"' % (SITE, loc))
    if loc in ("en", "es"):
        h = h.replace('href="../../live/"', 'href="/%s/live/"' % loc)
    h = _switch(h, loc, 2)
    h = _t(h, [HOME_T] + list(POST_T.values()), loc)
    h = re.sub(r'<h1>Blog Mavi</h1>', '<h1>' + BLOGIDX_T["heading"][loc] + '</h1>', h)
    h = re.sub(r'<span>Guias práticos[^<]*</span>', '<span>' + BLOGIDX_T["sub"][loc] + '</span>', h)
    d = os.path.join(MV, loc, "blog")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)

def build_es_lp():
    h = open(os.path.join(MV, "lp", "whatsapp", "index.html"), encoding="utf-8").read()
    h = h.replace('<html lang="pt-BR"', '<html lang="es"')
    h = re.sub(r'<title>[^<]*</title>', '<title>' + META_T["es-lp"]["title"]["es"] + '</title>', h, count=1)
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + META_T["es-lp"]["desc"]["es"] + '"', h, count=1)
    h = h.replace('<link rel="canonical" href="%s/lp/whatsapp/" />' % SITE,
                  '<link rel="canonical" href="%s/es/lp/whatsapp/" />\n  <link rel="alternate" hreflang="es" href="%s/es/lp/whatsapp/" />\n  <link rel="alternate" hreflang="pt-BR" href="%s/lp/whatsapp/" />'
                  % (SITE, SITE, SITE), 1)
    h = h.replace('og:url" content="%s/lp/whatsapp/"' % SITE, 'og:url" content="%s/es/lp/whatsapp/"' % SITE)
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="es_ES"')
    h = re.sub(r'og:title" content="[^"]*"', 'og:title" content="' + LP_T["Quantos clientes você perdeu hoje?"]["es"] + '"', h, count=1)
    h = re.sub(r'og:description" content="[^"]*"', 'og:description" content="' + META_T["es-lp"]["desc"]["es"] + '"', h, count=1)
    # links: solucoes/blog/ferramentas ficam em PT — a mae ES esta um nivel mais
    # fundo (/es/lp/whatsapp/), entao a raiz e ../../../ (nao ../../)
    h = h.replace('"../../assets', '"../../../assets')
    for sec in ('solucoes/', 'ferramentas/', 'privacidade', 'termos-uso'):
        h = h.replace('"../../' + sec, '"../../../' + sec)
    nav, foot = lang_switcher("es")
    h = h.replace('</header>', nav + '\n</header>', 1)
    h = h.replace('<span>Feito com 💚 por', foot + '\n          <span>Feito com 💚 por', 1)
    h = _t(h, [HOME_T, LP_T], "es")
    d = os.path.join(MV, "es", "lp", "whatsapp")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)

def patch_br_home():
    f = os.path.join(MV, "index.html")
    h = open(f, encoding="utf-8").read()
    # idempotente: remove blocos antigos e reemite com os locales atuais (incl. fr)
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = re.sub(r'\s*<span class="nav__lang">.*?</span>', '', h)
    h = re.sub(r'\s*<span class="footer__lang">.*?</span>', '', h)
    h = h.replace('<link rel="canonical" href="%s/" />' % SITE,
                  '<link rel="canonical" href="%s/" />\n  %s' % (SITE, hreflang_block()), 1)
    h = _switch(h, "", 0)
    if 'lp/whatsapp/"' not in h:
        h = h.replace('<span class="footer__nap">',
                      '<a href="lp/whatsapp/" class="footer__link-lp">Landing WhatsApp →</a>\n          <span class="footer__nap">', 1)
    open(f, "w", encoding="utf-8").write(h)

def patch_br_blog():
    """Blog pt-BR: switcher em tudo; hreflang completo onde ha versao i18n."""
    bd = os.path.join(MV, "blog")
    # index
    f = os.path.join(bd, "index.html")
    h = open(f, encoding="utf-8").read()
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = re.sub(r'\s*<span class="nav__lang">.*?</span>', '', h)
    h = re.sub(r'\s*<span class="footer__lang">.*?</span>', '', h)
    h = h.replace('<link rel="canonical" href="%s/blog/" />' % SITE,
                  '<link rel="canonical" href="%s/blog/" />\n  %s'
                  % (SITE, hreflang_block("blog/")), 1)
    h = _switch(h, "", 1)
    open(f, "w", encoding="utf-8").write(h)
    # posts
    for fn in os.listdir(bd):
        if not fn.endswith(".html") or fn == "index.html":
            continue
        slug = fn[:-5]
        p = os.path.join(bd, fn)
        h = open(p, encoding="utf-8").read()
        h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
        h = re.sub(r'\s*<span class="nav__lang">.*?</span>', '', h)
        h = re.sub(r'\s*<span class="footer__lang">.*?</span>', '', h)
        if slug in POST_T:
            block = ['<link rel="alternate" hreflang="pt-BR" href="%s/blog/%s.html" />' % (SITE, slug)]
            for loc in LOCALES:
                v = LOCALES[loc]
                block.append('<link rel="alternate" hreflang="%s" href="%s/%s/blog/%s.html" />'
                             % (v["lang"], SITE, loc, POST_T[slug]["slug"][loc]))
            block.append('<link rel="alternate" hreflang="x-default" href="%s/blog/%s.html" />' % (SITE, slug))
            h = h.replace('<link rel="canonical" href="%s/blog/%s.html" />' % (SITE, slug),
                          '<link rel="canonical" href="%s/blog/%s.html" />\n  %s'
                          % (SITE, slug, "\n  ".join(block)), 1)
        h = _switch(h, "", 2)
        open(p, "w", encoding="utf-8").write(h)

def live_hreflang():
    out = ['<link rel="alternate" hreflang="pt-BR" href="%s/live/" />' % SITE]
    for loc2 in ("en", "es"):
        out.append('<link rel="alternate" hreflang="%s" href="%s/%s/live/" />'
                   % (LOCALES[loc2]["lang"], SITE, loc2))
    out.append('<link rel="alternate" hreflang="x-default" href="%s/live/" />' % SITE)
    return "\n  ".join(out)

def build_live(loc):
    L = LOCALES[loc]
    h = open(os.path.join(MV, "live", "index.html"), encoding="utf-8").read()
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    h = re.sub(r'<title>[^<]*</title>', '<title>' + LIVE_META["title"][loc] + '</title>', h, count=1)
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + LIVE_META["desc"][loc] + '"', h, count=1)
    h = re.sub(r'og:description" content="[^"]*"',
               'og:description" content="' + LIVE_META["ogdesc"][loc] + '"', h, count=1)
    h = re.sub(r'twitter:description" content="[^"]*"',
               'twitter:description" content="' + LIVE_META["ogdesc"][loc] + '"', h, count=1)
    h = re.sub(r'og:title" content="[^"]*"',
               'og:title" content="' + LIVE_META["title"][loc] + '"', h, count=1)
    h = re.sub(r'twitter:title" content="[^"]*"',
               'twitter:title" content="' + LIVE_META["title"][loc] + '"', h, count=1)
    h = h.replace('<link rel="canonical" href="%s/live/" />' % SITE,
                  '<link rel="canonical" href="%s/%s/live/" />\n  %s'
                  % (SITE, loc, live_hreflang()), 1)
    h = h.replace('og:url" content="%s/live/"' % SITE,
                  'og:url" content="%s/%s/live/"' % (SITE, loc))
    # profundidade: assets sobem 1 nivel
    h = h.replace('"../assets/', '"../../assets/')
    # home/anchors/blog do idioma
    h = h.replace('href="../#', 'href="/%s/#' % loc)
    h = h.replace('href="../blog/"', 'href="/%s/blog/"' % loc)
    h = h.replace('href="../"', 'href="/%s/"' % loc)
    # resto (solucoes/ferramentas/privacidade/termos/calculadora) -> raiz PT
    for sec in ('solucoes/', 'ferramentas/', 'privacidade', 'termos-uso', 'calculadora'):
        h = h.replace('href="../' + sec, 'href="../../' + sec)
    h = h.replace('"item": "%s/"' % SITE, '"item": "%s/%s/"' % (SITE, loc))
    h = h.replace('"item": "%s/live/"' % SITE, '"item": "%s/%s/live/"' % (SITE, loc))
    h = _t(h, [HOME_T, LIVE_T], loc)
    h = h.replace('"name": "Início"', '"name": "%s"' % LIVE_T["Início"][loc])
    # strings inteiras do JS em aspas simples + fragmentos do feed
    for pt, tr in LIVE_T.items():
        if "'" in pt:
            continue
        h = h.replace("'" + pt + "'", "'" + tr[loc] + "'")
    for pt, tr in LIVE_JS.items():
        h = h.replace(pt, tr[loc])
    d = os.path.join(MV, loc, "live")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)

def patch_br_live():
    f = os.path.join(MV, "live", "index.html")
    h = open(f, encoding="utf-8").read()
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = h.replace('<link rel="canonical" href="%s/live/" />' % SITE,
                  '<link rel="canonical" href="%s/live/" />\n  %s'
                  % (SITE, live_hreflang()), 1)
    open(f, "w", encoding="utf-8").write(h)

NEW_URLS = []
if __name__ == "__main__":
    for loc in LOCALES:
        build_home(loc)
        NEW_URLS.append("/%s/" % loc)
        build_blog_index(loc)
        NEW_URLS.append("/%s/blog/" % loc)
        for slug in POST_T:
            build_post(slug, loc)
            NEW_URLS.append("/%s/blog/%s.html" % (loc, POST_T[slug]["slug"][loc]))
        if loc in ("en", "es"):
            build_live(loc)
            NEW_URLS.append("/%s/live/" % loc)
    build_es_lp()
    NEW_URLS.append("/es/lp/whatsapp/")
    patch_br_home()
    patch_br_blog()
    patch_br_live()
    # poda titles>60/descs>155 em tudo (idempotente)
    import subprocess as _sp, sys as _sys
    _sp.call([_sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "_trim_meta.py")])
    print("geradas:", len(NEW_URLS) + 1, "(+home BR patcheada)")
