
from i18n_dict import LP_T

def build_blog_index(loc):
    L = LOCALES[loc]
    h = open(os.path.join(MV, "blog", "index.html"), encoding="utf-8").read()
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    h = re.sub(r'<title>[^<]*</title>', '<title>' + BLOGIDX_T["title"][loc] + '</title>', h, count=1)
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + BLOGIDX_T["desc"][loc] + '"', h, count=1)
    h = h.replace('<link rel="canonical" href="%s/blog/" />' % SITE,
                  '<link rel="canonical" href="%s/%s/blog/" />\n  <link rel="alternate" hreflang="%s" href="%s/%s/blog/" />'
                  % (SITE, loc, L["lang"], SITE, loc), 1)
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
        h = h.replace('href="%s.html"' % s2, 'href="%s.html"' % m[loc])
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
    h = h.replace('"item": "%s/"' % SITE, '"item": "%s/%s/"' % (SITE, loc))
    h = h.replace('"item": "%s/blog/"' % SITE, '"item": "%s/%s/blog/"' % (SITE, loc))
    h = _switch(h, loc, 2)
    h = _t(h, [HOME_T] + list(POST_T.values()), loc)
    h = re.sub(r'<h1>Blog Mavi</h1>', '<h1>' + BLOGIDX_T["heading"][loc] + ' Mavi</h1>', h)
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
    # links: solucoes/blog/ferramentas ficam em PT (prefixo ../../../ ja correto p/ /es/lp/whatsapp/)
    h = _t(h, [HOME_T, LP_T], "es")
    d = os.path.join(MV, "es", "lp", "whatsapp")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)

def patch_br_home():
    f = os.path.join(MV, "index.html")
    h = open(f, encoding="utf-8").read()
    if 'hreflang="en"' in h:
        return
    h = h.replace('<link rel="canonical" href="%s/" />' % SITE,
                  '<link rel="canonical" href="%s/" />\n  %s' % (SITE, hreflang_block()), 1)
    h = _switch(h, "br", 0)
    open(f, "w", encoding="utf-8").write(h)

NEW_URLS = []
if __name__ == "__main__":
    patch_br_home()
    for loc in LOCALES:
        build_home(loc)
        NEW_URLS.append("/%s/" % loc)
        build_blog_index(loc)
        NEW_URLS.append("/%s/blog/" % loc)
        for slug in POST_T:
            build_post(slug, loc)
            NEW_URLS.append("/%s/blog/%s.html" % (loc, POST_T[slug]["slug"][loc]))
    build_es_lp()
    NEW_URLS.append("/es/lp/whatsapp/")
    print("geradas:", len(NEW_URLS) + 1, "(+home BR patcheada)")
