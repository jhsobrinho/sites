# -*- coding: utf-8 -*-
# Spot-check site: no Bing — extrai URLs reais do dominio no HTML
import urllib.request, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
DOMS = r'(algoritmovivo\.com\.br|mavix-ai\.com\.br)'
for q in ['site%3Aalgoritmovivo.com.br', 'site%3Amavix-ai.com.br',
          'site%3Aalgoritmovivo.com.br+automacao-whatsapp',
          'site%3Amavix-ai.com.br+automacao-whatsapp']:
    try:
        h = urllib.request.urlopen(urllib.request.Request('https://www.bing.com/search?q=%s&count=50' % q, headers=UA), timeout=20).read().decode('utf-8', 'replace')
    except Exception as e:
        print(q, 'ERR', e); continue
    urls = sorted(set(re.findall(r'https?://(?:www\.)?' + DOMS + r'[^"&< ]*', h)))
    print('\n== %s -> %d URLs do dominio no HTML' % (q, len(urls)))
    for u in urls[:15]:
        print('   ', u[:120])
