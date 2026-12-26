import json,sys
sys.stdout.reconfigure(encoding="utf-8")
d=json.load(open(r"F:\projetos_novos\sites\_seo_audit\mavix_crawl.json",encoding="utf-8"))
si=d["site_issues"]
# todos os alvos 4xx e quantas fontes
tg={}
for it in si["links_to_broken_page"]:
    for l in it["links"]: tg.setdefault(l["url"],{"status":l["status"],"src":set()})["src"].add(it["url"])
for u,v in sorted(tg.items(),key=lambda x:-len(x[1]["src"])):
    print(u, v["status"], "fontes:",len(v["src"]))
print("---dup titles---")
for g in si.get("duplicate_title",[])[:20]:
    print(" | ".join(u.replace("https://mavix-ai.com.br","") for u in g["urls"]))
