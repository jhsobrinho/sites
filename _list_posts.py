import io, os, re, json
out = {}
for site, d in [('algo', r'F:\projetos_novos\sites\algoritmovivo\public\blog'),
                ('mavix', r'F:\projetos_novos\sites\mavix\public\blog')]:
    out[site] = {}
    for f in sorted(os.listdir(d)):
        if not f.endswith('.html') or f == 'index.html':
            continue
        s = io.open(os.path.join(d, f), encoding='utf-8').read()
        if 'faq__item' in s:
            continue
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        h2s = re.findall(r'<h2[^>]*>(.*?)</h2>', s, re.S)
        clean = lambda t: re.sub(r'<[^>]+>', '', t).strip()[:80]
        out[site][f] = {'h1': clean(h1.group(1)) if h1 else '',
                        'h2': [clean(x) for x in h2s][:6]}
io.open(r'F:\projetos_novos\sites\_posts_meta.json', 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=1))
for site in out:
    print(f'=== {site}: {len(out[site])} posts ===')
    for f, m in out[site].items():
        print(f, '|', m['h1'][:70])
