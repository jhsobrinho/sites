f = r'F:\projetos_novos\sites\algoritmovivo\_dev\build\gen_mavix_i18n.py'
h = open(f, encoding='utf-8-sig').read()

# fix 1: lang_switcher foot join
old = '''    nav.append('</span>'); foot.append('</span>')
    return "".join(nav), " · ".join(foot) if False else "".join(foot).replace("</a><a", "</a> · <a")'''
new = '''    nav.append('</span>'); foot.append('</span>')
    nav_s = "".join(nav)
    foot_s = "".join(foot).replace("</b><a", "</b> · <a").replace("</a><a", "</a> · <a").replace("</a><b", "</a> · <b")
    return nav_s, foot_s'''
assert old in h, 'lang_switcher'
h = h.replace(old, new)

# fix 2: build_post - replace generico primeiro, depois canonical+hreflang
old2 = '''    # canonical + self hreflang
    old_can = '<link rel="canonical" href="%s/blog/%s.html" />' % (SITE, slug)
    new_can = ('<link rel="canonical" href="%s/%s/blog/%s.html" />\\n'
               '  <link rel="alternate" hreflang="%s" href="%s/%s/blog/%s.html" />\\n'
               '  <link rel="alternate" hreflang="pt-BR" href="%s/blog/%s.html" />\\n'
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
    h = h.replace('%s/blog/%s.html' % (SITE, slug), '%s/%s/blog/%s.html' % (SITE, loc, lslug))'''
new2 = '''    # urls internas primeiro (canonical, og:url, JSON-LD)
    h = h.replace('%s/blog/%s.html' % (SITE, slug), '%s/%s/blog/%s.html' % (SITE, loc, lslug))
    # canonical + hreflang (pt-BR/x-default apontam pro post PT)
    old_can = '<link rel="canonical" href="%s/%s/blog/%s.html" />' % (SITE, loc, lslug)
    new_can = (old_can + '\\n'
               '  <link rel="alternate" hreflang="%s" href="%s/%s/blog/%s.html" />\\n'
               '  <link rel="alternate" hreflang="pt-BR" href="%s/blog/%s.html" />\\n'
               '  <link rel="alternate" hreflang="x-default" href="%s/blog/%s.html" />'
               % (L["lang"], SITE, loc, lslug, SITE, slug, SITE, slug))
    h = h.replace(old_can, new_can, 1)
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    # profundidade: /blog/ -> /loc/blog/
    h = h.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    h = h.replace('href="../../index.html"', 'href="/%s/"' % loc)
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
    for s2, m in SLUGS.items():
        h = h.replace('href="../../blog/%s.html"' % s2, 'href="/%s/blog/%s.html"' % (loc, m[loc]))
    h = h.replace('"item": "%s/"' % SITE, '"item": "%s/%s/"' % (SITE, loc))
    h = h.replace('"item": "%s/blog/"' % SITE, '"item": "%s/%s/blog/"' % (SITE, loc))'''
assert old2 in h, 'build_post block'
h = h.replace(old2, new2)
open(f,'w',encoding='utf-8').write(h)
print('2 fixes ok')
