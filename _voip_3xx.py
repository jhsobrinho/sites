# -*- coding: utf-8 -*-
import io,os,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\voipsimples\public"; B="https://noticias.voipsimples.com.br"
htmls=[]
for dp,_,fns in os.walk(R):
    for fn in fns:
        if fn.endswith(".html"): htmls.append(os.path.join(dp,fn))
risky={"sem-slash-dir":[],"sem-html":[],"http-interno":[],"ancora-morta":[]}
for p in htmls:
    rel=os.path.relpath(p,R).replace("\\","/")
    h=io.open(p,encoding="utf-8").read()
    for m in re.finditer(r'(?:href|src)="([^"]+)"',h):
        u=m.group(1)
        if u.startswith(("mailto:","tel:","javascript:","data:","#")): continue
        if u.startswith("http://noticias.voipsimples.com.br") or u=="http://"+B[8:]:
            risky["http-interno"].append((rel,u))
        if u.startswith("/"):
            path=u.split("#")[0].split("?")[0]
            if path=="/" or "." in path.split("/")[-1]: continue
            # dir sem trailing slash ex /artigos ou /en
            if not path.endswith("/"):
                tgt=os.path.join(R,path.lstrip("/"))
                if os.path.isdir(tgt): risky["sem-slash-dir"].append((rel,u))
                else: risky["sem-html"].append((rel,u))
        # âncoras internas #id
        if "#" in u and u.startswith("/"):
            frag=u.split("#")[1]; tgtp=u.split("#")[0]
            tf=os.path.join(R,tgtp.lstrip("/"))
            if not os.path.isfile(tf) and os.path.isdir(tf): tf=os.path.join(tf,"index.html")
            if os.path.isfile(tf):
                th=io.open(tf,encoding="utf-8").read()
                if frag and ('id="%s"'%frag not in th) and ("id='%s'"%frag not in th):
                    risky["ancora-morta"].append((rel,u))
for k,v in risky.items():
    print(k,len(v))
    for s,u in v[:15]: print("   ",s,"->",u)
# links externos dominios unicos
ext=set()
for p in htmls:
    h=io.open(p,encoding="utf-8").read()
    for m in re.finditer(r'href="(https?://[^"#]+)',h):
        u=m.group(1)
        if not u.startswith(B): ext.add(re.sub(r"https?://","",u).split("/")[0])
print("dominios externos:",sorted(ext))
