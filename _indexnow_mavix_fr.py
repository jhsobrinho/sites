# -*- coding: utf-8 -*-
# IndexNow mavix: URLs novas do locale FR + nicho turismo nos 6 idiomas.
import json, urllib.request

KEY = 'f99b15cff599f495ed6a94b3ce4d4925'
host = 'mavix-ai.com.br'

SLUGS = ["clinicas","advocacia","contabilidade","taxi","vestuario","construcao",
         "farmacias","revendas","academias","educacao","imobiliarias","provedores","turismo"]

urls = [
    'https://mavix-ai.com.br/fr/',
    'https://mavix-ai.com.br/fr/blog/',
    'https://mavix-ai.com.br/fr/blog/plusieurs-agents-whatsapp.html',
    'https://mavix-ai.com.br/fr/blog/envois-en-masse-whatsapp.html',
    'https://mavix-ai.com.br/fr/blog/chatbot-whatsapp-sans-code.html',
    'https://mavix-ai.com.br/fr/lp/whatsapp/',
]
urls += ['https://mavix-ai.com.br/fr/lp/whatsapp/%s/' % s for s in SLUGS]
for loc in ['', 'en', 'es', 'it', 'pt']:
    p = '/lp/whatsapp/turismo/' if not loc else '/%s/lp/whatsapp/turismo/' % loc
    urls.append('https://mavix-ai.com.br' + p)
urls.append('https://mavix-ai.com.br/sitemap.xml')

payload = {'host': host, 'key': KEY,
           'keyLocation': 'https://%s/%s.txt' % (host, KEY), 'urlList': urls}
req = urllib.request.Request('https://api.indexnow.org/indexnow',
    data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
r = urllib.request.urlopen(req, timeout=30)
print(host, len(urls), 'urls ->', r.status)
