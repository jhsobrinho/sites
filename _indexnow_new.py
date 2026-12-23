# -*- coding: utf-8 -*-
import json, urllib.request, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, r'F:\projetos_novos\sites')
from _postdata import POSTS_ALGO
KEY = 'f99b15cff599f495ed6a94b3ce4d4925'
slugs = [p['slug'] for p in POSTS_ALGO]
for host in ['algoritmovivo.com.br', 'mavix-ai.com.br']:
    urls = [f'https://{host}/blog/{s}.html' for s in slugs] + [f'https://{host}/blog/', f'https://{host}/sitemap.xml']
    payload = {'host': host, 'key': KEY, 'keyLocation': f'https://{host}/{KEY}.txt', 'urlList': urls}
    req = urllib.request.Request('https://api.indexnow.org/indexnow',
        data=json.dumps(payload).encode(), headers={'Content-Type':'application/json'})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        print(host, len(urls), 'urls ->', r.status)
    except urllib.error.HTTPError as e:
        print(host, '->', e.code, e.read()[:200])
