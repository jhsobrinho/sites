# -*- coding: utf-8 -*-
import urllib.request, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
B = 'https://blog.algoritmovivo.com.br'

# post do sitemap
u = B + '/blog/como-conectar-o-whatsapp-ao-erp-para-consultar-dados-e-automatizar-tarefas'
try:
    r = urllib.request.urlopen(u, timeout=15)
    s = r.read().decode('utf-8', errors='replace')
    print('post:', r.status, len(s), 'bytes')
    t = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    print('h1:', re.sub(r'<[^>]+>', '', t.group(1))[:120] if t else None)
    c = re.search(r'rel="canonical" href="([^"]+)', s)
    print('canonical:', c.group(1) if c else 'nenhum')
    ld = re.findall(r'application/ld\+json[^>]*>(.*?)</script>', s, re.S)
    print('jsonld:', len(ld), 'blocos')
    for l in ld[:2]: print('  ', l[:200])
    txt = re.sub(r'<[^>]+>', ' ', s); txt = re.sub(r'\s+', ' ', txt)
    print('words aprox:', len(txt.split()))
except Exception as e:
    print('post ERRO:', e)

# homepage renderiza posts via JS? procura link do post no HTML cru
s2 = urllib.request.urlopen(B + '/', timeout=15).read().decode('utf-8', errors='replace')
print('post link na home (HTML cru):', 'como-conectar' in s2)
print('rss link na home:', 'rss' in s2.lower())
