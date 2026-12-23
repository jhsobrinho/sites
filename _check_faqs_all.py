import io, re, json, os
bad = []
tot = 0
for d in [r'F:\projetos_novos\sites\algoritmovivo\public\blog',
          r'F:\projetos_novos\sites\mavix\public\blog']:
    for f in sorted(os.listdir(d)):
        if not f.endswith('.html') or f == 'index.html':
            continue
        s = io.open(os.path.join(d, f), encoding='utf-8').read()
        if 'faq__item' not in s:
            continue
        tot += 1
        lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        try:
            types = [json.loads(x).get('@type', 'g') for x in lds]
            assert 'FAQPage' in types
        except Exception as e:
            bad.append((d.split('\\')[-3], f, str(e)[:50]))
        # integridade basica: fechamentos
        for tag in ['</html>', '</body>', '</main>', '</footer>']:
            if s.count(tag) != 1:
                bad.append((d.split('\\')[-3], f, f'{tag} x{s.count(tag)}'))
print('posts com faq:', tot, '| problemas:', len(bad))
for b in bad[:15]: print(' ', b)
