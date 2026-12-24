# -*- coding: utf-8 -*-
# Insere o link "turismo" na faixa de nichos das maes LP (pt-BR, en, es, it, pt).
import io, os

HERE = os.path.dirname(__file__)
PUB = os.path.join(HERE, "..", "..", "public")

MAES = [
    (os.path.join(PUB, "lp", "whatsapp", "index.html"), "Turismo"),
    (os.path.join(PUB, "en", "lp", "whatsapp", "index.html"), "Tourism &amp; travel"),
    (os.path.join(PUB, "es", "lp", "whatsapp", "index.html"), "Turismo"),
    (os.path.join(PUB, "it", "lp", "whatsapp", "index.html"), "Turismo"),
    (os.path.join(PUB, "pt", "lp", "whatsapp", "index.html"), "Turismo"),
]

for path, label in MAES:
    h = io.open(path, encoding="utf-8").read()
    if 'href="turismo/"' in h:
        print("ja tem:", path)
        continue
    link = ' · <a href="turismo/" style="color:var(--muted);text-decoration:none">%s</a>' % label
    anchor = '<a href="provedores/" style="color:var(--muted);text-decoration:none">'
    i = h.find(anchor)
    if i < 0:
        print("SEM FAIXA:", path)
        continue
    j = h.find("</a>", i) + len("</a>")
    h = h[:j] + link + h[j:]
    io.open(path, "w", encoding="utf-8", newline="\n").write(h)
    print("ok:", path)
