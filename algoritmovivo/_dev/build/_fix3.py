f = r'F:\projetos_novos\sites\algoritmovivo\_dev\build\gen_mavix_i18n.py'
h = open(f, encoding='utf-8-sig').read()

anchor = '''    for s2, m in SLUGS.items():
        h = h.replace('href="%s.html"' % s2, 'href="%s.html"' % m[loc])
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)'''

new = '''    DATEMETA = {"en":"December 22, 2026 · 6 min read","es":"22 de diciembre de 2026 · 6 min de lectura",
                "it":"22 dicembre 2026 · 6 min di lettura","pt":"22 de dezembro de 2026 · 6 min de leitura"}
    for s2, m in SLUGS.items():
        t = POST_T[s2]
        newcard = ('<a class="post-card" href="%s.html">\\n'
                   '          <span class="post-card__tag">%s</span>\\n'
                   '          <h2>%s</h2>\\n'
                   '          <p>%s</p>\\n'
                   '          <span class="post-card__meta">%s</span>\\n'
                   '        </a>' % (m[loc], t["tag"][loc], t["title"][loc],
                                    t["excerpt"][loc], DATEMETA[loc]))
        h = re.sub(r'<a class="post-card" href="%s\\.html">.*?</a>' % re.escape(s2),
                   lambda mm: newcard, h, flags=re.S)
    h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)'''

assert anchor in h, 'anchor nao achou'
h = h.replace(anchor, new)
open(f,'w',encoding='utf-8').write(h)
print('index builder ok')
