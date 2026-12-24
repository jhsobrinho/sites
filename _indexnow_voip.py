# -*- coding: utf-8 -*-
import json, urllib.request, sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
KEY = 'b3f8a2c7d91e4f6a5b0c8d2e1f3a7b94'
HOST = 'noticias.voipsimples.com.br'
sm = open(r'F:\projetos_novos\sites\voipsimples\public\sitemap.xml', encoding='utf-8').read()
urls = re.findall(r'<loc>(.*?)</loc>', sm)
payload = {'host': HOST, 'key': KEY,
           'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls}
req = urllib.request.Request('https://api.indexnow.org/indexnow',
    data=json.dumps(payload).encode(), headers={'Content-Type':'application/json'})
try:
    r = urllib.request.urlopen(req, timeout=30)
    print(HOST, len(urls), 'urls ->', r.status)
except urllib.error.HTTPError as e:
    print(HOST, len(urls), 'urls ->', e.code, e.read()[:200])
