# -*- coding: utf-8 -*-
import io,re,os,json,glob
import xml.etree.ElementTree as ET
SITES=[("algo",r"F:\projetos_novos\sites\algoritmovivo\public","https://algoritmovivo.com.br"),
       ("mavix",r"F:\projetos_novos\sites\mavix\public","https://mavix-ai.com.br")]
def url2file(pub,site,u):
    p=u.replace(site,"")
    if p.endswith("/"): p+="index.html"
    return os.path.join(pub,p.lstrip("/").replace("/",os.sep))
for name,pub,site in SITES:
    print("="*20,name,"="*20)
    # --- sitemap ---
    smf=os.path.join(pub,"sitemap.xml"); sm=io.open(smf,encoding="utf-8").read()
    try: ET.fromstring(sm); print("sitemap XML: OK")
    except Exception as e: print("sitemap XML ERRO:",e)
    locs=re.findall(r"<loc>([^<]+)</loc>",sm); print("sitemap urls:",len(locs))
    miss=[u for u in locs if not os.path.exists(url2file(pub,site,u))]
    print("sitemap urls sem arquivo:",len(miss), miss[:8])
    # alternates quebrados
    alts=re.findall(r'hreflang="[^"]+" href="([^"]+)"',sm)
    balt=[u for u in set(alts) if not os.path.exists(url2file(pub,site,u))]
    print("hreflang alternates quebrados:",len(balt),balt[:8])
    # --- llms.txt ---
    lt=io.open(os.path.join(pub,"llms.txt"),encoding="utf-8").read()
    links=re.findall(r'\]\((https://[^)]+)\)',lt)
    ext=[u for u in links if not u.startswith(site)]
    lmiss=[u for u in links if u.startswith(site) and not os.path.exists(url2file(pub,site,u))]
    print("llms.txt links:",len(links),"sem arquivo:",len(lmiss),lmiss[:10],"| externos:",set(ext))
    # --- JSON-LD ---
    badj=0; tot=0; det=[]
    for f in glob.glob(os.path.join(pub,"**","*.html"),recursive=True):
        h=io.open(f,encoding="utf-8").read()
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',h,re.S):
            tot+=1
            try: json.loads(m.group(1))
            except Exception as e: badj+=1; det.append((f.replace(pub,""),str(e)[:80]))
    print("JSON-LD blocos:",tot,"invalidos:",badj)
    for d in det[:10]: print("  ",d)
