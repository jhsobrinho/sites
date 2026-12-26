import io,re,sys,json
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\voipsimples\public"; B="https://noticias.voipsimples.com.br"
lf=io.open(R+r"\llms-full.txt",encoding="utf-8").read()
secs=[("artigos/index.html","Todos os artigos | VoipSimples Blog","/artigos/"),
      ("en/artigos/index.html","All articles | VoipSimples Blog","/en/artigos/"),
      ("es/artigos/index.html","Todos los artículos | VoipSimples Blog","/es/artigos/")]
for rel,t,u in secs:
    if re.search(r"Source: %s%s\n"%(re.escape(B),re.escape(u)),lf): continue
    h=io.open(R+"\\"+rel.replace("/","\\"),encoding="utf-8").read()
    items=re.findall(r'<a href="([a-z0-9\-]+\.html)">\s*<span class="lista-cat">([^<]+)</span>\s*<h2 class="lista-titulo">([^<]+)</h2>\s*<span class="lista-desc">([^<]+)</span>',h)
    body="\n".join("%d. [%s] %s — %s (%s%s%s)"%(i+1,c,tit,d,B,u,a) for i,(a,c,tit,d) in enumerate(items))
    lf+="\n\n---\n\n## %s\nSource: %s%s\n\n%s"%(t,B,u,body)
io.open(R+r"\llms-full.txt","w",encoding="utf-8",newline="\n").write(lf)
print("ok")
