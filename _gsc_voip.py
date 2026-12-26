# -*- coding: utf-8 -*-
import json,time,urllib.request,urllib.parse,re,io,sys
import concurrent.futures as cf
import jwt
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8",errors="replace")
KEY=json.load(open(r"F:\projetos_novos\sites\.secrets\gcp-indexing.json"))
UA={"User-Agent":"Mozilla/5.0"}
def token(scope):
    now=int(time.time())
    j=jwt.encode({"iss":KEY["client_email"],"scope":scope,"aud":KEY["token_uri"],"iat":now,"exp":now+3600},KEY["private_key"],algorithm="RS256")
    d=urllib.parse.urlencode({"grant_type":"urn:ietf:params:oauth:grant-type:jwt-bearer","assertion":j}).encode()
    return json.loads(urllib.request.urlopen(KEY["token_uri"],data=d).read())["access_token"]
tf=token("https://www.googleapis.com/auth/webmasters")
site="https://noticias.voipsimples.com.br/"
s=urllib.parse.quote(site,safe=""); sm=urllib.parse.quote(site+"sitemap.xml",safe="")
try:
    r=urllib.request.urlopen(urllib.request.Request("https://www.googleapis.com/webmasters/v3/sites/%s/sitemaps/%s"%(s,sm),method="PUT",headers={"Authorization":"Bearer "+tf}),timeout=20)
    print("PUT sitemap ->",r.status)
except urllib.error.HTTPError as e:
    print("PUT ->",e.code,e.read().decode()[:150])
tr=token("https://www.googleapis.com/auth/webmasters.readonly")
xml=urllib.request.urlopen(urllib.request.Request(site+"sitemap.xml",headers=UA),timeout=20).read().decode()
urls=re.findall(r"<loc>(https?://[^<]+)</loc>",xml)
def insp(u):
    body=json.dumps({"inspectionUrl":u,"siteUrl":site,"languageCode":"pt-BR"}).encode()
    req=urllib.request.Request("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect",data=body,headers={"Authorization":"Bearer "+tr,"Content-Type":"application/json"})
    try:
        r=json.loads(urllib.request.urlopen(req,timeout=25).read())
        res=r.get("inspectionResult",{}).get("indexStatusResult",{})
        return u,res.get("verdict","?"),res.get("coverageState","?")
    except urllib.error.HTTPError as e: return u,"HTTP%d"%e.code,e.read().decode()[:150]
with cf.ThreadPoolExecutor(8) as ex: res=list(ex.map(insp,urls))
from collections import Counter
c=Counter(v for _,v,_ in res)
print("\nvoipsimples:",len(urls),"URLs ->",dict(c))
for u,v,cs in res:
    if v!="PASS": print("  ",v,"|",cs[:80],"|",u.replace("https://noticias.voipsimples.com.br",""))
json.dump(res,open(r"F:\projetos_novos\sites\_seo-audit\gsc-inspect-voip.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
