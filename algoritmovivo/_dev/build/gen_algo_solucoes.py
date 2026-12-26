# -*- coding: utf-8 -*-
# /solucoes/ i18n — gera /<loc>/solucoes/<mesmo-slug>.html p/ en/es/it/pt/fr.
# Reusa pipeline de gen_algo_i18n (_t, _strip, _switch, dicts).
import os, re, io, json
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
MV = os.path.abspath(os.path.join(HERE, "..", "..", "public"))
SITE = "https://algoritmovivo.com.br"

import gen_algo_i18n as G
from algo_i18n_p_solucoes import SOLUCOES_T, S_META

SLUGS = ["whatsapp-chatbot", "agentes-de-ia", "integracao-erp",
         "sistemas-clinicas", "telefonia-voip", "voicebot"]

# msgs do wademo (JS single-quoted — _t nao pega; replace explicito)
WADEMO = {k: v for k, v in SOLUCOES_T.items() if any(x in k for x in
          ("Olá, Maria", "Preciso remarcar", "horários livres", "Quinta 15h30",
           "Remarcado para quinta", "Remarcação registrada"))}


def _ld(h, slug, loc, L):
    """JSON-LD: urls/locale/nomes traduzidos via json round-trip."""
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S)
    if not m:
        return h
    data = json.loads(m.group(2))
    M = S_META[slug]
    url = "%s/%s/solucoes/%s.html" % (SITE, loc, slug)
    crumb_names = {"Início": SOLUCOES_T["Início"][loc],
                   "Soluções": SOLUCOES_T["Soluções"][loc] if "Soluções" in SOLUCOES_T else None,
                   }
    for node in data.get("@graph", []):
        t = node.get("@type")
        if t == "Service":
            node["name"] = M["name"][loc]
            node["serviceType"] = M["serviceType"][loc]
            node["description"] = M["lddesc"][loc]
            node["url"] = url
            node["@id"] = url + "#service"
            node["areaServed"]["name"] = {"en": "Brazil", "es": "Brasil", "it": "Brasile",
                                          "pt": "Brasil", "fr": "Brésil"}[loc]
        elif t == "WebPage":
            node["name"] = M["wpname"][loc]
            node["url"] = url
            node["@id"] = url + "#webpage"
            node["inLanguage"] = L["lang"]
        elif t == "BreadcrumbList":
            for it in node["itemListElement"]:
                p = it["position"]
                if p == 1:
                    it["name"] = SOLUCOES_T["Início"][loc]
                    it["item"] = "%s/%s/" % (SITE, loc)
                elif p == 2:
                    it["name"] = G.ACHROME_T["Soluções"][loc]
                    it["item"] = "%s/%s/#solucoes" % (SITE, loc)
                elif p == 3:
                    it["name"] = M["crumb"][loc]
                    it["item"] = url
    js = json.dumps(data, ensure_ascii=False, indent=2)
    return h[:m.start(2)] + "\n  " + js + "\n  " + h[m.end(2):]


def build_solucao(slug, loc):
    L = G.LOCALES[loc]
    M = S_META[slug]
    h = io.open(os.path.join(MV, "solucoes", slug + ".html"), encoding="utf-8").read()
    h = G._strip(h)
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    # metas
    h = re.sub(r'<title>[^<]*</title>', '<title>' + M["title"][loc] + '</title>', h, count=1)
    desc = M["desc"][loc].replace('"', "'")
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + desc + '"', h, count=1)
    ogd = M["ogdesc"][loc].replace('"', "'")
    for attr in ("og:description", "twitter:description"):
        h = re.sub(attr + r'" content="[^"]*"', attr + '" content="' + ogd + '"', h, count=1)
    for attr in ("og:title", "twitter:title"):
        h = re.sub(attr + r'" content="[^"]*"',
                   attr + '" content="' + M["title"][loc] + '"', h, count=1)
    # canonical + hreflang (mesmo path em todos os locales)
    url = "%s/%s/solucoes/%s.html" % (SITE, loc, slug)
    old_can = '<link rel="canonical" href="%s/solucoes/%s.html" />' % (SITE, slug)
    block = ['<link rel="alternate" hreflang="pt-BR" href="%s/solucoes/%s.html" />' % (SITE, slug)]
    for l2 in G.ORDER:
        block.append('<link rel="alternate" hreflang="%s" href="%s/%s/solucoes/%s.html" />'
                     % (G.LOCALES[l2]["lang"], SITE, l2, slug))
    block.append('<link rel="alternate" hreflang="x-default" href="%s/solucoes/%s.html" />' % (SITE, slug))
    assert old_can in h, slug
    h = h.replace(old_can, '<link rel="canonical" href="%s" />\n  %s' % (url, "\n  ".join(block)), 1)
    h = h.replace('og:url" content="%s/solucoes/%s.html"' % (SITE, slug),
                  'og:url" content="%s"' % url)
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    # profundidade: /solucoes/ -> /<loc>/solucoes/
    h = h.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    h = h.replace('href="../../#', 'href="/%s/#' % loc)
    h = re.sub(r'href="\.\./\.\./"', 'href="/%s/"' % loc, h)
    # blog links -> versao do locale (ou index do blog do locale)
    for s2, m2 in G.ALL_SLUGS.items():
        tgt = ('/%s/blog/%s.html' % (loc, m2[loc])) if loc in m2 else ('/%s/blog/' % loc)
        h = h.replace('href="../../blog/%s.html"' % s2, 'href="%s"' % tgt)
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
    h = re.sub(r'href="\.\./\.\./blog/[a-z0-9-]+\.html"', 'href="/%s/blog/"' % loc, h)
    h = h.replace('href="/blog/"', 'href="/%s/blog/"' % loc)  # nav item
    # lp existe nos 5 locales; live so pt-BR -> /live/ absoluto (conv. do blog)
    h = h.replace('href="../../lp/', 'href="/%s/lp/' % loc)
    h = h.replace('href="../../live/"', 'href="/live/"')
    # privacidade/calculadora/ferramentas: so pt-BR (raiz) — ../../ ja resolve certo
    # JSON-LD
    h = _ld(h, slug, loc, L)
    # switcher + footer lang; target = mesma pagina no outro locale
    h = G._switch(h, loc, lambda l2: "/%s/solucoes/%s.html" % (l2, slug))
    # flag pt-BR -> pagina pt-BR (nav_lang fixa "/")
    h = h.replace('<a href="/" hreflang="pt-BR"', '<a href="/solucoes/%s.html" hreflang="pt-BR"' % slug)
    # traducao de corpo + chrome
    h = G._t(h, [SOLUCOES_T, G.ACHROME_T, G.META_FLAT] + list(G.POST_T.values()), loc)
    # msgs JS do wademo (single-quoted)
    for pt, tr in WADEMO.items():
        if loc in tr:
            h = h.replace("txt: '%s'" % pt, "txt: '%s'" % tr[loc])
    # wa.me prefill localizado
    h = re.sub(r'(wa\.me/\d+\?text=)[A-Za-z0-9%]+',
               lambda mm: mm.group(1) + quote(M["watext"][loc]), h)
    if loc == "pt":
        h = G.pt_pt_fix(h)
    d = os.path.join(MV, loc, "solucoes")
    os.makedirs(d, exist_ok=True)
    io.open(os.path.join(d, slug + ".html"), "w", encoding="utf-8").write(h)


def patch_ptbr(slug):
    """pt-BR: hreflang cluster + flags -> /<loc>/solucoes/<slug>."""
    f = os.path.join(MV, "solucoes", slug + ".html")
    h = io.open(f, encoding="utf-8").read()
    orig = h
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    can = '<link rel="canonical" href="%s/solucoes/%s.html" />' % (SITE, slug)
    block = [can]
    for l2 in G.ORDER:
        block.append('<link rel="alternate" hreflang="%s" href="%s/%s/solucoes/%s.html" />'
                     % (G.LOCALES[l2]["lang"], SITE, l2, slug))
    block.append('<link rel="alternate" hreflang="x-default" href="%s/solucoes/%s.html" />' % (SITE, slug))
    h = h.replace(can, "\n  ".join(block), 1)
    # nav__lang + footer__lang: /<loc>/ -> /<loc>/solucoes/<slug>.html
    for l2 in G.ORDER:
        h = h.replace('href="/%s/" hreflang="%s"' % (l2, G.LOCALES[l2]["lang"]),
                      'href="/%s/solucoes/%s.html" hreflang="%s"' % (l2, slug, G.LOCALES[l2]["lang"]))
        h = h.replace('href="/%s/" hreflang="%s">' % (l2, G.LOCALES[l2]["lang"]),
                      'href="/%s/solucoes/%s.html" hreflang="%s">' % (l2, slug, G.LOCALES[l2]["lang"]))
    if h != orig:
        io.open(f, "w", encoding="utf-8").write(h)


if __name__ == "__main__":
    for slug in SLUGS:
        patch_ptbr(slug)
        for loc in G.ORDER:
            build_solucao(slug, loc)
            print("%s/%s" % (loc, slug))
    print("DONE")
