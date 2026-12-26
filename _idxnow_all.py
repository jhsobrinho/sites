import io,re,sys,urllib.request,json
sys.stdout.reconfigure(encoding="utf-8")
UA={"User-Agent":"Mozilla/5.0"}
SITES=[("voipsimples","noticias.voipsimples.com.br","b3f8a2c7d91e4f6a5b0c8d2e1f3a7b94"),
       ("mavix","mavix-ai.com.br","f99b15cff599f495ed6a94b3ce4d4925"),
       ("algoritmovivo","algoritmovivo.com.br","f99b15cff599f495ed6a94b3ce4d4925")]
for name,host,key in SITES:
    sm=io.open(r"F:\projetos_novos\sites\%s\public\sitemap.xml"%name,encoding="utf-8").read()
    urls=re.findall(r"<loc>(https://%s[^<]+)</loc>"%re.escape(host),sm)
    body=json.dumps({"host":host,"key":key,
        "keyLocation":"https://%s/%s.txt"%(host,key),"urlList":urls}).encode()
    try:
        r=urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow",data=body,headers={"Content-Type":"application/json"}),timeout=60)
        print("%-14s %d urls -> indexnow %d"%(host,len(urls),r.status))
    except urllib.error.HTTPError as e:
        print("%-14s -> HTTP %d %s"%(host,e.code,e.read().decode()[:200]))
