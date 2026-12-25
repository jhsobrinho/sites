# -*- coding: utf-8 -*-
import urllib.request, re, json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0'}
KEY = 'f99b15cff599f495ed6a94b3ce4d4925'

for dom in ['algoritmovivo.com.br', 'mavix-ai.com.br']:
    xml = urllib.request.urlopen(urllib.request.Request('https://%s/sitemap.xml' % dom, headers=UA), timeout=20).read().decode()
    urls = re.findall(r'<loc>(https?://[^<]+)</loc>', xml)
    body = json.dumps({'host': dom, 'key': KEY,
                       'keyLocation': 'https://%s/%s.txt' % (dom, KEY),
                       'urlList': urls}).encode()
    r = urllib.request.urlopen(urllib.request.Request('https://api.indexnow.org/indexnow',
                               data=body, headers={'User-Agent': 'Mozilla/5.0', 'Content-Type': 'application/json'}), timeout=30)
    print(dom, '->', r.status, '|', len(urls), 'urls')
