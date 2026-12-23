# -*- coding: utf-8 -*-
import json, urllib.request, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
KEY = 'f99b15cff599f495ed6a94b3ce4d4925'
for host, urls_file in [
    ('algoritmovivo.com.br', r'F:\projetos_novos\sites\_seo-audit\urls-algo6.txt'),
    ('mavix-ai.com.br',      r'F:\projetos_novos\sites\_seo-audit\urls-mavix6.txt'),
]:
    urls = [l.strip() for l in open(urls_file, encoding='utf-8') if l.strip().startswith('http')]
    payload = {
        'host': host,
        'key': KEY,
        'keyLocation': f'https://{host}/{KEY}.txt',
        'urlList': urls,
    }
    req = urllib.request.Request('https://api.indexnow.org/indexnow',
        data=json.dumps(payload).encode(), headers={'Content-Type':'application/json'})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        print(host, len(urls), 'urls ->', r.status)
    except urllib.error.HTTPError as e:
        print(host, len(urls), 'urls ->', e.code, e.read()[:200])
