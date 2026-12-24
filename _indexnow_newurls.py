# -*- coding: utf-8 -*-
# Submete as URLs novas (post omnichannel + 7 nichos) pro IndexNow
import json, urllib.request, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
KEY = 'f99b15cff599f495ed6a94b3ce4d4925'
slugs = ['atendimento-omnichannel','ia-para-farmacias','ia-para-transportadoras','ia-para-condominios',
         'ia-para-oticas','ia-para-escolas-de-idiomas','ia-para-moveis-planejados','ia-para-buffets-e-eventos']
for host in ['algoritmovivo.com.br','mavix-ai.com.br']:
    urls = [f'https://{host}/blog/{s}.html' for s in slugs]
    payload = {'host': host, 'key': KEY,
               'keyLocation': f'https://{host}/{KEY}.txt', 'urlList': urls}
    req = urllib.request.Request('https://api.indexnow.org/indexnow',
        data=json.dumps(payload).encode(), headers={'Content-Type':'application/json'})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        print(host, len(urls), 'urls ->', r.status)
    except urllib.error.HTTPError as e:
        print(host, len(urls), 'urls ->', e.code, e.read()[:200])
