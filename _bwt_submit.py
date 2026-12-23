# -*- coding: utf-8 -*-
# Submit URLs em lote pro Bing Webmaster Tools (SubmitUrlbatch)
# Uso: python _bwt_submit.py <siteUrl> <sitemap.xml>
import json, sys, urllib.request, urllib.parse, re

API = "https://ssl.bing.com/webmaster/api.svc/json"
KEY = open(r"F:\projetos_novos\sites\.secrets\bwt-apikey.txt").read().strip()

def call(method, path, site=None, body=None):
    q = {"apikey": KEY}
    if site:
        q["siteUrl"] = site
    url = f"{API}/{path}?{urllib.parse.urlencode(q)}"
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        return json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError as e:
        return {"_http": e.code, "_body": e.read().decode()[:400]}

site, sitemap = sys.argv[1], sys.argv[2]
xml = open(sitemap, encoding="utf-8").read()
urls = re.findall(r"<loc>(https?://[^<]+)</loc>", xml)
print(f"site={site} | {len(urls)} URLs no sitemap")

quota = call("GET", "GetUrlSubmissionQuota", site)
print("quota:", quota)

r = call("POST", "SubmitUrlbatch", body={"siteUrl": site, "urlList": urls})
print("submit:", r)
