# -*- coding: utf-8 -*-
# Adiciona ao sitemap: /fr/ home+blog+posts, LP mae FR + 13 nichos FR, turismo nos 5 idiomas anteriores.
import io, os, re

HERE = os.path.dirname(__file__)
SM = os.path.join(HERE, "..", "..", "public", "sitemap.xml")
DOM = "https://mavix-ai.com.br"
TODAY = "2026-12-24"

SLUGS = ["clinicas","advocacia","contabilidade","taxi","vestuario","construcao",
         "farmacias","revendas","academias","educacao","imobiliarias","provedores","turismo"]
POSTS_FR = ["plusieurs-agents-whatsapp","envois-en-masse-whatsapp","chatbot-whatsapp-sans-code"]

urls = []
urls.append(("/fr/", "weekly", "0.9"))
urls.append(("/fr/blog/", "weekly", "0.7"))
for p in POSTS_FR:
    urls.append(("/fr/blog/%s.html" % p, "monthly", "0.7"))
urls.append(("/fr/lp/whatsapp/", "monthly", "0.9"))
for s in SLUGS:
    urls.append(("/fr/lp/whatsapp/%s/" % s, "monthly", "0.8"))
for loc in ["", "en", "es", "it", "pt"]:
    p = "/lp/whatsapp/turismo/" if not loc else "/%s/lp/whatsapp/turismo/" % loc
    urls.append((p, "monthly", "0.8"))

h = io.open(SM, encoding="utf-8").read()
add = []
for path, cf, pr in urls:
    loc = DOM + path
    if "<loc>%s</loc>" % loc in h:
        continue
    add.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>" % (loc, TODAY, cf, pr))
h = h.replace("</urlset>", "\n".join(add) + "\n</urlset>")
io.open(SM, "w", encoding="utf-8", newline="\n").write(h)
print("adicionadas:", len(add), "| total:", len(re.findall(r"<loc>", h)))
