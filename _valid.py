import io, re, os, html
SITES = r'F:\projetos_novos\sites'
long_t, long_d, no_tw = [], [], []
for site in ['algoritmovivo','mavix']:
    base = SITES + '\\' + site + r'\public'
    for root, dirs, files in os.walk(base):
        for f in files:
            if not f.endswith('.html'): continue
            fp = os.path.join(root, f); rel = site+'/'+os.path.relpath(fp,base)
            s = io.open(fp, encoding='utf-8').read()
            m = re.search(r'<title>(.*?)</title>', s, re.S)
            if m and len(html.unescape(m.group(1).strip())) > 60: long_t.append((rel, len(html.unescape(m.group(1).strip()))))
            m = re.search(r'<meta name="description" content="([^"]*)"', s)
            if m and len(html.unescape(m.group(1))) > 155: long_d.append((rel, len(html.unescape(m.group(1)))))
            if 'name="twitter:title"' not in s: no_tw.append(rel)
print('titles >60:', len(long_t), long_t[:8])
print('descs >155:', len(long_d), long_d[:8])
print('sem twitter:title:', len(no_tw), no_tw[:8])
