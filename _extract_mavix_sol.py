import io,re,os,json
os.chdir(r"F:\projetos_novos\sites\mavix\public\solucoes")
segs={}
for fn in sorted(os.listdir(".")):
    if not fn.endswith(".html"): continue
    h=io.open(fn,encoding="utf-8").read()
    # title
    m=re.search(r"<title>([^<]+)</title>",h); segs.setdefault(fn,{})["title"]=m.group(1)
    m=re.search(r'name="description" content="([^"]+)"',h); segs[fn]["desc"]=m.group(1)
    m=re.search(r'og:description" content="([^"]+)"',h); segs[fn]["ogdesc"]=m.group(1)
    # article prose
    art=re.search(r'<article class="servico-prose">(.*?)</article>',h,re.S).group(1)
    nodes=re.findall(r'>([^<>{}]+)<',art)
    nodes=[n.strip() for n in nodes if n.strip()]
    segs[fn]["body"]=nodes
    # related card smalls
    rel=re.findall(r'<small>([^<]+)</small>',h)
    segs[fn]["smalls"]=rel
    # h1 / crumb current
    segs[fn]["h1"]=re.search(r'<h1>([^<]+)</h1>',h).group(1)
    cur=re.search(r'class="current">([^<]+)<',h); segs[fn]["crumb"]=cur.group(1) if cur else ""
print(json.dumps(segs,ensure_ascii=False,indent=1))
