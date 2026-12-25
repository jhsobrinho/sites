# -*- coding: utf-8 -*-
import urllib.request, re, json, sys, io
import xml.etree.ElementTree as ET
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120'}

def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20)
    return r.status, r.read().decode('utf-8', 'replace')

for site, dom in [('ALGO', 'algoritmovivo.com.br'), ('MAVIX', 'mavix-ai.com.br')]:
    print('=' * 10, site)
    s, x = get('https://%s/sitemap.xml' % dom)
    ET.fromstring(x)
    print('sitemap:', s, len(re.findall(r'<loc>', x)), 'locs +', len(re.findall(r'xhtml:link', x)), 'alternates (XML valido)')
    s, r = get('https://%s/robots.txt' % dom)
    print('robots:', s, '| Content-Signal:', 'Content-Signal' in r, '| Perplexity-User:', 'Perplexity-User' in r, '| Sitemap decl:', 'Sitemap:' in r)
    s, f = get('https://%s/blog/feed.xml' % dom)
    ET.fromstring(f)
    print('feed.xml:', s, f.count('<item>'), 'items (XML valido)')
    s, l = get('https://%s/llms.txt' % dom)
    print('llms.txt:', s, len(re.findall(r'\]\(http', l)), 'links |', len(l) // 1024, 'KB')
    s, lf = get('https://%s/llms-full.txt' % dom)
    print('llms-full:', s, len(lf) // 1024, 'KB |', lf.count('Source:'), 'secoes')
    bad = tot = 0
    for u in ['https://%s/' % dom, 'https://%s/blog/' % dom, 'https://%s/blog/automacao-whatsapp-como-funciona.html' % dom]:
        _, h = get(u)
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            tot += 1
            try:
                json.loads(m)
            except Exception:
                bad += 1
    print('JSON-LD sample:', tot, 'blocos,', bad, 'quebrados')
