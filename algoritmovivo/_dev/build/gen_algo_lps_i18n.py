#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LPs i18n do algoritmovivo:
   /{loc}/lp/whatsapp/            (mae)   en/it/pt/fr (es ja existia -> regen uniforme)
   /{loc}/lp/whatsapp/<nicho>/    13 nichos x 5 idiomas
   Estrategia: pagina pt-BR -> _t(LP_T + SEG pt->loc + ACHROME) + head/hreflang/paths.
"""
import io, os, re, sys, glob
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import gen_algo_i18n as G   # reusa _t, _strip, _switch, hreflang_block, LOCALES, ORDER, SITE, MV, ACHROME_T, META_FLAT, pt_pt_fix
from lp_segments import SEG
from algo_lp_t import LP_T, LP_DESC, LP_TITLE, LP_BADGE, LP_WA, WA_DIAG_PRE

# JSON-LD about.name (Service) por locale
ABOUT = {"en": "Automated AI customer service on WhatsApp",
         "es": "Atención automatizada con IA en WhatsApp",
         "it": "Assistenza automatizzata con IA su WhatsApp",
         "pt": "Atendimento automatizado com IA no WhatsApp",
         "fr": "Service client automatisé par IA sur WhatsApp"}

SEG_LOC = {}
for loc in ("en", "es", "it", "pt", "fr"):
    mod = __import__("lp_segments_" + loc)
    SEG_LOC[loc] = getattr(mod, "SEG_" + loc.upper(), None) or getattr(mod, "SEG")

PUB = os.path.join(HERE, "..", "..", "public")
SITE = "https://algoritmovivo.com.br"
LIVE_LOCS = ("en", "es")           # /en/live/ e /es/live/ existem
NICHES_PT = list(SEG.keys())       # 13 (inclui turismo)
LANG = {"en": "en", "es": "es", "it": "it", "pt": "pt-PT", "fr": "fr"}

OUT = os.path.join(HERE, "_lps_i18n_newurls.txt")


def _fix_ptbr_links(h, path):
    """switcher pt-BR '/' -> pagina equivalente."""
    return h.replace('<a href="/" hreflang="pt-BR"', '<a href="/%s" hreflang="pt-BR"' % path)


def _inject_hreflang(h, cluster_path):
    """insere bloco hreflang antes do canonical."""
    block = G.hreflang_block(cluster_path)
    return re.sub(r'(<link rel="canonical")', block + "\n  \\1", h, count=1)


def _head_common(h, loc, url_path, title, desc, h1_plain):
    L = LANG[loc]
    h = h.replace('<html lang="pt-BR"', '<html lang="%s"' % L)
    h = re.sub(r'<html lang="[^"]*"', '<html lang="%s"' % L, h, count=1)
    desc_attr = desc.replace('"', "'")
    h = re.sub(r'<title>[^<]*</title>', '<title>%s</title>' % title, h, count=1)
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="%s"' % desc_attr, h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*"',
               '<link rel="canonical" href="%s/%s"' % (SITE, url_path), h, count=1)
    h = re.sub(r'og:url" content="[^"]*"', 'og:url" content="%s/%s"' % (SITE, url_path), h, count=1)
    h = re.sub(r'og:title" content="[^"]*"', 'og:title" content="%s"' % h1_plain, h, count=1)
    h = re.sub(r'og:description" content="[^"]*"', 'og:description" content="%s"' % desc_attr, h, count=1)
    h = re.sub(r'twitter:title" content="[^"]*"', 'twitter:title" content="%s"' % h1_plain, h, count=1)
    h = re.sub(r'twitter:description" content="[^"]*"', 'twitter:description" content="%s"' % desc_attr, h, count=1)
    h = re.sub(r'"inLanguage": "[^"]*"', '"inLanguage": "%s"' % L, h)
    h = re.sub(r'"url": "https://algoritmovivo\.com\.br/[^"]*lp/whatsapp/[^"]*"',
               '"url": "%s/%s"' % (SITE, url_path), h)
    h = re.sub(r'("@type": "WebPage",\s*"name": ")[^"]*(")',
               r'\g<1>%s\g<2>' % h1_plain, h)
    h = h.replace('"name": "Atendimento automatizado com IA no WhatsApp"',
                  '"name": "%s"' % ABOUT[loc])
    return h


def _paths_mae(h, loc):
    """LP-mae i18n em /{loc}/lp/whatsapp/ : pt-BR usa ../../ ; i18n precisa ../../../ (assets/fallbacks)
       brand '../../' -> '/'?  nao: de /{loc}/lp/whatsapp/, '../../' = /{loc}/ (home do locale) -> manter.
       live: en/es -> ../../live/ (={loc}/live/ existe); outros -> ../../../live/ (= /live/ pt-BR)."""
    for p in ("assets/", "solucoes/", "ferramentas/", "blog/", "lp/"):
        h = h.replace('href="../../' + p, 'href="../../../' + p)
        h = h.replace('src="../../' + p, 'src="../../../' + p)
    h = h.replace('href="../../#', 'href="../../../#')
    h = h.replace('href="../../privacidade.html', 'href="../../../privacidade.html')
    h = h.replace('href="../../termos', 'href="../../../termos')
    if loc in LIVE_LOCS:
        pass  # ../../live/ ja resolve /{loc}/live/
    else:
        h = h.replace('href="../../live/', 'href="../../../live/')
    return h


def _paths_nicho(h, loc):
    """nicho i18n em /{loc}/lp/whatsapp/{n}/ : pt-BR usa ../../../ ; i18n precisa ../../../../.
       brand '../../../' (home) -> ../../../ = /{loc}/  ok, NAO mexer.
       fallback pt-BR: solucoes/ferramentas/privacidade/#anchors -> +1 nivel.
       live: en/es -> ../../../live/ (={loc}/live/); outros -> ../../../../live/ (= /live/)."""
    for p in ("assets/", "solucoes/", "ferramentas/", "blog/", "lp/"):
        h = h.replace('href="../../../' + p, 'href="../../../../' + p)
        h = h.replace('src="../../../' + p, 'src="../../../../' + p)
    h = h.replace('href="../../../#', 'href="../../../../#')
    h = h.replace('href="../../../privacidade.html', 'href="../../../../privacidade.html')
    h = h.replace('href="../../../termos', 'href="../../../../termos')
    if loc not in LIVE_LOCS:
        h = h.replace('href="../../../live/', 'href="../../../../live/')
    return h


def _wa_map(h, loc, seg_pt, seg_loc):
    """troca os text= encodados dos botoes wa.me."""
    h = h.replace("text=" + seg_pt["wa"], "text=" + seg_loc["wa"])
    h = h.replace("text=" + seg_pt["wa_offer"], "text=" + seg_loc["wa_offer"])
    diag_pt = "Quero um diagnóstico gratuito " + seg_pt["biz"].replace("sua ", "da minha ", 1).replace("seu ", "do meu ", 1)
    h = h.replace("text=" + quote(diag_pt), "text=" + quote(WA_DIAG_PRE[loc] + " " + seg_loc["biz"]))
    # fallback: qualquer text= pt restante (generico)
    h = re.sub(r'text=Quero%20um%20diagn%C3%B3stico%20gratuito%20[^"&]*',
               "text=" + quote(WA_DIAG_PRE[loc] + " " + seg_loc["biz"]), h)
    return h


def build_nicho(niche, loc):
    seg_pt, seg_loc = SEG[niche], SEG_LOC[loc][niche]
    base = io.open(os.path.join(PUB, "lp", "whatsapp", niche, "index.html"), encoding="utf-8").read()
    h = G._strip(base)
    url_path = "%s/lp/whatsapp/%s/" % (loc, niche)
    title = seg_loc["title"].replace("| Mavi", "| Algoritmo Vivo").replace("Mavix", "Mavi")
    if loc == "pt":
        title = G.pt_pt_fix(title)
    desc = seg_loc["desc"]
    if loc == "pt":
        desc = G.pt_pt_fix(desc)
    h1_plain = re.sub(r"<[^>]+>", "", seg_loc["h1"])
    h = _head_common(h, loc, url_path, title, desc, h1_plain)
    h = _inject_hreflang(h, "lp/whatsapp/%s/" % niche)
    # conteudo do nicho (ordem: strings longas primeiro)
    h = re.sub(r'(<h1 class="hero__title">).*?(</h1>)',
               lambda m: m.group(1) + seg_loc["h1"] + m.group(2), h, count=1, flags=re.S)
    h = re.sub(r'(<p class="hero__sub">).*?(</p>)',
               lambda m: m.group(1) + seg_loc["sub"] + m.group(2), h, count=1, flags=re.S)
    h = re.sub(r'(<span class="badge"><span class="badge__dot"></span>\s*).*?(</span>)',
               lambda m: m.group(1) + LP_BADGE[loc] % seg_loc["biz"] + m.group(2), h, count=1, flags=re.S)
    # msgs ANTES do nome (msgs embutem o nome do negocio)
    # casa "txt: '...'" inteiro — substituicao exata evita bleed de substring
    for i, (c, t, txt) in enumerate(seg_pt["msgs"]):
        pt_e = txt.replace("'", "\\'")
        loc_e = seg_loc["msgs"][i][2].replace("'", "\\'")
        h = h.replace("txt: '%s'" % pt_e, "txt: '%s'" % loc_e)
    for i, (ic, t, p) in enumerate(seg_pt["pains"]):
        h = h.replace(t, seg_loc["pains"][i][1])
        h = h.replace(p, seg_loc["pains"][i][2])
    h = h.replace(seg_pt["demo_foot"], seg_loc["demo_foot"])
    h = _wa_map(h, loc, seg_pt, seg_loc)
    h = h.replace("<b>%s</b>" % seg_pt["nome"], "<b>%s</b>" % seg_loc["nome"])
    h = h.replace(seg_pt["nome"], seg_loc["nome"])
    h = G._t(h, [LP_T, G.ACHROME_T], loc)
    if loc == "pt":
        h = G.pt_pt_fix(h)
    h = _paths_nicho(h, loc)
    h = G._switch(h, loc, lambda l2: "/%s/lp/whatsapp/%s/" % (l2, niche))
    h = _fix_ptbr_links(h, "lp/whatsapp/%s/" % niche)
    dest = os.path.join(PUB, loc, "lp", "whatsapp", niche, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    io.open(dest, "w", encoding="utf-8", newline="\n").write(h)
    return dest


def build_mae(loc):
    base = io.open(os.path.join(PUB, "lp", "whatsapp", "index.html"), encoding="utf-8").read()
    h = G._strip(base)
    url_path = "%s/lp/whatsapp/" % loc
    title, desc = LP_TITLE[loc], LP_DESC[loc]
    h1_plain = re.sub(r"<[^>]+>", "", title.replace(" | Algoritmo Vivo", ""))
    h = _head_common(h, loc, url_path, title, desc, h1_plain)
    h = _inject_hreflang(h, "lp/whatsapp/")
    # wa genericos da mae
    h = h.replace("text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20de%20WhatsApp%20funcionando%20na%20minha%20empresa",
                  "text=" + LP_WA[loc]["demo"])
    h = h.replace("text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando",
                  "text=" + LP_WA[loc]["demo2"])
    h = h.replace("text=Quero%20saber%20da%20condi%C3%A7%C3%A3o%20piloto%20de%20implanta%C3%A7%C3%A3o",
                  "text=" + LP_WA[loc]["offer"])
    h = re.sub(r'text=Quero%20um%20diagn%C3%B3stico%20gratuito%20[^"&]*',
               "text=" + LP_WA[loc]["diag"], h)
    h = G._t(h, [LP_T, G.ACHROME_T], loc)
    if loc == "pt":
        h = G.pt_pt_fix(h)
    # faixa segmentos: adiciona turismo (strip pt so tem 12)
    tur_name = {"en": "Tourism", "es": "Turismo", "it": "Turismo", "pt": "Turismo", "fr": "Tourisme"}[loc]
    if 'href="turismo/"' not in h:
        h = re.sub(r'(<a href="provedores/"[^>]*>[^<]*</a>)',
                   r'\1 · <a href="turismo/" style="color:var(--muted);text-decoration:none">%s</a>' % tur_name,
                   h, count=1)
    h = _paths_mae(h, loc)
    h = G._switch(h, loc, lambda l2: "/%s/lp/whatsapp/" % l2)
    h = _fix_ptbr_links(h, "lp/whatsapp/")
    dest = os.path.join(PUB, loc, "lp", "whatsapp", "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    io.open(dest, "w", encoding="utf-8", newline="\n").write(h)
    return dest


def patch_ptbr():
    """pt-BR: injeta hreflang cluster + switcher->LP equivalente (nao home)."""
    novos = []
    for path, dest_dir in [("lp/whatsapp/", os.path.join(PUB, "lp", "whatsapp")),
                           ] + [("lp/whatsapp/%s/" % n, os.path.join(PUB, "lp", "whatsapp", n)) for n in NICHES_PT]:
        f = os.path.join(dest_dir, "index.html")
        if not os.path.exists(f):
            print("FALTA pt-BR:", path)
            continue
        h = io.open(f, encoding="utf-8").read()
        orig = h
        if 'hreflang="en" href=' not in h:
            h = _inject_hreflang(h, path)
        # switcher: /{loc}/ -> /{loc}/<path>
        def _sw(m):
            return m.group(0)
        def _fix_footer(mm):
            seg = mm.group(0)
            for l2 in ("en", "es", "it", "pt", "fr"):
                seg = seg.replace('href="/%s/" hreflang' % l2,
                                  'href="/%s/%s" hreflang' % (l2, path))
            return seg
        h = re.sub(r'<span class="footer__lang">.*?</span>', _fix_footer, h, flags=re.S, count=1)
        if h != orig:
            io.open(f, "w", encoding="utf-8", newline="\n").write(h)
            novos.append(f)
            print("patched:", path)
    return novos


if __name__ == "__main__":
    made = []
    for loc in ("en", "es", "it", "pt", "fr"):
        made.append(build_mae(loc))
        print("mae", loc)
        for niche in NICHES_PT:
            try:
                made.append(build_nicho(niche, loc))
            except FileNotFoundError:
                print("  skip %s (sem pt-BR)" % niche)
        print(loc, "ok")
    patch_ptbr()
    io.open(OUT, "w", encoding="utf-8").write(
        "\n".join(SITE + "/" + os.path.relpath(p, PUB).replace(os.sep, "/").replace("index.html", "") for p in made))
    print(len(made), "paginas i18n ->", OUT)
