# -*- coding: utf-8 -*-
import urllib.request, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0'}
B = 'https://noticias.voipsimples.com.br'
for p in ['llms.txt', 'llms-full.txt', 'BingSiteAuth.xml', 'assets/img/og.png']:
    try:
        r = urllib.request.urlopen(urllib.request.Request(B + '/' + p, headers=UA), timeout=15)
        print('%-45s %d | %d bytes' % (p, r.status, len(r.read())))
    except Exception as e:
        print('%-45s %s' % (p, getattr(e, 'code', e)))

llms = urllib.request.urlopen(urllib.request.Request(B + '/llms.txt', headers=UA)).read().decode()
print('llms links:', len(re.findall(r'\]\(http', llms)),
      '| EN:', '## Articles' in llms, '| ES:', re.search(r'## Art.culos', llms) is not None)

for u in ['en/artigos/eca-digital-play-store.html',
          'es/artigos/eca-digital-play-store.html',
          'artigos/agendamento-online.html']:
    h = urllib.request.urlopen(urllib.request.Request(B + '/' + u, headers=UA)).read().decode()
    t = re.search(r'<title>([^<]+)</title>', h).group(1)
    d = re.search(r'name="description" content="([^"]+)"', h)
    print(u, '| title', len(t), 'chars | desc', len(d.group(1)) if d else '?')

sm = urllib.request.urlopen(urllib.request.Request(B + '/sitemap.xml', headers=UA)).read().decode()
smset = set(re.findall(r'<loc>([^<]+)</loc>', sm))
lset = set(re.findall(r'\]\((https?://[^)]+)\)', llms))
miss = [u for u in smset if u not in lset]
arts = [u for u in miss if '/artigos/' in u]
print('sitemap->llms faltando:', len(miss), '| sendo artigos:', len(arts), arts)
