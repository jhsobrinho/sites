# -*- coding: utf-8 -*-
# BWT: quota + SubmitUrlbatch das URLs mais importantes nos dois dominios
import json, urllib.request, urllib.parse, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
API = "https://ssl.bing.com/webmaster/api.svc/json"
KEY = open(r"F:\projetos_novos\sites\.secrets\bwt-apikey.txt").read().strip()

def call(method, path, site=None, body=None):
    q = {"apikey": KEY}
    if site: q["siteUrl"] = site
    url = f"{API}/{path}?{urllib.parse.urlencode(q)}"
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method=method)
    try:
        return json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError as e:
        return {"_http": e.code, "_body": e.read().decode()[:300]}

for dom, sm in [("https://algoritmovivo.com.br/", "algoritmovivo/public/sitemap.xml"),
                ("https://mavix-ai.com.br/", "mavix/public/sitemap.xml")]:
    quota = call("GET", "GetUrlSubmissionQuota", dom).get("d", {})
    dq, mq = quota.get("DailyQuota"), quota.get("MonthlyQuota")
    print(dom, "| quota diaria:", dq, "| mensal:", mq)
    urls = re.findall(r"<loc>(https?://[^<]+)</loc>", open(sm, encoding="utf-8").read())
    # prioridade: home, indexes, posts novos, LP-mae, nichos, ferramentas
    def prio(u):
        if u.rstrip("/") == dom.rstrip("/"): return 0
        if "automacao-whatsapp" in u or "whatsapp-automation" in u or "automatizacion-whatsapp" in u: return 1
        if u.endswith("/blog/") or "/blog/" in u and u.count("/") <= 5: return 2
        if re.search(r"/lp/whatsapp/?$", u): return 3
        if "/lp/" in u: return 4
        if "/blog/" in u: return 5
        return 6
    urls.sort(key=prio)
    batch = urls[:dq] if dq and dq > 0 else urls[:100]
    if not batch:
        print("  sem quota hoje"); continue
    r = call("POST", "SubmitUrlbatch", dom, {"siteUrl": dom, "urlList": batch})
    print("  SubmitUrlbatch %d URLs ->" % len(batch), json.dumps(r, ensure_ascii=False)[:300])
    json.dump(batch, open("_seo-audit/bwt-submitted-%s.json" % ("algo" if "algo" in dom else "mavix"), "w"), indent=1)
