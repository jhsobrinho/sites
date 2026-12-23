import io, re, os
for site, dom in [('algoritmovivo', 'algoritmovivo.com.br'), ('mavix', 'mavix-ai.com.br')]:
    s = io.open(site + r'\public\llms.txt', encoding='utf-8').read()
    urls = re.findall(r'https://' + dom + r'(/[^)\s]*)', s)
    miss = []
    for u in urls:
        path = u.rstrip('/')
        base = os.path.join(site, 'public', *path.split('/'))
        cand = [base] if path.endswith('.html') else [base + '.html', os.path.join(base, 'index.html')]
        if not any(os.path.exists(c) for c in cand):
            miss.append(u)
    print(site, len(urls), 'urls,', len(miss), 'faltando:', miss)
