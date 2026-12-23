# -*- coding: utf-8 -*-
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
d = json.load(open(r'F:\projetos_novos\sites\_seo-audit\audit-algo6.json', encoding='utf-16'))
print(type(d))
if isinstance(d, dict):
    print('keys:', list(d.keys()))
    res = d.get('results')
    pages = list(res.values()) if isinstance(res, dict) else (res or d.get('pages') or [])
else:
    pages = d
print('pages:', len(pages))
# acha um finding semantic-html
for p in pages[:200]:
    for f in p.get('findings', p.get('issues', [])):
        if 'semantic' in str(f).lower():
            print('PAGE:', p.get('url'))
            print('FINDING:', json.dumps(f, ensure_ascii=False)[:600])
            sys.exit()
