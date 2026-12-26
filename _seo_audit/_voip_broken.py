import json,sys
sys.stdout.reconfigure(encoding="utf-8")
d=json.load(open(r"F:\projetos_novos\sites\_seo_audit\voip_crawl.json",encoding="utf-8"))
def walk(o,path=""):
    if isinstance(o,dict):
        for k,v in o.items():
            if "broken" in k.lower() or "4xx" in k.lower() or "404" in k.lower(): print(path+"/"+k,"=",json.dumps(v,ensure_ascii=False)[:800])
            else: walk(v,path+"/"+k)
    elif isinstance(o,list):
        for i,v in enumerate(o[:3]): walk(v,path+"[]")
walk(d)
