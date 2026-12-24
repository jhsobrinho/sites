# -*- coding: utf-8 -*-
# Corrige a faixa de nichos nos nichos pt-BR: links relativos -> ../slug/ e negrito no atual.
import io, os, re

HERE = os.path.dirname(__file__)
BASE = os.path.join(HERE, "..", "..", "public", "lp", "whatsapp")

for slug in sorted(os.listdir(BASE)):
    f = os.path.join(BASE, slug, "index.html")
    if not os.path.isfile(f):
        continue
    h = io.open(f, encoding="utf-8").read()
    def fix(m):
        s = m.group(1)
        name = m.group(2)
        if s == slug:
            return '<b style="color:var(--teal)">%s</b>' % name
        return '<a href="../%s/" style="color:var(--muted);text-decoration:none">%s</a>' % (s, name)
    h2 = re.sub(r'<a href="([a-z]+)/" style="color:var\(--muted\);text-decoration:none">([^<]+)</a>', fix, h)
    if h2 != h:
        io.open(f, "w", encoding="utf-8", newline="\n").write(h2)
        print("fix:", slug)
