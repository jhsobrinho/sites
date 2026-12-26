# -*- coding: utf-8 -*-
# Revisao total voipsimples/noticias: sitemap, hreflang, metas, llms, llms-full, feed
import io,os,re,sys,html as htmllib
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\voipsimples\public"
B="https://noticias.voipsimples.com.br"

def rd(p): return io.open(os.path.join(R,p),encoding="utf-8").read()
def wr(p,s): io.open(os.path.join(R,p),"w",encoding="utf-8",newline="\n").write(s)

# ---------- 1) descriptions >155 ----------
DESC={
 "artigos/erp-o-que-e.html":'ERP é o sistema que integra financeiro, estoque, vendas e operação num dado só — uma verdade única pra empresa inteira.',
 "artigos/o-que-e-chatbot.html":'Chatbot é o programa que conversa com seu cliente no seu lugar — o &quot;digite 1&quot; do passado e a IA atual são produtos diferentes.',
 "artigos/reforma-tributaria-empresas-tech.html":'Receita e CGIBS confirmaram: IBS e CBS só começam a ser cobrados em 1º de março de 2027. O que muda pra empresas de tecnologia e SaaS.',
 "artigos/saas-vs-software-proprio.html":'A decisão honesta entre comprar SaaS pronto e construir software próprio: custo real, controle, velocidade e o erro da &quot;solução interna&quot;.',
}
for rel,new in DESC.items():
    h=rd(rel)
    m=re.search(r'<meta name="description" content="(.*?)"',h,re.S)
    old=m.group(1)
    h=h.replace('<meta name="description" content="'+old+'"','<meta name="description" content="'+new+'"')
    h=h.replace('<meta property="og:description" content="'+old+'"','<meta property="og:description" content="'+new+'"')
    h=h.replace('<meta name="twitter:description" content="'+old+'"','<meta name="twitter:description" content="'+new+'"')
    od=htmllib.unescape(old); nd=htmllib.unescape(new)
    h=h.replace('"description": "'+od+'"','"description": "'+nd+'"')
    wr(rel,h)
    print("desc trim:",rel,len(old),"->",len(new))

# ---------- 2) hreflang no reforma-empresas (pt-only: self + x-default) ----------
p="artigos/reforma-tributaria-empresas-tech.html"; h=rd(p)
if 'hreflang="pt-BR"' not in h:
    ins='<link rel="alternate" hreflang="pt-BR" href="%s/artigos/reforma-tributaria-empresas-tech.html">\n  <link rel="alternate" hreflang="x-default" href="%s/artigos/reforma-tributaria-empresas-tech.html">'%(B,B)
    h=h.replace('<link rel="canonical" href="%s/artigos/reforma-tributaria-empresas-tech.html">'%B,
                '<link rel="canonical" href="%s/artigos/reforma-tributaria-empresas-tech.html">\n  %s'%(B,ins))
    wr(p,h); print("hreflang+:",p)

# ---------- 3) sitemap: add reforma-empresas ----------
sm=rd("sitemap.xml")
if "reforma-tributaria-empresas-tech" not in sm:
    block='''  <url>
    <loc>%s/artigos/reforma-tributaria-empresas-tech.html</loc>
    <xhtml:link rel="alternate" hreflang="pt-BR" href="%s/artigos/reforma-tributaria-empresas-tech.html"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="%s/artigos/reforma-tributaria-empresas-tech.html"/>
    <lastmod>2026-12-24</lastmod>
  </url>
'''%(B,B,B)
    sm=sm.replace("</urlset>",block+"</urlset>")
    wr("sitemap.xml",sm); print("sitemap+: reforma-empresas")

# ---------- 4) feed.xml: add reforma-empresas item ----------
fe=rd("feed.xml")
if "reforma-tributaria-empresas-tech" not in fe:
    item='''  <item>
    <title>Reforma tributária adiada pra março: o que muda na conta de quem vende software e tecnologia</title>
    <link>%s/artigos/reforma-tributaria-empresas-tech.html</link>
    <guid isPermaLink="true">%s/artigos/reforma-tributaria-empresas-tech.html</guid>
    <description>Receita e CGIBS confirmaram: IBS e CBS só começam a ser cobrados em 1º de março de 2027. O que muda pra empresas de tecnologia e SaaS.</description>
    <pubDate>2026-12-24T12:00:00Z</pubDate>
    <category>Tendência</category>
  </item>
'''%(B,B)
    fe=fe.replace("</channel>",item+"</channel>")
    wr("feed.xml",fe); print("feed+: reforma-empresas")

# ---------- 5) llms.txt: +reforma, +institucional, remove /artigos/ ----------
lt=rd("llms.txt")
add='- [Reforma tributária adiada pra março: o que muda pra empresas de tech e SaaS](%s/artigos/reforma-tributaria-empresas-tech.html): IBS e CBS só começam em 1º de março de 2027 — o que muda na conta de quem vende software e tecnologia.\n'%B
if "reforma-tributaria-empresas-tech" not in lt:
    lt=lt.replace("\n## Articles (English)","\n"+add+"\n## Articles (English)")
lt=lt.replace("- Artigos: %s/artigos/\n"%B,"")   # /artigos/ sem index -> 403
extra='''- Sobre: %s/sobre.html
- Contato: %s/contato.html
- Política de privacidade: %s/privacidade.html
- Termos de uso: %s/termos.html
- Home (EN): %s/en/
- About: %s/en/sobre.html
- Contact: %s/en/contato.html
- Privacy policy: %s/en/privacidade.html
- Terms of use: %s/en/termos.html
- Home (ES): %s/es/
- Acerca de: %s/es/sobre.html
- Contacto: %s/es/contato.html
- Política de privacidad: %s/es/privacidade.html
- Términos de uso: %s/es/termos.html
'''%((B,)*14)
if "en/sobre.html" not in lt:
    lt=lt.replace("- Feed RSS:","%s- Feed RSS:"%extra)
wr("llms.txt",lt); print("llms.txt ok")

# ---------- 6) llms-full: append seções faltantes ----------
def page_text(path):
    h=rd(path)
    m=re.search(r"<main[^>]*>(.*?)</main>",h,re.S|re.I) or re.search(r"<article[^>]*>(.*?)</article>",h,re.S|re.I) or re.search(r"<body[^>]*>(.*?)</body>",h,re.S|re.I)
    t=m.group(1)
    t=re.sub(r"<script[^>]*>.*?</script>","",t,flags=re.S|re.I)
    t=re.sub(r"<style[^>]*>.*?</style>","",t,flags=re.S|re.I)
    t=re.sub(r"<nav[^>]*>.*?</nav>","",t,flags=re.S|re.I)
    t=re.sub(r"<footer[^>]*>.*?</footer>","",t,flags=re.S|re.I)
    t=re.sub(r"<[^>]+>","\n",t)
    t=htmllib.unescape(t)
    t=re.sub(r"[ \t]+"," ",t)
    t=re.sub(r"\n\s*\n+","\n\n",t)
    return t.strip()

lf=rd("llms-full.txt")
SECS=[("index.html","VoipSimples Blog | SaaS e microSaaS em português","/"),
 ("sobre.html","Sobre | VoipSimples Blog","/sobre.html"),
 ("contato.html","Contato | VoipSimples Blog","/contato.html"),
 ("privacidade.html","Política de Privacidade | VoipSimples Blog","/privacidade.html"),
 ("termos.html","Termos de Uso | VoipSimples Blog","/termos.html"),
 ("artigos/reforma-tributaria-empresas-tech.html","Reforma tributária adiada pra março: o que muda na conta de quem vende software e tecnologia","/artigos/reforma-tributaria-empresas-tech.html"),
 ("en/index.html","VoipSimples Blog | SaaS and microSaaS in English","/en/"),
 ("en/sobre.html","About | VoipSimples Blog","/en/sobre.html"),
 ("en/contato.html","Contact | VoipSimples Blog","/en/contato.html"),
 ("en/privacidade.html","Privacy Policy | VoipSimples Blog","/en/privacidade.html"),
 ("en/termos.html","Terms of Use | VoipSimples Blog","/en/termos.html"),
 ("es/index.html","VoipSimples Blog | SaaS y microSaaS en español","/es/"),
 ("es/sobre.html","Acerca de | VoipSimples Blog","/es/sobre.html"),
 ("es/contato.html","Contacto | VoipSimples Blog","/es/contato.html"),
 ("es/privacidade.html","Política de Privacidad | VoipSimples Blog","/es/privacidade.html"),
 ("es/termos.html","Términos de Uso | VoipSimples Blog","/es/termos.html"),
]
added=0
for rel,title,u in SECS:
    if (B+u) in lf or (B+u.rstrip("/")) in lf: continue
    txt=page_text(rel)
    lf+="\n\n---\n\n## %s\nSource: %s%s\n\n%s"%(title,B,u,txt)
    added+=1
wr("llms-full.txt",lf); print("llms-full: +%d seções"%added)
