import io,re,os,json
SITES=[("algo",r"F:\projetos_novos\sites\algoritmovivo\public","https://algoritmovivo.com.br"),
       ("mavix",r"F:\projetos_novos\sites\mavix\public","https://mavix-ai.com.br")]
def u2f(pub,site,u):
    p=u.replace(site,""); p+="index.html" if p.endswith("/") else ""
    return os.path.join(pub,p.lstrip("/").replace("/",os.sep))
for name,pub,site in SITES:
    lf=io.open(os.path.join(pub,"llms-full.txt"),encoding="utf-8").read()
    srcs=re.findall(r'^Source: (\S+)',lf,re.M); secs=len(re.findall(r'^---$',lf,re.M))
    miss=[u for u in srcs if u.startswith(site) and not os.path.exists(u2f(pub,site,u))]
    print(name,"llms-full secoes:",secs,"sources:",len(srcs),"sem arquivo:",len(miss),miss[:5])
# JSON-LD inLanguage amostra
for f in [r"F:\projetos_novos\sites\mavix\public\fr\solucoes\voicebot.html",
          r"F:\projetos_novos\sites\mavix\public\es\solucoes\crm-embarcado.html",
          r"F:\projetos_novos\sites\algoritmovivo\public\pt\solucoes\telefonia-voip.html"]:
    h=io.open(f,encoding="utf-8").read(); d=json.loads(re.search(r'ld\+json">(.*?)</script>',h,re.S).group(1))
    wp=[n for n in d["@graph"] if n["@type"]=="WebPage"][0]
    sv=[n for n in d["@graph"] if n["@type"]=="Service"][0]
    print(os.path.basename(os.path.dirname(f))+":",wp.get("inLanguage"),"|",sv["name"][:40])
