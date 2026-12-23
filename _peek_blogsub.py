# -*- coding: utf-8 -*-
import urllib.request, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
B = 'https://blog.algoritmovivo.com.br'
s = urllib.request.urlopen(B + '/', timeout=15).read().decode('utf-8', errors='replace')
links = sorted(set(re.findall(r'href="(/[a-z0-9][a-z0-9\-/]{3,})"', s)))
print('links internos:', links[:50])
c = re.search(r'rel="canonical" href="([^"]+)', s)
print('canonical:', c.group(1) if c else 'nenhum')
for u in ['/sitemap.xml', '/robots.txt']:
    try:
        r = urllib.request.urlopen(B + u, timeout=10)
        print('=' * 8, u, r.status)
        print(r.read()[:1500].decode('utf-8', errors='replace'))
    except Exception as e:
        print(u, '->', e)
