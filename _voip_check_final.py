import io,os,re,sys,urllib.request
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\voipsimples\public"; B="https://noticias.voipsimples.com.br"
UA={"User-Agent":"Mozilla/5.0"}
def live(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,method="HEAD",headers=UA),timeout=15).status
    except urllib.error.HTTPError as e: return e.code
    except Exception as e: return str(e)[:30]
# sitemap
sm=io.open(R+r"\sitemap.xml",encoding="utf-8").read()
locs=re.findall(r"<loc>([^<]+)</loc>",sm)
print("sitemap locs:",len(locs))
# checa amostra live: indices, posts novos, orfao
am=["/","/artigos/","/en/artigos/","/es/artigos/","/artigos/custo-de-um-atendente.html","/artigos/reforma-tributaria-empresas-tech.html","/artigos/validar-ideia-microsaas.html","/artigos/saas-para-advocacia.html"]
for u in am: print("  ",live(B+u),u)
# todos os locs existem em disco?
def res(u):
    p=u.replace(B,"")
    c=os.path.normpath(os.path.join(R,p.lstrip("/")))
    if os.path.isfile(c): return True
    if p.endswith("/") and os.path.isfile(os.path.join(c,"index.html")): return True
    return False
print("sitemap sem arquivo:",[u for u in locs if not res(u)])
# htmls fora do sitemap
htmls=[]
for dp,_,fns in os.walk(R):
    for fn in fns:
        if fn.endswith(".html"): htmls.append(os.path.join(dp,fn))
def url_of(p):
    rel=os.path.relpath(p,R).replace("\\","/")
    if rel=="index.html": return "/"
    if rel.endswith("/index.html"): return "/"+rel[:-len("index.html")]
    return "/"+rel
smset={u.replace(B,"") for u in locs}
out=[url_of(p) for p in htmls if url_of(p) not in smset and "404" not in p]
print("htmls fora do sitemap:",out)
# llms
lt=io.open(R+r"\llms.txt",encoding="utf-8").read()
lf=io.open(R+r"\llms-full.txt",encoding="utf-8").read()
lt_u=set(re.findall(r'https://noticias\.voipsimples\.com\.br[^\s)\]]+',lt))
lf_u=set(re.findall(r'Source: (https://noticias\.voipsimples\.com\.br[^\s]+)',lf))
print("llms.txt:",len(lt_u),"urls | mortas:",[u for u in lt_u if not res(u)])
print("llms-full:",len(lf_u),"sources | mortas:",[u for u in lf_u if not res(u)])
# cobertura: todo html no llms-full?
allu={B+url_of(p) for p in htmls if "404" not in p}
print("faltam no llms.txt:",sorted(allu-lt_u))
print("faltam no llms-full:",sorted(allu-lf_u))
