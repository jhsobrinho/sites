
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n_dict import HOME_T, POST_T, META_T, BLOGIDX_T

SLUGS = {s: t["slug"] for s, t in POST_T.items()}

def _t(html, dicts, loc):
    # 1) text nodes exatos  2) raw pass p/ strings longas (attrs, JSON-LD)
    for d in dicts:
        for pt, tr in d.items():
            if not isinstance(tr, dict) or loc not in tr:
                continue
            html = html.replace(">" + pt + "<", ">" + tr[loc] + "<")
    for d in dicts:
        for pt, tr in d.items():
            if not isinstance(tr, dict) or loc not in tr:
                continue
            if len(pt) >= 25:
                html = html.replace(pt, tr[loc])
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
    h = re.sub(r'(<a href="#contato" class="btn btn--primary nav__cta">[^<]*</a>)',
               r'\1 ' + nav, h, count=1)
    h = h.replace('<span>Feito com 💚 por', foot + '\n          <span>Feito com 💚 por')
    return h

def _head_home(h, loc, L):
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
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
    h = _switch(h, loc, 1)
    h = _t(h, [HOME_T], loc)
    d = os.path.join(MV, loc)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)

def build_post(slug, loc):
    L = LOCALES[loc]
    t = POST_T[slug]
    lslug = t["slug"][loc]
    h = open(os.path.join(MV, "blog", slug + ".html"), encoding="utf-8").read()
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + META_T[slug]["desc"][loc] + '"', h, count=1)
    h = re.sub(r'og:description" content="[^"]*"',
               'og:description" content="' + META_T[slug]["desc"][loc] + '"', h, count=1)
    h = re.sub(r'og:title" content="[^"]*"',
               'og:title" content="' + t["slug" + "_title"][loc] + '"' if slug + "_title" in t else 'og:title" content=""', h, count=1)
    # canonical + self hreflang
    old_can = '<link rel="canonical" href="%s/blog/%s.html" />' % (SITE, slug)
    new_can = ('<link rel="canonical" href="%s/%s/blog/%s.html" />\n'
               '  <link rel="alternate" hreflang="%s" href="%s/%s/blog/%s.html" />\n'
               '  <link rel="alternate" hreflang="pt-BR" href="%s/blog/%s.html" />\n'
               '  <link rel="alternate" hreflang="x-default" href="%s/blog/%s.html" />'
               % (SITE, loc, lslug, L["lang"], SITE, loc, lslug, SITE, slug, SITE, slug))
    h = h.replace(old_can, new_can, 1)
    h = h.replace('og:url" content="%s/blog/%s.html"' % (SITE, slug),
                  'og:url" content="%s/%s/blog/%s.html"' % (SITE, loc, lslug))
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    # profundidade: /blog/ -> /loc/blog/
    h = h.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    h = h.replace('href="../../index.html"', 'href="/%s/"' % loc)
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
    for s2, m in SLUGS.items():
        h = h.replace('href="../../blog/%s.html"' % s2, 'href="/%s/blog/%s.html"' % (loc, m[loc]))
    # urls internas do JSON-LD
    h = h.replace('"item": "%s/"' % SITE, '"item": "%s/%s/"' % (SITE, loc))
    h = h.replace('"item": "%s/blog/"' % SITE, '"item": "%s/%s/blog/"' % (SITE, loc))
    h = h.replace('%s/blog/%s.html' % (SITE, slug), '%s/%s/blog/%s.html' % (SITE, loc, lslug))
    h = h.replace('"inLanguage": "pt-BR"', '"inLanguage": "%s"' % L["lang"])
    h = _switch(h, loc, 2)
    h = _t(h, [HOME_T, t], loc)
    d = os.path.join(MV, loc, "blog")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, lslug + ".html"), "w", encoding="utf-8").write(h)
