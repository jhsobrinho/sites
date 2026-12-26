# -*- coding: utf-8 -*-
# Restaura links solucoes nos i18n: versao @59d6856 (pre-flatten lp/whatsapp)
# com links (../)+solucoes/<slug>.html -> /<loc>/solucoes/<slug>.html
import io, re, subprocess, os
LOCS = ["en", "es", "it", "pt", "fr"]
files = subprocess.check_output(
    ["git", "diff", "--name-only", "eab4673^", "eab4673"],
    cwd=".").decode("utf-8").splitlines()
n = 0
for f in files:
    f = f.strip()
    m = re.match(r'algoritmovivo/public/(en|es|it|pt|fr)/', f)
    if not m:
        continue
    loc = m.group(1)
    old = subprocess.check_output(
        ["git", "show", "eab4673^:" + f.replace("\\", "/")], cwd=".")
    h = old.decode("utf-8")
    h2 = re.sub(r'href="(?:\.\./)*solucoes/([a-z-]+)\.html"',
                lambda mm: 'href="/%s/solucoes/%s.html"' % (loc, mm.group(1)), h)
    if h2 != h:
        io.open(f, "w", encoding="utf-8").write(h2)
        n += h2.count('/solucoes/')
        print("%s: %d links" % (f, len(re.findall(r'/solucoes/', h2))))
print("total links:", n)
