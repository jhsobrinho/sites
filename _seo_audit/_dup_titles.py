import json,sys
sys.stdout.reconfigure(encoding="utf-8")
for site,cf in [("mavix","mavix_crawl.json"),("algo","algo_crawl.json")]:
    d=json.load(open(rf"F:\projetos_novos\sites\_seo_audit\{cf}",encoding="utf-8"))
    groups=d["site_issues"]["duplicate_title"]
    print("="*10,site,len(groups),"grupos")
    pages=d.get("pages",[])
    pmap={p["url"]:p for p in pages} if pages and isinstance(pages,list) else pages
    seen=set()
    for g in groups:
        for u in g["urls"]:
            p=pmap.get(u,{})
            t=p.get("title")
            if t and t not in seen:
                seen.add(t); print(" ",t[:95]); break
