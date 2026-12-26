import io,re,os,json,glob
out={}
for f in sorted(glob.glob(r"F:\projetos_novos\sites\mavix\public\solucoes\*.html")):
    h=io.open(f,encoding="utf-8").read()
    slug=os.path.basename(f)[:-5]
    m=re.search(r'<script type="application/ld\+json">(.*?)</script>',h,re.S)
    data=json.loads(m.group(1))
    g={}
    for n in data["@graph"]:
        t=n["@type"]
        if t=="Service": g["name"]=n["name"]; g["serviceType"]=n["serviceType"]; g["lddesc"]=n["description"]
        elif t=="WebPage": g["wpname"]=n["name"]
        elif t=="BreadcrumbList": g["crumb"]=n["itemListElement"][2]["name"]
    out[slug]=g
print(json.dumps(out,ensure_ascii=False,indent=1))
