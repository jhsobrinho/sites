# -*- coding: utf-8 -*-
# Poda titles >60 e descriptions >155 em todo mavix/public (idempotente).
# Rodar depois de qualquer gerador (gen_mavix_i18n.py, gen_nichos*.py).
import io, re, os, glob, json, sys

# uso: python _trim_meta.py [pasta-raiz]  (default: mavix/public)
MV = (sys.argv[1] if len(sys.argv) > 1 else
      os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..",
                   "mavix", "public"))
MAX_T, MAX_D = 60, 155

def trim_title(t):
    if len(t) <= MAX_T:
        return t
    # separa head do sufixo de marca
    if " | " in t:
        head, tail = t.rsplit(" | ", 1)
        tail = " | " + tail
    else:
        head, tail = t, ""
    # corta segmento do meio: em-dash, dois-pontos, interroga mantem so a pergunta
    cands = []
    for sep in (" — ", " – ", ": ", "? "):
        if sep in head:
            part = head.split(sep)[0] + ("?" if sep == "? " else "")
            if part.strip():
                cands.append(part.strip())
    cands.append(head)
    for c in cands:
        if len(c) + len(tail) <= MAX_T:
            return c + tail
    # fallback: corta na palavra
    budget = MAX_T - len(tail) - 1
    cut = head[:budget].rsplit(" ", 1)[0].rstrip(" ,;:-—–")
    return cut + "…" + tail

def trim_desc(d):
    if len(d) <= MAX_D:
        return d
    # ultima frase completa que caiba
    m = [x for x in re.finditer(r'[.!?…]["\']?\s', d) if x.end() <= MAX_D]
    if m and m[-1].end() >= 80:
        return d[:m[-1].end()].strip()
    if re.search(r'[.!?…]["\']?$', d[:MAX_D]):
        return d[:MAX_D]
    # corta no em-dash se o pedaco inicial ja diz tudo
    for sep in (" — ", " – ", "; "):
        head = d.split(sep)[0]
        if 80 <= len(head) <= MAX_D:
            return head
    cut = d[:MAX_D - 1].rsplit(" ", 1)[0].rstrip(" ,;:-—–")
    return cut + "…"

def _esc_json(s):
    return s.replace('"', '\\"')

changed = []
for f in glob.glob(os.path.join(MV, "**", "*.html"), recursive=True):
    h = io.open(f, encoding="utf-8").read()
    orig = h
    m = re.search(r'<title>([^<]*)</title>', h)
    if m and len(m.group(1)) > MAX_T:
        new = trim_title(m.group(1))
        h = h.replace("<title>%s</title>" % m.group(1), "<title>%s</title>" % new)
        # og/twitter title espelham
        for attr in ('og:title" content="', 'twitter:title" content="'):
            h = h.replace(attr + m.group(1) + '"', attr + new + '"')
        # JSON-LD headline (BlogPosting)
        h = h.replace('"headline": "%s"' % _esc_json(m.group(1)),
                      '"headline": "%s"' % _esc_json(new))
    m = re.search(r'name="description" content="([^"]*)"', h)
    if m and len(m.group(1)) > MAX_D:
        new = trim_desc(m.group(1))
        h = h.replace('name="description" content="%s"' % m.group(1),
                      'name="description" content="%s"' % new)
        for attr in ('og:description" content="', 'twitter:description" content="'):
            h = h.replace(attr + m.group(1) + '"', attr + new + '"')
        h = re.sub(r'("description": ")(?:[^"\\]|\\.)*(")',
                   lambda mm: mm.group(1) + _esc_json(new) + mm.group(2), h, count=1)
    if h != orig:
        io.open(f, "w", encoding="utf-8").write(h)
        changed.append(f)

print("ajustados:", len(changed))
# resumo do que ainda estoura
left_t, left_d = [], []
for f in glob.glob(os.path.join(MV, "**", "*.html"), recursive=True):
    h = io.open(f, encoding="utf-8").read()
    m = re.search(r'<title>([^<]*)</title>', h)
    if m and len(m.group(1)) > MAX_T:
        left_t.append((f, len(m.group(1))))
    m = re.search(r'name="description" content="([^"]*)"', h)
    if m and len(m.group(1)) > MAX_D:
        left_d.append((f, len(m.group(1))))
print("titles ainda >60:", left_t)
print("descs ainda >155:", left_d)
