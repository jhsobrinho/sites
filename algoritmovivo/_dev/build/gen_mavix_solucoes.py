# -*- coding: utf-8 -*-
# /solucoes/ i18n do mavix: /<loc>/solucoes/<mesmo-slug>.html p/ en/es/it/pt/fr.
# Reusa pipeline de gen_mavix_i18n (_t, LOCALES, HOME_T, POST_T/SLUGS).
import os, re, io, json

HERE = os.path.dirname(os.path.abspath(__file__))
MV = os.path.abspath(os.path.join(HERE, "..", "..", "..", "mavix", "public"))
SITE = "https://mavix-ai.com.br"

import gen_mavix_i18n as G
from mavix_i18n_p_solucoes import SOLUCOES_T, S_META

SLUGS = ["whatsapp-chatbot", "agente-de-ia", "crm-embarcado",
         "plataforma-omnichannel", "integracao-erp", "sistemas-clinicas",
         "telefonia-voip", "voicebot"]

# slugs de blog com versao i18n (do pipeline mavix)
BLOG_I18N = G.SLUGS  # {slug_ptbr: {loc: slug_loc}}


def _home_nav():
    """<ul class="nav__list"> completo da home (dropdown etc.)."""
    h = io.open(os.path.join(MV, "index.html"), encoding="utf-8").read()
    m = re.search(r'(<ul class="nav__list">).*?(</ul>)', h, re.S)
    return m.group(0)


def _upgrade_nav(h, prefix="../", loc=None):
    """Troca a nav reduzida das solucoes pela nav completa da home.
    prefix: '../' (pt-BR, sobe pra home) ou '/<loc>/' (i18n)."""
    nav = _home_nav()
    # anchors "#x" -> prefix + "#x"; /blog/ e /live/ ficam pra passo posterior
    nav2 = nav.replace('href="#', 'href="%s#' % prefix)
    if loc:
        nav2 = nav2.replace('href="/blog/"', 'href="/%s/blog/"' % loc)
        nav2 = nav2.replace('href="/live/"',
                            'href="/%s/live/"' % loc if loc in ("en", "es") else 'href="/live/"')
    return re.sub(r'(<ul class="nav__list">).*?(</ul>)',
                  lambda m: nav2, h, count=1, flags=re.S)


def _sol_switch(h, loc, slug):
    """Flags apontando pra mesma pagina em cada locale."""
    nav = ['<span class="nav__lang">']
    foot = ['<span class="footer__lang">']
    items = [("", G.BR["flag"], G.BR["name"], "pt-BR",
              "/solucoes/%s.html" % slug)]
    items += [(k, v["flag"], v["name"], v["lang"],
               "/%s/solucoes/%s.html" % (k, slug)) for k, v in G.LOCALES.items()]
    for code, flag, name, hreflang, href in items:
        if code == loc:
            nav.append('<b title="%s">%s</b>' % (name, flag))
            foot.append('<b>%s %s</b>' % (flag, name))
        else:
            nav.append('<a href="%s" hreflang="%s" title="%s" aria-label="%s">%s</a>'
                       % (href, hreflang, name, name, flag))
            foot.append('<a href="%s" hreflang="%s">%s %s</a>' % (href, hreflang, flag, name))
    nav.append('</span>'); foot.append('</span>')
    nav_s = "".join(nav)
    foot_s = "".join(foot).replace("</b><a", "</b> · <a") \
                         .replace("</a><a", "</a> · <a") \
                         .replace("</a><b", "</a> · <b")
    h = re.sub(r'(<a [^>]*nav__cta[^>]*>[^<]*</a>)', r'\1 ' + nav_s, h, count=1)
    h = h.replace('<span>Feito com 💚 por', foot_s + '\n          <span>Feito com 💚 por')
    return h


def _hreflang_block(slug):
    out = ['<link rel="alternate" hreflang="pt-BR" href="%s/solucoes/%s.html" />' % (SITE, slug)]
    for l2, v in G.LOCALES.items():
        out.append('<link rel="alternate" hreflang="%s" href="%s/%s/solucoes/%s.html" />'
                   % (v["lang"], SITE, l2, slug))
    out.append('<link rel="alternate" hreflang="x-default" href="%s/solucoes/%s.html" />' % (SITE, slug))
    return "\n  ".join(out)


def _ld(h, slug, loc, L):
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', h, re.S)
    if not m:
        return h
    data = json.loads(m.group(2))
    M = S_META[slug]
    url = "%s/%s/solucoes/%s.html" % (SITE, loc, slug)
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
                    it["name"] = G.HOME_T["Soluções"][loc]
                    it["item"] = "%s/%s/#solucoes" % (SITE, loc)
                elif p == 3:
                    it["name"] = M["crumb"][loc]
                    it["item"] = url
    js = json.dumps(data, ensure_ascii=False, indent=2)
    return h[:m.start(2)] + "\n  " + js + "\n  " + h[m.end(2):]


def patch_ptbr(slug):
    """pt-BR: nav completa + switcher + hreflang cluster (idempotente)."""
    f = os.path.join(MV, "solucoes", slug + ".html")
    h = io.open(f, encoding="utf-8").read()
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = re.sub(r'\s*<span class="nav__lang">.*?</span>', '', h)
    h = re.sub(r'\s*<span class="footer__lang">.*?</span>', '', h)
    h = _upgrade_nav(h, prefix="../")
    can = '<link rel="canonical" href="%s/solucoes/%s.html" />' % (SITE, slug)
    assert can in h, slug
    h = h.replace(can, can + '\n  ' + _hreflang_block(slug), 1)
    h = _sol_switch(h, "", slug)
    io.open(f, "w", encoding="utf-8").write(h)


def build_solucao(slug, loc):
    L = G.LOCALES[loc]
    M = S_META[slug]
    h = io.open(os.path.join(MV, "solucoes", slug + ".html"), encoding="utf-8").read()
    # fonte ja patcheada -> limpa switcher/hreflang
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = re.sub(r'\s*<span class="nav__lang">.*?</span>', '', h)
    h = re.sub(r'\s*<span class="footer__lang">.*?</span>', '', h)
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    # metas
    h = re.sub(r'<title>[^<]*</title>', '<title>' + M["title"][loc] + '</title>', h, count=1)
    desc = M["desc"][loc].replace('"', "'")
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + desc + '"', h, count=1)
    ogd = M["ogdesc"][loc].replace('"', "'")
    h = re.sub(r'og:description" content="[^"]*"', 'og:description" content="' + ogd + '"', h, count=1)
    h = re.sub(r'twitter:description" content="[^"]*"', 'twitter:description" content="' + ogd + '"', h, count=1)
    h = re.sub(r'og:title" content="[^"]*"', 'og:title" content="' + M["title"][loc] + '"', h, count=1)
    h = re.sub(r'twitter:title" content="[^"]*"', 'twitter:title" content="' + M["title"][loc] + '"', h, count=1)
    h = re.sub(r'<h1>[^<]*</h1>', '<h1>' + M["h1"][loc] + '</h1>', h, count=1)
    # canonical + hreflang
    url = "%s/%s/solucoes/%s.html" % (SITE, loc, slug)
    old_can = '<link rel="canonical" href="%s/solucoes/%s.html" />' % (SITE, slug)
    assert old_can in h, slug
    h = h.replace(old_can, '<link rel="canonical" href="%s" />\n  %s' % (url, _hreflang_block(slug)), 1)
    h = h.replace('og:url" content="%s/solucoes/%s.html"' % (SITE, slug), 'og:url" content="%s"' % url)
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    # nav: versao do locale (fonte pt-BR tem '../' -> ajusta)
    h = _upgrade_nav(h, prefix="/%s/" % loc, loc=loc)
    # profundidade: /solucoes/ -> /<loc>/solucoes/
    h = h.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    # anchors home + index raiz
    h = h.replace('href="../../#', 'href="/%s/#' % loc)
    h = re.sub(r'href="\.\./\.\./"', 'href="/%s/"' % loc, h)
    # nav ja veio com /loc/# — o replace acima de href="../# nao pega (ja '/'); garante:
    # (nav i18n gerada por _upgrade_nav com prefix '/<loc>/' -> ok)
    # blog links -> versao do locale ou index
    for s2 in BLOG_I18N:
        tgt = '/%s/blog/%s.html' % (loc, BLOG_I18N[s2][loc])
        h = h.replace('href="../../blog/%s.html"' % s2, 'href="%s"' % tgt)
    h = re.sub(r'href="\.\./\.\./blog/[a-z0-9-]+\.html"', 'href="/%s/blog/"' % loc, h)
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
    # live: so en/es tem /loc/live/
    if loc in ("en", "es"):
        h = h.replace('href="../../live/"', 'href="/%s/live/"' % loc)
    else:
        h = h.replace('href="../../live/"', 'href="/live/"')
    # privacidade/calculadora/termos/ferramentas: so pt-BR -> ../../ resolve na raiz
    # JSON-LD + switcher + traducao
    h = _ld(h, slug, loc, L)
    h = _sol_switch(h, loc, slug)
    h = G._t(h, [SOLUCOES_T, G.HOME_T] + list(G.POST_T.values()), loc)
    d = os.path.join(MV, loc, "solucoes")
    os.makedirs(d, exist_ok=True)
    io.open(os.path.join(d, slug + ".html"), "w", encoding="utf-8").write(h)


if __name__ == "__main__":
    for slug in SLUGS:
        patch_ptbr(slug)
        for loc in G.LOCALES:
            build_solucao(slug, loc)
            print("%s/%s" % (loc, slug))
    print("DONE")
