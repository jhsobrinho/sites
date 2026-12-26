# -*- coding: utf-8 -*-
import io,os,re,sys,json
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\voipsimples\public"; B="https://noticias.voipsimples.com.br"
def rd(p): return io.open(os.path.join(R,p),encoding="utf-8").read()
def wr(p,s):
    os.makedirs(os.path.dirname(os.path.join(R,p)),exist_ok=True)
    io.open(os.path.join(R,p),"w",encoding="utf-8",newline="\n").write(s)

# ---------- 1) home: items 51-52 ----------
h=rd("index.html")
if "relatorios-de-atendimento" not in h:
    itens='''    <li>
      <span class="num">51</span>
      <article>
        <a href="artigos/relatorios-de-atendimento.html">
          <span class="lista-cat">Métricas</span>
          <h2 class="lista-titulo">Relatórios de atendimento: os números que mostram se o suporte sustenta a empresa</h2>
          <span class="lista-desc">Atendimento sem relatório é esforço invisível — os números semanais que revelam se o suporte sustenta ou sabota a operação.</span>
          <time class="lista-data" datetime="2026-12-25">25 de dezembro de 2026</time>
        </a>
      </article>
    </li>
    <li>
      <span class="num">52</span>
      <article>
        <a href="artigos/reforma-tributaria-empresas-tech.html">
          <span class="lista-cat">Tendência</span>
          <h2 class="lista-titulo">Reforma tributária adiada pra março: o que muda na conta de quem vende software e tecnologia</h2>
          <span class="lista-desc">Receita e CGIBS confirmaram: IBS e CBS só começam a ser cobrados em 1º de março de 2027. O que muda pra empresas de tecnologia e SaaS.</span>
          <time class="lista-data" datetime="2026-12-24">24 de dezembro de 2026</time>
        </a>
      </article>
    </li>
'''
    h=h.replace("  </ol>","%s  </ol>"%itens)
    wr("index.html",h); print("home: +2 itens")

# ---------- 2) index de artigos (pt/en/es) ----------
def itemlist_json(articles,prefix,loc_url):
    its=[{"@type":"ListItem","position":i+1,"url":B+prefix+a[0],"name":a[1]} for i,a in enumerate(articles)]
    return json.dumps({"@context":"https://schema.org","@type":"CollectionPage","@id":B+loc_url+"#pagina","url":B+loc_url,"name":None,"isPartOf":{"@id":B+"/#site"},"mainEntity":{"@type":"ItemList","numberOfItems":len(its),"itemListElement":its}},ensure_ascii=False,indent=2)

def make_idx(src,dst,loc,code,title,desc,mant,mh1,mp,linkpat):
    h=rd(src)
    # cards: troca prefixo artigos/ -> local
    h=h.replace('href="artigos/','href="')
    # metas
    h=re.sub(r'<title>.*?</title>','<title>%s</title>'%title,h,count=1)
    h=re.sub(r'(<meta name="description" content=").*?(")','\\g<1>%s\\g<2>'%desc,h,count=1)
    h=re.sub(r'(<meta property="og:title" content=").*?(")','\\g<1>%s\\g<2>'%title,h,count=1)
    h=re.sub(r'(<meta property="og:description" content=").*?(")','\\g<1>%s\\g<2>'%desc,h,count=1)
    h=re.sub(r'(<meta name="twitter:title" content=").*?(")','\\g<1>%s\\g<2>'%title,h,count=1)
    h=re.sub(r'(<meta name="twitter:description" content=").*?(")','\\g<1>%s\\g<2>'%desc,h,count=1)
    h=re.sub(r'(<meta property="og:url" content=").*?(")','\\g<1>%s%s\\g<2>'%(B,loc),h,count=1)
    h=re.sub(r'<link rel="canonical" href=".*?">','<link rel="canonical" href="%s%s">'%(B,loc),h,count=1)
    # hreflang cluster
    h=re.sub(r'(  <link rel="alternate" hreflang=".*?\n)+','',h,count=1)
    hl='  <link rel="alternate" hreflang="pt-BR" href="%s/artigos/">\n  <link rel="alternate" hreflang="en" href="%s/en/artigos/">\n  <link rel="alternate" hreflang="es" href="%s/es/artigos/">\n  <link rel="alternate" hreflang="x-default" href="%s/artigos/">'%(B,B,B,B)
    h=h.replace('<link rel="canonical" href="%s%s">'%(B,loc),'<link rel="canonical" href="%s%s">\n%s'%(B,loc,hl))
    # nav: marca -> home do locale; link "Artigos" -> /artigos/
    h=h.replace('<a class="marca" href="/">','<a class="marca" href="/%s/">'%code if code!="pt" else '<a class="marca" href="/">')
    # manchete
    h=re.sub(r'<span class="manchete-tag">.*?</span>','<span class="manchete-tag">%s</span>'%mant,h,count=1)
    h=re.sub(r'<h1>.*?</h1>','<h1>%s</h1>'%mh1,h,count=1)
    h=re.sub(r'(<header class="manchete">.*?<p>).*?(</p>)','\\g<1>%s\\g<2>'%mp,h,count=1,flags=re.S)
    # links do nav: "Artigos" aponta pra si
    h=re.sub(r'<a href="/?">([^<]+)</a>',r'<a href="%s">\1</a>'%loc,h,count=1)
    # links institucionais relativos ficam absolutos (ja sao /sobre.html)
    # JSON-LD -> ItemList
    arts=re.findall(r'href="([a-z0-9\-]+\.html)">\s*<span class="lista-cat">[^<]+</span>\s*<h2 class="lista-titulo">([^<]+)</h2>',h)
    ld=itemlist_json(arts,("/%s/artigos/"%code if code!="pt" else "/artigos/"),loc)
    ld=ld.replace('"name": None','"name": %s'%json.dumps(title,ensure_ascii=False))
    h=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">%s</script>'%ld,h,count=1,flags=re.S)
    wr(dst,h)
    print("idx:",dst,len(arts),"artigos")

make_idx("index.html","artigos/index.html","/artigos/","pt",
 "Todos os artigos | VoipSimples Blog",
 "Todos os artigos do VoipSimples Blog: fundamentos de SaaS e microSaaS, métricas, escolha de ferramentas e software para pequenos negócios.",
 "Índice completo","Todos os artigos",
 "Todos os artigos publicados — fundamentos, métricas, ferramentas e análises sobre SaaS e microSaaS.",
 None)
make_idx("en/index.html","en/artigos/index.html","/en/artigos/","en",
 "All articles | VoipSimples Blog",
 "All articles from VoipSimples Blog: SaaS and microSaaS fundamentals, metrics, tooling and software for small businesses.",
 "Complete index","All articles",
 "Every published article — fundamentals, metrics, tooling and analysis on SaaS and microSaaS.",
 None)
make_idx("es/index.html","es/artigos/index.html","/es/artigos/","es",
 "Todos los artículos | VoipSimples Blog",
 "Todos los artículos de VoipSimples Blog: fundamentos de SaaS y microSaaS, métricas, herramientas y software para pequeños negocios.",
 "Índice completo","Todos los artículos",
 "Todos los artículos publicados — fundamentos, métricas, herramientas y análisis sobre SaaS y microSaaS.",
 None)

# ---------- 3) sitemap: +3 index ----------
sm=rd("sitemap.xml")
if "/artigos/</loc>" not in sm:
    blk='''  <url>
    <loc>%s/artigos/</loc>
    <xhtml:link rel="alternate" hreflang="pt-BR" href="%s/artigos/"/>
    <xhtml:link rel="alternate" hreflang="en" href="%s/en/artigos/"/>
    <xhtml:link rel="alternate" hreflang="es" href="%s/es/artigos/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="%s/artigos/"/>
    <lastmod>2026-12-26</lastmod>
  </url>
  <url>
    <loc>%s/en/artigos/</loc>
    <xhtml:link rel="alternate" hreflang="pt-BR" href="%s/artigos/"/>
    <xhtml:link rel="alternate" hreflang="en" href="%s/en/artigos/"/>
    <xhtml:link rel="alternate" hreflang="es" href="%s/es/artigos/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="%s/artigos/"/>
    <lastmod>2026-12-26</lastmod>
  </url>
  <url>
    <loc>%s/es/artigos/</loc>
    <xhtml:link rel="alternate" hreflang="pt-BR" href="%s/artigos/"/>
    <xhtml:link rel="alternate" hreflang="en" href="%s/en/artigos/"/>
    <xhtml:link rel="alternate" hreflang="es" href="%s/es/artigos/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="%s/artigos/"/>
    <lastmod>2026-12-26</lastmod>
  </url>
'''%((B,)*12)
    sm=sm.replace("</urlset>",blk+"</urlset>")
    wr("sitemap.xml",sm); print("sitemap: +3 index")

# ---------- 4) llms.txt: linha Artigos de volta ----------
lt=rd("llms.txt")
if "- Artigos: " not in lt:
    lt=lt.replace("- Home:","- Artigos (índice): %s/artigos/\n- Articles (index): %s/en/artigos/\n- Artículos (índice): %s/es/artigos/\n- Home:"%(B,B,B))
    wr("llms.txt",lt); print("llms.txt: +3 índices")
