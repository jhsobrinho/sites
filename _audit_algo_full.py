# -*- coding: utf-8 -*-
# Revisao total algoritmovivo.com.br (disco local = deploy)
import io,os,re,sys,xml.etree.ElementTree as ET
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\algoritmovivo\public"
BASE="https://algoritmovivo.com.br"
htmls=[]
for dp,_,fns in os.walk(R):
    for fn in fns:
        if fn.endswith(".html"): htmls.append(os.path.join(dp,fn))
def url_of(p):
    rel=os.path.relpath(p,R).replace("\\","/")
    if rel=="index.html": return "/"
    if rel.endswith("/index.html"): return "/"+rel[:-len("index.html")]
    return "/"+rel
f2u={os.path.normpath(p):url_of(p) for p in htmls}

def resolve(u):
    if u.startswith(BASE): u=u[len(BASE):]
    if not u.startswith("/"): return "EXT"
    u=u.split("#")[0].split("?")[0]
    cand=os.path.normpath(os.path.join(R,u.lstrip("/")))
    if os.path.isfile(cand): return cand
    if u.endswith("/") and os.path.isfile(os.path.join(cand,"index.html")): return os.path.join(cand,"index.html")
    if os.path.isfile(cand+".html"): return cand+".html"
    return None

HREF=re.compile(r'(?:href|src)="([^"]+)"')
broken=[]
for p in htmls:
    h=io.open(p,encoding="utf-8").read()
    for m in HREF.finditer(h):
        u=m.group(1).strip()
        if u.startswith(("mailto:","tel:","javascript:","data:","#","//")): continue
        if u.startswith("http") and not u.startswith(BASE): continue
        if not u.startswith("/") and not u.startswith("http"):
            tgt=os.path.normpath(os.path.join(os.path.dirname(p),u.split("#")[0].split("?")[0]))
            if os.path.exists(tgt): continue
            broken.append((url_of(p),u,"rel404")); continue
        if resolve(u) is None: broken.append((url_of(p),u,"404"))
print("HTMLs:",len(htmls))
print("--- links internos quebrados:",len(broken))
agg={}
for s,u,t in broken: agg.setdefault(u,{"n":0,"src":[],"t":t}); agg[u]["n"]+=1; agg[u]["src"].append(s)
for u,v in sorted(agg.items(),key=lambda x:-x[1]["n"])[:30]:
    print("  [%s] %s (%dx, ex.: %s)"%(v["t"],u,v["n"],v["src"][0]))

# riscos 3xx: dir sem slash, sem .html, http interno
r3=[]
for p in htmls:
    h=io.open(p,encoding="utf-8").read()
    for m in HREF.finditer(h):
        u=m.group(1).strip()
        if u.startswith("http://algoritmovivo.com.br"): r3.append((url_of(p),u,"http"))
        if u.startswith("/"):
            path=u.split("#")[0].split("?")[0]
            if path and not path.endswith("/") and "." not in path.split("/")[-1] and os.path.isdir(os.path.join(R,path.lstrip("/"))):
                r3.append((url_of(p),u,"dir-sem-slash"))
print("--- riscos 3xx:",len(r3))
for s,u,t in r3[:20]: print("  ",s,"->",u,t)

# sitemap
sm=io.open(os.path.join(R,"sitemap.xml"),encoding="utf-8").read()
locs=[e.text for e in ET.fromstring(sm).iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
sm_missing=[l for l in locs if resolve(l) is None]
in_sm={resolve(l) for l in locs if resolve(l)}
not_in_sm=[f2u[p] for p in htmls if os.path.normpath(p) not in in_sm]
print("--- sitemap locs:",len(locs),"| sem arquivo:",sm_missing)
print("    htmls fora do sitemap:",not_in_sm)

# metas
long_t=[]; long_d=[]; miss_t=0; miss_d=[]
for p in htmls:
    h=io.open(p,encoding="utf-8").read(); u=url_of(p)
    mt=re.search(r"<title>(.*?)</title>",h,re.S); md=re.search(r'<meta name="description" content="(.*?)"',h,re.S)
    if not mt: miss_t+=1
    elif len(mt.group(1).strip())>60: long_t.append((u,len(mt.group(1).strip())))
    if not md: miss_d.append(u)
    elif len(md.group(1).strip())>155: long_d.append((u,len(md.group(1).strip())))
print("--- title >60:",long_t)
print("--- sem title:",miss_t,"| desc >155:",long_d)
print("--- sem desc:",miss_d[:10])

# llms
lt=io.open(os.path.join(R,"llms.txt"),encoding="utf-8").read()
lf=io.open(os.path.join(R,"llms-full.txt"),encoding="utf-8").read()
lt_urls={u.rstrip("/") for u in re.findall(r'https://algoritmovivo\.com\.br[^\s)\]]+',lt)}
lf_urls={u.rstrip("/") for u in re.findall(r'Source: (https://algoritmovivo\.com\.br[^\s]+)',lf)}
allu={(BASE+url_of(p)).rstrip("/") for p in htmls if "404" not in p}
print("--- llms.txt:",len(lt_urls),"| faltam:",sorted(allu-lt_urls)[:20])
print("--- llms-full:",len(lf_urls),"| faltam:",sorted(allu-lf_urls)[:20])
print("--- llms.txt mortos:",[u for u in lt_urls if resolve(u.replace(BASE,"")) is None])
print("--- llms-full mortos:",[u for u in lf_urls if resolve(u.replace(BASE,"")) is None])

