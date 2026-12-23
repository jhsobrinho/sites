import io, re, pathlib

total = 0
for site in ('algoritmovivo', 'mavix'):
    n = 0
    for p in pathlib.Path(site, 'public').rglob('*.html'):
        s = io.open(p, encoding='utf-8').read()
        s2 = re.sub(r'href="((?:\.\./)+)index\.html"', r'href="\1"', s)
        s2 = re.sub(r'href="index\.html"', 'href="./"', s2)
        if s2 != s:
            io.open(p, 'w', encoding='utf-8', newline='').write(s2)
            n += 1
    print(site, n, 'arquivos')
    total += n
print('total', total)
