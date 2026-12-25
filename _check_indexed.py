# -*- coding: utf-8 -*-
# Spot-check de indexacao via site: no Bing e Google (amostra)
import urllib.request, urllib.parse, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}

def fetch(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20)
        return r.status, r.read().decode('utf-8', 'replace')
    except Exception as e:
        return -1, str(e)

for dom in ['algoritmovivo.com.br', 'mavix-ai.com.br']:
    print('=' * 8, dom)
    s, h = fetch('https://www.bing.com/search?q=' + urllib.parse.quote('site:%s' % dom) + '&count=50')
    # conta cit/links do dominio
    cites = len(set(re.findall(r'<cite[^>]*>\s*(?:https?://)?(www\.)?%s' % re.escape(dom), h)))
    res = re.findall(r'class="b_results"', h)
    print('  bing site: ->', s, '| resultados aprox:', h.count('<li class="b_algo"'))
    # paginas-chave especificas (posts novos + LPs)
    checks = ['/blog/automacao-whatsapp-como-funciona.html', '/en/blog/whatsapp-automation-how-it-works.html',
              '/lp/whatsapp/turismo/', '/en/lp/whatsapp/clinicas/']
    for p in checks:
        s2, h2 = fetch('https://www.bing.com/search?q=' + urllib.parse.quote('site:%s%s' % (dom, p)))
        found = ('%s%s' % (dom, p)) in h2
        print('   ', p, '->', 'INDEXED' if found else 'nao achado (pode ser ainda)', '| status', s2)
