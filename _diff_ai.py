# -*- coding: utf-8 -*-
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
d = json.load(open(r'F:\projetos_novos\sites\_seo-audit\audit-algo6.json', encoding='utf-16'))
res = d['results']
# pega uma pagina 85 e uma 100 e compara ai_search_health
lo = next((u, r) for u, r in res.items() if r.get('ai_search_health', {}).get('score') == 85)
hi = next((u, r) for u, r in res.items() if r.get('ai_search_health', {}).get('score') == 100)
for label, (u, r) in [('85', lo), ('100', hi)]:
    print('===', label, u)
    print(json.dumps(r['ai_search_health'], ensure_ascii=False, indent=1)[:3000])
