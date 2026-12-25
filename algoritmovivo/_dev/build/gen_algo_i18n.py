# -*- coding: utf-8 -*-
# i18n do algoritmovivo.com.br — mesmo pipeline do mavix.
# Gera: /fr/ home + blog index + posts (dicts algo_i18n_p_*.py),
# e patcha switcher+hreflang (com fr) em TODAS as paginas.
import os, re, io, glob

HERE = os.path.dirname(os.path.abspath(__file__))
MV = os.path.abspath(os.path.join(HERE, "..", "..", "public"))
SITE = "https://algoritmovivo.com.br"

LOCALES = {
 "en": {"lang": "en", "og": "en_US", "flag": "🇺🇸", "name": "English"},
 "es": {"lang": "es", "og": "es_ES", "flag": "🇪🇸", "name": "Español"},
 "it": {"lang": "it", "og": "it_IT", "flag": "🇮🇹", "name": "Italiano"},
 "pt": {"lang": "pt-PT", "og": "pt_PT", "flag": "🇵🇹", "name": "Português (PT)"},
 "fr": {"lang": "fr", "og": "fr_FR", "flag": "🇫🇷", "name": "Français"},
}
ORDER = ["en", "es", "it", "pt", "fr"]

from algo_chrome import ACHROME_T, loc_date, loc_readtime

# dicts de posts traduzidos: algo_i18n_p_<slug>.py -> POST_T/META_T
POST_T, META_T, AHOME_T, LIVE_T = {}, {}, {}, {}
for _f in sorted(glob.glob(os.path.join(HERE, "algo_i18n_p_*.py"))):
    _mod = __import__(os.path.basename(_f)[:-3])
    for _k, _v in getattr(_mod, "POST_T", {}).items():
        POST_T.setdefault(_k, {}).update(_v)
    META_T.update(getattr(_mod, "META_T", {}))
    AHOME_T.update(getattr(_mod, "HOME_T", {}))
    LIVE_T.update(getattr(_mod, "LIVE_T", {}))
    for _s, _d in getattr(_mod, "PT_DESC", {}).items():
        META_T.setdefault(_s, {}).setdefault("desc", {})["pt"] = _d

# excerpts dos cards (blog index + relacionados) = meta description do post PT
def _noq(d):
    return {l2: v2.replace('"', "'") for l2, v2 in d.items()}
META_FLAT = {}
for _slug, _meta in META_T.items():
    if "desc" not in _meta:
        continue
    try:
        _h = io.open(os.path.join(MV, "blog", _slug + ".html"), encoding="utf-8").read()
        _m = re.search(r'name="description" content="([^"]*)"', _h)
        if _m:
            _d = _noq(_meta["desc"])
            META_FLAT[_m.group(1)] = _d
            META_FLAT[_m.group(1).replace("&quot;", '"').replace("&eacute;", "é")] = _d
    except OSError:
        pass
# excerpt proprio do card no blog/index (pode diferir da meta desc)
import html as _htmllib
try:
    _idx = io.open(os.path.join(MV, "blog", "index.html"), encoding="utf-8").read()
    for _m2 in re.finditer(r'href="([a-z0-9-]+)\.html"[^>]*>.*?<p>(.*?)</p>', _idx, re.S):
        _s, _exc = _m2.group(1), _htmllib.unescape(_m2.group(2).strip())
        if _s in META_T and "desc" in META_T[_s]:
            META_FLAT[_exc] = _noq(META_T[_s]["desc"])
except OSError:
    pass

# slugs dos 3 posts que ja existem traduzidos (feitos a mao)
SLUGS = {
 "varios-atendentes-whatsapp": {"en": "multiple-agents-whatsapp", "es": "varios-agentes-whatsapp",
                                "it": "piu-operatori-whatsapp", "pt": "varios-agentes-whatsapp",
                                "fr": "plusieurs-agents-whatsapp"},
 "disparo-em-massa-whatsapp": {"en": "whatsapp-bulk-messaging", "es": "envios-masivos-whatsapp",
                               "it": "invii-di-massa-whatsapp", "pt": "envios-em-massa-whatsapp",
                               "fr": "envois-en-masse-whatsapp"},
 "chatbot-whatsapp-sem-codigo": {"en": "whatsapp-chatbot-no-code", "es": "chatbot-whatsapp-sin-codigo",
                                 "it": "chatbot-whatsapp-senza-codice", "pt": "chatbot-whatsapp-sem-codigo",
                                 "fr": "chatbot-whatsapp-sans-code"},
}
for _s, _t in POST_T.items():
    SLUGS.setdefault(_s, {}).update(_t["slug"])
# slug valido por locale (posts sem versao do idioma nao entram)
ALL_SLUGS = {s: m for s, m in SLUGS.items()}

def post_url(slug, loc):
    if loc == "pt-BR":
        return "/blog/%s.html" % slug if slug in ALL_SLUGS else "/blog/"
    return "/%s/blog/%s.html" % (loc, ALL_SLUGS[slug][loc]) if slug in ALL_SLUGS and loc in ALL_SLUGS[slug] else "/%s/" % loc

def nav_lang(loc, target_fn):
    """nav__lang: <b> idioma atual + <a> pros outros, target_fn(loc2)->path"""
    parts = ['<span class="nav__lang">']
    if loc == "pt-BR":
        parts.append('<b title="Português">🇧🇷</b>')
    else:
        parts.append('<a href="/" hreflang="pt-BR" title="Português" aria-label="Português">🇧🇷</a>')
    for l2 in ORDER:
        v = LOCALES[l2]
        if l2 == loc:
            parts.append('<b title="%s">%s</b>' % (v["name"], v["flag"]))
        else:
            parts.append('<a href="%s" hreflang="%s" title="%s" aria-label="%s">%s</a>'
                         % (target_fn(l2), v["lang"], v["name"], v["name"], v["flag"]))
    parts.append('</span>')
    return "".join(parts)

def foot_lang(loc, target_fn):
    parts = ['<span class="footer__lang">']
    if loc == "pt-BR":
        parts.append('<b>🇧🇷 Português</b>')
    else:
        parts.append('<a href="/" hreflang="pt-BR">🇧🇷 Português</a>')
    for l2 in ORDER:
        v = LOCALES[l2]
        if l2 == loc:
            parts.append('<b>%s %s</b>' % (v["flag"], v["name"]))
        else:
            parts.append('<a href="%s" hreflang="%s">%s %s</a>' % (target_fn(l2), v["lang"], v["flag"], v["name"]))
    parts.append('</span>')
    return " · ".join(parts) if False else parts[0] + " · ".join(parts[1:]) + "</span>"

def hreflang_block(path=""):
    out = ['<link rel="alternate" hreflang="pt-BR" href="%s/%s" />' % (SITE, path)]
    for l2 in ORDER:
        out.append('<link rel="alternate" hreflang="%s" href="%s/%s/%s" />'
                   % (LOCALES[l2]["lang"], SITE, l2, path))
    out.append('<link rel="alternate" hreflang="x-default" href="%s/%s" />' % (SITE, path))
    return "\n  ".join(out)

def _t(html, dicts, loc):
    for d in dicts:
        for pt, tr in sorted(d.items(), key=lambda kv: -len(kv[0])):
            if not isinstance(tr, dict) or loc not in tr:
                continue
            pat = re.compile(">(\\s*)" + re.escape(pt) + "(\\s*)<")
            html = pat.sub(lambda m: ">" + m.group(1) + tr[loc] + m.group(2) + "<", html)
    for d in dicts:
        for pt, tr in sorted(d.items(), key=lambda kv: -len(kv[0])):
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

def _strip(h):
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = re.sub(r'\s*<span class="nav__lang">.*?</span>', '', h, flags=re.S)
    h = re.sub(r'\s*<span class="footer__lang">.*?</span>', '', h, flags=re.S)
    return h

def _switch(h, loc, target_fn):
    h = re.sub(r'(<a [^>]*nav__cta[^>]*>[^<]*</a>)',
               r'\1 ' + nav_lang(loc, target_fn), h, count=1)
    h = h.replace('<span>Feito com 💚 em', foot_lang(loc, target_fn) + '\n          <span>Feito com 💚 em', 1)
    h = h.replace('<span>Made with 💚', foot_lang(loc, target_fn) + '\n          <span>Made with 💚', 1)
    return h

def build_post(slug, loc):
    L = LOCALES[loc]
    t = POST_T[slug]
    lslug = t["slug"][loc]
    h = io.open(os.path.join(MV, "blog", slug + ".html"), encoding="utf-8").read()
    h = _strip(h)
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    desc_loc = META_T[slug]["desc"][loc]
    if loc == "pt": desc_loc = pt_pt_fix(desc_loc)
    desc_attr = desc_loc.replace('"', "'")
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + desc_attr + '"', h, count=1)
    for attr in ("og:description", "twitter:description"):
        h = re.sub(attr + r'" content="[^"]*"',
                   attr + '" content="' + desc_attr + '"', h, count=1)
    for attr in ("og:title", "twitter:title"):
        h = re.sub(attr + r'" content="[^"]*"',
                   attr + '" content="' + t["title"][loc] + '"', h, count=1)
    h = re.sub(r'<title>[^<]*</title>', '<title>' + t["title"][loc] + ' | Algoritmo Vivo</title>', h, count=1)
    h = h.replace('%s/blog/%s.html' % (SITE, slug), '%s/%s/blog/%s.html' % (SITE, loc, lslug))
    old_can = '<link rel="canonical" href="%s/%s/blog/%s.html" />' % (SITE, loc, lslug)
    block = ['<link rel="alternate" hreflang="pt-BR" href="%s/blog/%s.html" />' % (SITE, slug)]
    for loc2 in ORDER:
        if loc2 in ALL_SLUGS[slug]:
            block.append('<link rel="alternate" hreflang="%s" href="%s/%s/blog/%s.html" />'
                         % (LOCALES[loc2]["lang"], SITE, loc2, ALL_SLUGS[slug][loc2]))
    block.append('<link rel="alternate" hreflang="x-default" href="%s/blog/%s.html" />' % (SITE, slug))
    h = h.replace(old_can, old_can + '\n  ' + '\n  '.join(block), 1)
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    # profundidade: /blog/ -> /<loc>/blog/
    h = h.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    h = h.replace('href="../../index.html"', 'href="/%s/"' % loc)
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
    for s2, m in ALL_SLUGS.items():
        if loc in m:
            h = h.replace('href="../../blog/%s.html"' % s2, 'href="/%s/blog/%s.html"' % (loc, m[loc]))
    h = re.sub(r'href="\.\./\.\./blog/[a-z0-9-]+\.html"', 'href="/%s/blog/"' % loc, h)
    loc_slugs = {m[loc] for m in ALL_SLUGS.values() if loc in m}
    def _fix_rel(m):
        s = m.group(1)
        if s in ALL_SLUGS and loc in ALL_SLUGS[s]:
            return 'href="%s.html"' % ALL_SLUGS[s][loc]
        if s in loc_slugs:
            return m.group(0)
        return 'href="/%s/blog/"' % loc
    h = re.sub(r'href="([a-z0-9-]+)\.html"', _fix_rel, h)
    h = h.replace('"item": "%s/"' % SITE, '"item": "%s/%s/"' % (SITE, loc))
    h = h.replace('"item": "%s/blog/"' % SITE, '"item": "%s/%s/blog/"' % (SITE, loc))
    h = h.replace('"inLanguage": "pt-BR"', '"inLanguage": "%s"' % L["lang"])
    h = _switch(h, loc, lambda l2: post_url(slug, l2))
    h = _t(h, [ACHROME_T, META_FLAT] + [t2 for t2 in POST_T.values()], loc)
    # data + leitura localizadas
    if "date" in t:
        h = re.sub(r'>\s*\d+ de \w+ de \d+\s*<', '>' + loc_date(t["date"], loc) + '<', h, count=1)
    if "rt" in t:
        h = re.sub(r'>\s*\d+ min de leitura\s*<', '>' + loc_readtime(t["rt"], loc) + '<', h, count=1)
    # JSON-LD description + breadcrumb + headline (aspas escapadas)
    desc_esc = desc_loc.replace('"', '\\"')
    h = re.sub(r'("description": ")(?:[^"\\]|\\.)*(")',
               lambda mm: mm.group(1) + desc_esc + mm.group(2), h)
    h = re.sub(r'("headline": ")(?:[^"\\]|\\.)*(")',
               lambda mm: mm.group(1) + t["title"][loc].replace('"', '\\"') + mm.group(2), h)
    h = re.sub(r'("position":\s*3[^}]*?"name":\s*")(?:[^"\\]|\\.)*(")',
               lambda mm: mm.group(1) + t["title"][loc].replace('"', '\\"') + mm.group(2), h)
    d = os.path.join(MV, loc, "blog")
    os.makedirs(d, exist_ok=True)
    io.open(os.path.join(d, lslug + ".html"), "w", encoding="utf-8").write(h)

def build_blog_index(loc):
    L = LOCALES[loc]
    h = io.open(os.path.join(MV, "blog", "index.html"), encoding="utf-8").read()
    h = _strip(h)
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    h = h.replace('<link rel="canonical" href="%s/blog/" />' % SITE,
                  '<link rel="canonical" href="%s/%s/blog/" />\n  %s' % (SITE, loc, hreflang_block("blog/")), 1)
    h = h.replace('og:url" content="%s/blog/"' % SITE, 'og:url" content="%s/%s/blog/"' % (SITE, loc))
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    h = h.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    h = h.replace('href="../../index.html"', 'href="/%s/"' % loc)
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
    for s2, m in ALL_SLUGS.items():
        if loc in m:
            h = h.replace('href="../../blog/%s.html"' % s2, 'href="/%s/blog/%s.html"' % (loc, m[loc]))
            h = h.replace('href="%s.html"' % s2, 'href="%s.html"' % m[loc])
    h = re.sub(r'href="(?:\.\./\.\./blog/)?[a-z0-9-]+\.html"', 'href="/%s/blog/"' % loc, h)
    # mas os links validos traduzidos voltam
    for s2, m in ALL_SLUGS.items():
        if loc in m:
            # cards: href="slug-pt.html" -> slug loc
            h = h.replace('href="/%s/blog/"' % loc, 'href="/%s/blog/"' % loc)  # noop safety
    h = _switch(h, loc, lambda l2: "/%s/blog/" % l2)
    h = _t(h, [ACHROME_T, META_FLAT] + [t2 for t2 in POST_T.values()], loc)
    h = h.replace('"item": "%s/"' % SITE, '"item": "%s/%s/"' % (SITE, loc))
    h = h.replace('"item": "%s/blog/"' % SITE, '"item": "%s/%s/blog/"' % (SITE, loc))
    d = os.path.join(MV, loc, "blog")
    os.makedirs(d, exist_ok=True)
    io.open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)

def build_home(loc):
    L = LOCALES[loc]
    h = io.open(os.path.join(MV, "index.html"), encoding="utf-8").read()
    h = _strip(h)
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="' + AHOME_T["__desc__"][loc] + '"', h, count=1)
    h = re.sub(r'og:description" content="[^"]*"',
               'og:description" content="' + AHOME_T["__desc__"][loc] + '"', h, count=1)
    h = re.sub(r'twitter:description" content="[^"]*"',
               'twitter:description" content="' + AHOME_T["__desc__"][loc] + '"', h, count=1)
    h = re.sub(r'<title>[^<]*</title>', '<title>' + AHOME_T["__title__"][loc] + '</title>', h, count=1)
    h = re.sub(r'og:title" content="[^"]*"',
               'og:title" content="' + AHOME_T["__title__"][loc] + '"', h, count=1)
    h = re.sub(r'twitter:title" content="[^"]*"',
               'twitter:title" content="' + AHOME_T["__title__"][loc] + '"', h, count=1)
    h = h.replace('<link rel="canonical" href="%s/" />' % SITE,
                  '<link rel="canonical" href="%s/%s/" />\n  %s' % (SITE, loc, hreflang_block()), 1)
    h = h.replace('og:url" content="%s/"' % SITE, 'og:url" content="%s/%s/"' % (SITE, loc))
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    # profundidade
    h = h.replace('"assets/', '"../assets/').replace('"../assets/', '"../assets/')
    for p in ["solucoes/", "blog/", "ferramentas/", "live/",
              "calculadora.html", "privacidade.html", "termos-uso.html", "admin.html", "lp/"]:
        h = h.replace('href="' + p, 'href="../' + p)
    h = h.replace('href="../blog/"', 'href="/%s/blog/"' % loc)
    h = _switch(h, loc, lambda l2: "/%s/" % l2)
    h = _t(h, [ACHROME_T, AHOME_T], loc)
    d = os.path.join(MV, loc)
    os.makedirs(d, exist_ok=True)
    io.open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)

def pt_pt_fix(h):
    """pt-BR -> pt-PT lexical nos posts antigos gerados antes do pipeline."""
    h = re.sub(r"\b[Ee]quipes\b", lambda m: "Equipas" if m.group(0)[0].isupper() else "equipas", h)
    h = re.sub(r"\b[Ee]quipe\b", lambda m: "Equipa" if m.group(0)[0].isupper() else "equipa", h)
    h = re.sub(r"\b[Cc]elulares\b", lambda m: "Telemóveis" if m.group(0)[0].isupper() else "telemóveis", h)
    h = re.sub(r"\b[Cc]elular\b", lambda m: "Telemóvel" if m.group(0)[0].isupper() else "telemóvel", h)
    h = re.sub(r"\b[Cc]ontatos\b(?!@)", lambda m: "Contactos" if m.group(0)[0].isupper() else "contactos", h)
    h = re.sub(r"\b[Cc]ontato\b(?!@)", lambda m: "Contacto" if m.group(0)[0].isupper() else "contacto", h)
    h = re.sub(r"\b[Pp]ra\b", lambda m: "Para" if m.group(0)[0].isupper() else "para", h)
    h = re.sub(r"\b[Pp]ro\b", lambda m: "Para o" if m.group(0)[0].isupper() else "para o", h)
    h = h.replace("para a equipa", "para a equipa")
    h = h.replace("para equipa", "para a equipa")
    h = h.replace("a equipa", "a equipa")
    h = re.sub(r"\bcadastrar\b", "registar", h)
    h = re.sub(r"\b[Tt]reinamento\b", lambda m: "Formação" if m.group(0)[0].isupper() else "formação", h)
    return h

def build_live(loc):
    """LP /live/ (Mavix Live) -> /en/live/ /es/live/ — cluster: pt-BR + en + es."""
    L = LOCALES[loc]
    h = io.open(os.path.join(MV, "live", "index.html"), encoding="utf-8").read()
    h = _strip(h)
    h = h.replace('<html lang="pt-BR"', '<html lang="' + L["lang"] + '"')
    old_can = '<link rel="canonical" href="%s/live/" />' % SITE
    block = ['<link rel="alternate" hreflang="pt-BR" href="%s/live/" />' % SITE]
    for l2 in ("en", "es"):
        block.append('<link rel="alternate" hreflang="%s" href="%s/%s/live/" />'
                     % (LOCALES[l2]["lang"], SITE, l2))
    block.append('<link rel="alternate" hreflang="x-default" href="%s/live/" />' % SITE)
    h = h.replace(old_can, '<link rel="canonical" href="%s/%s/live/" />\n  %s'
                  % (SITE, loc, "\n  ".join(block)))
    h = h.replace('og:url" content="%s/live/"' % SITE, 'og:url" content="%s/%s/live/"' % (SITE, loc))
    h = h.replace('og:locale" content="pt_BR"', 'og:locale" content="' + L["og"] + '"')
    h = h.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
    h = h.replace('href="../../index.html"', 'href="/%s/"' % loc)
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
    h = h.replace('href="../../privacidade.html"', 'href="/%s/"' % loc)
    h = _switch(h, loc, lambda l2: "/%s/live/" % l2 if l2 in ("en", "es") else "/%s/" % l2)
    h = _t(h, [LIVE_T, ACHROME_T, META_FLAT], loc)
    h = h.replace("lang: 'pt'", "lang: '%s'" % loc)
    d = os.path.join(MV, loc, "live")
    os.makedirs(d, exist_ok=True)
    io.open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)

def patch_page(f, target_fn, cluster_path=None):
    """Reemite switcher+hreflang com os 5 idiomas numa pagina existente."""
    h = io.open(f, encoding="utf-8").read()
    orig = h
    h = _strip(h)
    loc_of = "pt-BR"
    m = re.search(r'<html lang="([a-zA-Z-]+)"', h)
    if m:
        loc_of = m.group(1)
    loc = next((l for l in ORDER if LOCALES[l]["lang"] == loc_of), "pt-BR")
    h = _switch(h, loc, target_fn)
    if loc != "pt-BR":
        # traduz leftovers de chrome (ferramentas, cards) nas paginas i18n antigas
        h = _t(h, [ACHROME_T, META_FLAT] + [t2 for t2 in POST_T.values()], loc)
    if loc == "pt":
        h = pt_pt_fix(h)
    if cluster_path is not None:
        # cluster_path pode ser str (mesmo path em todos) ou dict loc->path
        if callable(cluster_path):
            block = ['<link rel="alternate" hreflang="pt-BR" href="%s" />' % cluster_path("pt-BR")]
            for l2 in ORDER:
                _u = cluster_path(l2)
                if _u is None:
                    continue
                block.append('<link rel="alternate" hreflang="%s" href="%s" />'
                             % (LOCALES[l2]["lang"], _u))
            block.append('<link rel="alternate" hreflang="x-default" href="%s" />' % cluster_path("pt-BR"))
        else:
            block = [hreflang_block(cluster_path).replace("\n  ", "\n  ")]
        h = h.replace('</head>', '  ' + "\n  ".join(block) + '\n</head>', 1)
    if h != orig:
        io.open(f, "w", encoding="utf-8").write(h)
        return True
    return False

NEW_URLS = []
if __name__ == "__main__":
    # 1) posts novos x todos os locales definidos no dict + compartilhados x fr
    for slug, t in POST_T.items():
        for loc in ORDER:
            if loc in t["slug"]:
                build_post(slug, loc)
                NEW_URLS.append("/%s/blog/%s.html" % (loc, t["slug"][loc]))
    # 2) blog index nos 5 idiomas + home fr
    for loc in ORDER:
        build_blog_index(loc)
        NEW_URLS.append("/%s/blog/" % loc)
    build_home("fr")
    NEW_URLS.append("/fr/")
    for loc in ("en", "es"):
        build_live(loc)
        NEW_URLS.append("/%s/live/" % loc)
    # 3) patch: switcher+hreflang com fr em TODAS as paginas existentes
    n = 0
    for f in glob.glob(os.path.join(MV, "**", "*.html"), recursive=True):
        rel = os.path.relpath(f, MV).replace("\\", "/")
        if rel in ("404.html", "admin.html") or rel.startswith("google"):
            continue
        parts = rel.split("/")
        # blog post traduzido
        if len(parts) == 3 and parts[1] == "blog" and parts[0] in ORDER:
            slug_pt = next((s for s, m in ALL_SLUGS.items() if m.get(parts[0]) == parts[2][:-5]), None)
            if slug_pt:
                loc = parts[0]
                n += patch_page(f, lambda l2, s=slug_pt: post_url(s, l2),
                                lambda l2: SITE + post_url(slug_pt, l2))
                continue
        # post pt
        if len(parts) == 2 and parts[0] == "blog" and parts[1].endswith(".html"):
            slug = parts[1][:-5]
            if slug in ALL_SLUGS:
                n += patch_page(f, lambda l2, s=slug: post_url(s, l2),
                                lambda l2: SITE + post_url(slug, l2))
            else:
                n += patch_page(f, lambda l2: "/%s/" % l2)
            continue
        if rel == "blog/index.html":
            n += patch_page(f, lambda l2: "/%s/blog/" % l2, "blog/")
            continue
        if rel == "index.html":
            n += patch_page(f, lambda l2: "/%s/" % l2, "")
            continue
        for loc in ORDER:
            if rel == "%s/index.html" % loc:
                n += patch_page(f, lambda l2: "/%s/" % l2, "")
                break
            if rel == "%s/blog/index.html" % loc:
                n += patch_page(f, lambda l2: "/%s/blog/" % l2, "blog/")
                break
        else:
            if rel == "live/index.html" or (parts[0] in ("en", "es") and rel == parts[0] + "/live/index.html"):
                def _live(l2):
                    if l2 == "pt-BR": return SITE + "/live/"
                    if l2 in ("en", "es"): return SITE + "/%s/live/" % l2
                    return None
                n += patch_page(f, lambda l2: "/%s/live/" % l2 if l2 in ("en", "es") else "/%s/" % l2,
                                _live)
                continue
            # demais paginas (solucoes, ferramentas, lp): switcher -> homes
            n += patch_page(f, lambda l2: "/%s/" % l2)
    print("geradas:", len(NEW_URLS), "| patcheadas:", n)
    io.open(os.path.join(HERE, "_algo_newurls.txt"), "w", encoding="utf-8").write("\n".join(NEW_URLS))
