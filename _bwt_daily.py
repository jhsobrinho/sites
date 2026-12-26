# -*- coding: utf-8 -*-
# Submissão diária de URLs pro Bing Webmaster Tools (SubmitUrlbatch).
# Rastreia em _bwt_state.json as URLs já enviadas; a cada execução envia até a
# quota diária restante. Quando a fila zera, só loga (task fica inócua).
# Rodado diariamente via Task Scheduler ("BWT-Submit-Daily", 08:00).
import json, re, os, sys, urllib.request, urllib.parse, datetime, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

BASE = r"F:\projetos_novos\sites"
API = "https://ssl.bing.com/webmaster/api.svc/json"
KEY = open(os.path.join(BASE, ".secrets", "bwt-apikey.txt"), encoding="utf-8").read().strip()
STATE = os.path.join(BASE, "_bwt_state.json")
LOG = os.path.join(BASE, "_bwt_daily.log")

SITES = [
    ("https://algoritmovivo.com.br/", os.path.join(BASE, "algoritmovivo", "public", "sitemap.xml")),
    ("https://mavix-ai.com.br/", os.path.join(BASE, "mavix", "public", "sitemap.xml")),
    ("https://noticias.voipsimples.com.br/", os.path.join(BASE, "voipsimples", "public", "sitemap.xml")),
]

def log(msg):
    line = f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S}  {msg}"
    print(line)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def call(path, site=None, body=None):
    q = {"apikey": KEY}
    if site:
        q["siteUrl"] = site
    url = f"{API}/{path}?{urllib.parse.urlencode(q)}"
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        return {"_http": e.code, "_body": e.read().decode()[:300]}
    except Exception as e:
        return {"_err": str(e)}

state = {}
if os.path.exists(STATE):
    state = json.load(open(STATE, encoding="utf-8"))

for site, sitemap in SITES:
    xml = open(sitemap, encoding="utf-8").read()
    urls = re.findall(r"<loc>(https?://[^<]+)</loc>", xml)
    done = set(state.get(site, []))
    pending = [u for u in urls if u not in done]

    if not pending:
        log(f"{site}: fila drenada ({len(done)}/{len(urls)} já submetidas) — nada a fazer")
        continue

    quota = call("GetUrlSubmissionQuota", site)
    d = quota.get("d") or {}
    daily = d.get("DailyQuota", 0)
    log(f"{site}: quota={daily} | pendentes={len(pending)}/{len(urls)}")
    if not daily:
        continue

    batch = pending[: min(int(daily), 500)]
    r = call("SubmitUrlbatch", site, {"siteUrl": site, "urlList": batch})
    ok = isinstance(r, dict) and "_http" not in r and "_err" not in r
    if ok:
        done.update(batch)
        state[site] = sorted(done)
        log(f"{site}: +{len(batch)} submetidas (total {len(done)}/{len(urls)}) -> {r}")
    else:
        log(f"{site}: FALHA no submit -> {r}")

json.dump(state, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
