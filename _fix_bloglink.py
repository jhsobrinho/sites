import io, os
base = r'F:\projetos_novos\sites\mavix\public'
targets = {
    r'index.html': '/blog/',
    r'en\index.html': '/en/blog/',
    r'es\index.html': '/es/blog/',
    r'it\index.html': '/it/blog/',
    r'pt\index.html': '/pt/blog/',
}
for rel, href in targets.items():
    p = os.path.join(base, rel)
    s = io.open(p, encoding='utf-8').read()
    nav = f'<li><a href="{href}" class="nav__link">Blog</a></li>'
    live = '<li><a href="/live/" class="nav__link nav__link--live">'
    assert nav not in s, rel
    assert live in s, rel
    s = s.replace(live, nav + '\n            ' + live, 1)
    # footer: depois do link #como-funciona sem nav__link
    lines = s.split('\n')
    out, done = [], False
    for ln in lines:
        out.append(ln)
        if not done and 'href="#como-funciona">' in ln and 'nav__link' not in ln:
            indent = ln[:len(ln) - len(ln.lstrip())]
            out.append(f'{indent}<a href="{href}">Blog</a>')
            done = True
    assert done, rel
    io.open(p, 'w', encoding='utf-8').write('\n'.join(out))
    print(rel, 'OK')
