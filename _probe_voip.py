# -*- coding: utf-8 -*-
# Probe inicial: noticias.voipsimples.com.br — stack SEO/AI
import urllib.request, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0'}
B = 'https://noticias.voipsimples.com.br'

for p in ['robots.txt', 'sitemap.xml', 'sitemap_index.xml', 'llms.txt', 'llms-full.txt',
          'feed.xml', 'rss/', 'feed/', 'atom.xml', 'index.xml']:
    try:
        r = urllib.request.urlopen(urllib.request.Request(B + '/' + p, headers=UA), timeout=15)
        body = r.read()
        print('%-22s -> %d | %s | %d bytes' % (p, r.status, r.headers.get('Content-Type', '?')[:40], len(body)))
    except Exception as e:
        print('%-22s -> %s' % (p, getattr(e, 'code', e)))

# homepage basics
h = urllib.request.urlopen(urllib.request.Request(B + '/', headers=UA)).read().decode('utf-8', 'replace')
print('\n== HOME ==')
print('title:', (re.search(r'<title>(.*?)</title>', h, re.S) or [None, '?'])[1][:100])
print('generator:', (re.search(r'name="generator" content="([^"]+)"', h) or [None, '?'])[1])
print('canonical:', (re.search(r'rel="canonical" href="([^"]+)"', h) or [None, '?'])[1])
print('hreflang:', len(re.findall(r'hreflang=', h)))
print('json-ld:', len(re.findall(r'application/ld\+json', h)))
links = sorted(set(re.findall(r'href="(https://noticias\.voipsimples\.com\.br[^"]*|/[^"/][^"]*)"', h)))
print('links internos na home:', len(links))
for l in links[:25]:
    print('   ', l[:100])
