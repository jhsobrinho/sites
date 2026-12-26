# -*- coding: utf-8 -*-
import re, io, html, json
SLUGS = ['whatsapp-chatbot','agentes-de-ia','integracao-erp','sistemas-clinicas','telefonia-voip','voicebot']
allsegs = {}
for slug in SLUGS:
    c = io.open('algoritmovivo/public/solucoes/%s.html' % slug, encoding='utf-8').read()
    segs = []
    for m in re.finditer(r'>([^<]+)<', c):
        t = html.unescape(m.group(1)).strip()
        if t and not re.match(r'^[\s·/»›—\-.()]+$', t) and len(t) > 1:
            segs.append(t)
    for m in re.finditer(r"txt: '((?:[^'\\]|\\.)*)'", c):
        segs.append('JS:' + m.group(1))
    for m in re.finditer(r'(title|description)" content="([^"]*)"', c):
        segs.append('META:' + m.group(2))
    for m in re.finditer(r'aria-label="([^"]+)"', c):
        segs.append('ARIA:' + m.group(1))
    seen = set(); segs = [s for s in segs if not (s in seen or seen.add(s))]
    allsegs[slug] = segs
json.dump(allsegs, io.open('_solucoes_segs.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in allsegs.items()})
