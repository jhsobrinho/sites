import io,re,sys,urllib.request,ssl,concurrent.futures
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\algoritmovivo\public"
sm=io.open(R+r"\sitemap.xml",encoding="utf-8").read()
urls=re.findall(r'<loc>(https://algoritmovivo\.com\.br[^<]+)</loc>',sm)
ctx=ssl.create_default_context()
def chk(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,method="HEAD",headers={"User-Agent":"Mozilla/5.0"}),timeout=15,context=ctx)
        return r.status
    except urllib.error.HTTPError as e: return e.code
    except Exception as e: return str(e)[:40]
from collections import Counter
with concurrent.futures.ThreadPoolExecutor(max_workers=20) as ex:
    res=list(ex.map(chk,urls))
c=Counter(res); print("total:",len(urls),dict(c))
if any(s!=200 for s in res):
    for u,s in zip(urls,res):
        if s!=200: print(s,u)

