import io,re,sys,urllib.request,concurrent.futures
sys.stdout.reconfigure(encoding="utf-8")
sm=io.open(r"F:\projetos_novos\sites\voipsimples\public\sitemap.xml",encoding="utf-8").read()
locs=re.findall(r"<loc>(.*?)</loc>",sm)
def chk(u):
    req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 audit"})
    try:
        r=urllib.request.urlopen(req,timeout=15)
        return u,r.status,r.geturl()!=u
    except urllib.error.HTTPError as e: return u,e.code,False
    except Exception as e: return u,"ERR",str(e)[:60]
bad=[]
with concurrent.futures.ThreadPoolExecutor(10) as ex:
    res=list(ex.map(chk,locs))
for u,s,redir in res:
    if s!=200 or redir: bad.append((u,s,redir))
print("locs:",len(locs),"| nao-200 ou redirect:",len(bad))
for b in bad: print("  ",b)
# variantes que nginx poderia redirecionar
for u in ["https://noticias.voipsimples.com.br/artigos","https://noticias.voipsimples.com.br/en","https://noticias.voipsimples.com.br/index.html","https://noticias.voipsimples.com.br/artigos/index.html","http://noticias.voipsimples.com.br/","https://noticias.voipsimples.com.br/SOBRE.html"]:
    req=urllib.request.Request(u,headers={"User-Agent":"audit"})
    try:
        r=urllib.request.urlopen(req,timeout=15)
        print(u,"->",r.status,"| final:",r.geturl()[-60:])
    except urllib.error.HTTPError as e: print(u,"->",e.code)
    except Exception as e: print(u,"->",e)
