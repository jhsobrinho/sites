# -*- coding: utf-8 -*-
import urllib.request, re, sys, io, xml.etree.ElementTree as ET
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0'}
B = 'https://noticias.voipsimples.com.br'

def get(p):
    return urllib.request.urlopen(urllib.request.Request(B + '/' + p, headers=UA), timeout=15).read().decode('utf-8', 'replace')

print('== robots.txt =='); print(get('robots.txt'))

sm = get('sitemap.xml')
urls = re.findall(r'<loc>([^<]+)</loc>', sm)
print('== sitemap.xml: %d locs ==' % len(urls))
alts = len(re.findall(r'hreflang', sm))
print('hreflang alternates:', alts)
for u in urls[:15]: print('   ', u)
print('   ...')
open('_seo-audit/urls-voip.txt', 'w', encoding='utf-8').write('\n'.join(urls))
try:
    ET.fromstring(sm); print('XML valido')
except Exception as e:
    print('XML INVALIDO:', e)

llms = get('llms.txt')
print('\n== llms.txt (%d bytes) ==' % len(llms))
print(llms[:1500])
links = re.findall(r'\]\((https?://[^)]+)\)', llms)
print('\nlinks no llms.txt:', len(links))

fx = get('feed.xml')
items = len(re.findall(r'<item>|<entry>', fx))
print('\n== feed.xml: %d items ==' % items)
try:
    ET.fromstring(fx); print('feed XML valido')
except Exception as e:
    print('feed XML INVALIDO:', e)
