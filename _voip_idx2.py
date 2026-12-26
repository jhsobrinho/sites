# -*- coding: utf-8 -*-
import io,os,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\voipsimples\public"; B="https://noticias.voipsimples.com.br"
def rd(p): return io.open(os.path.join(R,p),encoding="utf-8").read()
def wr(p,s): io.open(os.path.join(R,p),"w",encoding="utf-8",newline="\n").write(s)
sm=rd("sitemap.xml")
if "/artigos/</loc>" not in sm:
    alt='    <xhtml:link rel="alternate" hreflang="pt-BR" href="%s/artigos/"/>\n    <xhtml:link rel="alternate" hreflang="en" href="%s/en/artigos/"/>\n    <xhtml:link rel="alternate" hreflang="es" href="%s/es/artigos/"/>\n    <xhtml:link rel="alternate" hreflang="x-default" href="%s/artigos/"/>\n'%(B,B,B,B)
    blk=""
    for loc in ("/artigos/","/en/artigos/","/es/artigos/"):
        blk+="  <url>\n    <loc>%s%s</loc>\n%s    <lastmod>2026-12-26</lastmod>\n  </url>\n"%(B,loc,alt)
    sm=sm.replace("</urlset>",blk+"</urlset>")
    wr("sitemap.xml",sm); print("sitemap: +3 index")
lt=rd("llms.txt")
if "- Artigos (" not in lt:
    lt=lt.replace("- Home:","- Artigos (índice): %s/artigos/\n- Articles (index): %s/en/artigos/\n- Artículos (índice): %s/es/artigos/\n- Home:"%(B,B,B))
    wr("llms.txt",lt); print("llms.txt: +3 índices")
