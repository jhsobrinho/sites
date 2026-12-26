import json,sys
sys.stdout.reconfigure(encoding="utf-8")
d=json.load(open(r"F:\projetos_novos\sites\_seo_audit\voip_audit.json",encoding="utf-8"))
r=d["results"]
want=("content","schema","description")
for url,p in r.items():
    keep=[f["area"] for f in p.get("findings",[]) if f["area"] in want]
    if keep: print(url[-60:],keep,"| words:",p["meta"].get("words"))
