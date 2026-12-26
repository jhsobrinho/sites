# -*- coding: utf-8 -*-
import io,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\voipsimples\public"
SLUG="custo-de-um-atendente"
URL="https://noticias.voipsimples.com.br/artigos/%s.html"%SLUG
TITLE="Quanto custa um atendente: a conta completa (salário é só o começo)"
DESC="O salário é metade da história — encargos, estrutura, treino e rotatividade dobram a conta. O número real pra comparar com automação."
DATE="2026-12-26"; DATEBR="26 de dezembro de 2026"; CAT="Métricas"

CARD='''      <li>
      <span class="num">{num:02d}</span>
      <article>
        <a href="{href}">
          <span class="lista-cat">{cat}</span>
          <h2 class="lista-titulo">{title}</h2>
          <span class="lista-desc">{desc}</span>
          <time class="lista-data" datetime="{date}">{datebr}</time>
        </a>
      </article>
    </li>
'''

def add_card(path,href,rel=False):
    h=io.open(path,encoding="utf-8").read()
    if SLUG in h: print(path,"ja tem"); return h
    nums=[int(m) for m in re.findall(r'<span class="num">(\d+)</span>',h)]
    nxt=max(nums)+1
    li=CARD.format(num=nxt,href=href,cat=CAT,title=TITLE,desc=DESC,date=DATE,datebr=DATEBR)
    h=h.replace("  </ol>",li+"  </ol>")
    io.open(path,"w",encoding="utf-8",newline="\n").write(h)
    print(path,"-> card",nxt)
    return h

# 1) home + artigos index
add_card(R+r"\index.html","artigos/%s.html"%SLUG)
h=add_card(R+r"\artigos\index.html","%s.html"%SLUG)
# artigos idx: ItemList JSON-LD -> add position
m=re.search(r'"numberOfItems": (\d+)',h)
print("numberOfItems era",m.group(1))

# 2) sitemap
h=io.open(R+r"\sitemap.xml",encoding="utf-8").read()
if URL not in h:
    e='<url><loc>%s</loc><lastmod>%s</lastmod>\n<xhtml:link rel="alternate" hreflang="pt-BR" href="%s"/>\n<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>\n</url>\n'%(URL,DATE,URL,URL)
    h=h.replace("</urlset>",e+"</urlset>")
    io.open(R+r"\sitemap.xml","w",encoding="utf-8",newline="\n").write(h)
    print("sitemap +1")

# 3) feed.xml
h=io.open(R+r"\feed.xml",encoding="utf-8").read()
if SLUG not in h:
    item='<item>\n<title>%s</title>\n<link>%s</link>\n<guid isPermaLink="true">%s</guid>\n<pubDate>Fri, 26 Dec 2026 10:00:00 -0300</pubDate>\n<category>%s</category>\n<description>%s</description>\n</item>\n'%(TITLE,URL,URL,CAT,DESC)
    h=re.sub(r"(<item>)",item+r"\1",h,count=1)
    io.open(R+r"\feed.xml","w",encoding="utf-8",newline="\n").write(h)
    print("feed +1")

# 4) llms.txt
h=io.open(R+r"\llms.txt",encoding="utf-8").read()
if SLUG not in h:
    line="- [%s](%s): %s\n"%(TITLE,URL,DESC)
    # insere junto dos outros artigos (depois da ultima linha - [...)
    pos=h.rfind("\n- [")
    eol=h.find("\n",pos+1)
    h=h[:eol+1]+line+h[eol+1:]
    io.open(R+r"\llms.txt","w",encoding="utf-8",newline="\n").write(h)
    print("llms +1")

# 5) llms-full
h=io.open(R+r"\llms-full.txt",encoding="utf-8").read()
if SLUG not in h:
    post=io.open(R+r"\artigos\%s.html"%SLUG,encoding="utf-8").read()
    txt=re.sub(r"<script.*?</script>|<style.*?</style>|<nav.*?</nav>|<footer.*?</footer>"," ",post,flags=re.S)
    txt=re.sub(r"<[^>]+>"," ",txt); txt=re.sub(r"\s+\n","\n",txt); txt=re.sub(r"[ \t]+"," ",txt)
    txt=re.sub(r"\n{3,}","\n\n",txt).strip()
    sec="\n\n---\n## %s\nSource: %s\n\n%s\n"%(TITLE,URL,txt)
    io.open(R+r"\llms-full.txt","w",encoding="utf-8",newline="\n").write(h.rstrip("\n")+sec)
    print("llms-full +1, sec",len(txt),"chars")
