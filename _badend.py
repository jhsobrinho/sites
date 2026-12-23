import io, re, os
SITES = r'F:\projetos_novos\sites'
bad_end = re.compile(r'\b(de|da|do|das|dos|e|para|com|em|a|o|as|os|um|uma|no|na|nos|nas|que|por|sem|sob|mais|sua|seu|ou)\s*\|', re.I)
for site in ['algoritmovivo','mavix']:
    base = SITES + '\\' + site + r'\public'
    for root, dirs, files in os.walk(base):
        for f in files:
            if not f.endswith('.html'): continue
            fp = os.path.join(root, f)
            s = io.open(fp, encoding='utf-8').read()
            m = re.search(r'<title>(.*?)</title>', s)
            if m and bad_end.search(m.group(1)):
                print(site, os.path.relpath(fp, base), '=>', m.group(1))
