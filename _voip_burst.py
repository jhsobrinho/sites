import sys,urllib.request,concurrent.futures,collections,time
sys.stdout.reconfigure(encoding="utf-8")
urls=["https://noticias.voipsimples.com.br/","https://noticias.voipsimples.com.br/artigos/","https://noticias.voipsimples.com.br/artigos/reforma-tributaria-empresas-tech.html","https://noticias.voipsimples.com.br/llms-full.txt","https://noticias.voipsimples.com.br/feed.xml","https://noticias.voipsimples.com.br/en/","https://noticias.voipsimples.com.br/es/"]
reqs=[u for u in urls for _ in range(10)]  # 70 requests
t0=time.time(); codes=collections.Counter(); errs=[]
def f(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"burst-test"}),timeout=20)
        r.read(); return r.status
    except Exception as e: return str(e)[:50]
with concurrent.futures.ThreadPoolExecutor(20) as ex:
    for s in ex.map(f,reqs): codes[s]+=1
print("70 reqs em %.1fs"%(time.time()-t0),dict(codes))
