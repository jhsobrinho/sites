# -*- coding: utf-8 -*-
import io,os,re,sys,html as htmllib
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\voipsimples\public"; B="https://noticias.voipsimples.com.br"
def rd(p): return io.open(os.path.join(R,p),encoding="utf-8").read()
def wr(p,s): io.open(os.path.join(R,p),"w",encoding="utf-8",newline="\n").write(s)
def page_text(path):
    h=rd(path)
    m=re.search(r"<main[^>]*>(.*?)</main>",h,re.S|re.I) or re.search(r"<article[^>]*>(.*?)</article>",h,re.S|re.I) or re.search(r"<body[^>]*>(.*?)</body>",h,re.S|re.I)
    t=m.group(1)
    for tag in ("script","style","nav","footer","header","aside","form"):
        t=re.sub(r"<%s[^>]*>.*?</%s>"%(tag,tag),"",t,flags=re.S|re.I)
    t=re.sub(r"<[^>]+>","\n",t); t=htmllib.unescape(t)
    t=re.sub(r"[ \t]+"," ",t); t=re.sub(r"\n\s*\n+","\n\n",t)
    return t.strip()
lf=rd("llms-full.txt")
SECS=[("index.html","VoipSimples Blog | SaaS e microSaaS em português","/"),
      ("en/index.html","VoipSimples Blog | SaaS and microSaaS in English","/en/"),
      ("es/index.html","VoipSimples Blog | SaaS y microSaaS en español","/es/")]
added=0
for rel,title,u in SECS:
    if re.search(r"Source: %s%s\s"%(re.escape(B),re.escape(u)),lf): continue
    lf+="\n\n---\n\n## %s\nSource: %s%s\n\n%s"%(title,B,u,page_text(rel))
    added+=1
wr("llms-full.txt",lf); print("+%d homes"%added)
