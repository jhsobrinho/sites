# -*- coding: utf-8 -*-
# Adiciona ao sitemap todas as URLs de posts i18n (15 posts x 5 locales)
import io, os, re, sys, glob

HERE = os.path.dirname(__file__)
SM = os.path.join(HERE, "..", "..", "public", "sitemap.xml")
DOM = "https://mavix-ai.com.br"
TODAY = "2026-12-24"
BUILD = r"F:\projetos_novos\sites\algoritmovivo\_dev\build"

sys.path.insert(0, BUILD)
from i18n_dict import POST_T
for f in sorted(glob.glob(os.path.join(BUILD, "i18n_p_*.py"))):
    m = __import__(os.path.basename(f)[:-3])
    POST_T.update(getattr(m, "POST_T", {}))

urls = []
for loc in ["en", "es", "it", "pt", "fr"]:
    for slug, t in POST_T.items():
        if loc in t["slug"]:
            urls.append("/%s/blog/%s.html" % (loc, t["slug"][loc]))

h = io.open(SM, encoding="utf-8").read()
add = []
for path in urls:
    loc_url = DOM + path
    if "<loc>%s</loc>" % loc_url in h:
        continue
    add.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>" % (loc_url, TODAY))
h = h.replace("</urlset>", "\n".join(add) + "\n</urlset>")
io.open(SM, "w", encoding="utf-8", newline="\n").write(h)
print("adicionadas:", len(add), "| total:", len(re.findall(r"<loc>", h)))
