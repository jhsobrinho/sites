f = r'F:\projetos_novos\sites\algoritmovivo\_dev\build\gen_mavix_i18n.py'
h = open(f, encoding='utf-8-sig').read()
old = '''    h = re.sub(r'\\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)'''
new = '''    h = re.sub(r'\\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)
    h = re.sub(r'\\s*<span class="nav__lang">.*?</span>', '', h)
    h = re.sub(r'\\s*<span class="footer__lang">.*?</span>', '', h)'''
assert old in h; h = h.replace(old, new)
# bump ?v= nos homes gerados
old2 = '''    d = os.path.join(MV, loc)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)'''
new2 = '''    h = re.sub(r'(assets/(?:css|js)/[a-z.-]+\\.(?:min\\.)?(?:css|js))(?!\\?v=)', r'\\1?v=20261222', h)
    d = os.path.join(MV, loc)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)'''
assert old2 in h; h = h.replace(old2, new2)
open(f,'w',encoding='utf-8').write(h)
print('fix ok')
