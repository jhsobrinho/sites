# -*- coding: utf-8 -*-
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
for name in ['audit-algo6.json', 'audit-mavix6.json']:
    d = json.load(open(rf'F:\projetos_novos\sites\_seo-audit\{name}', encoding='utf-16'))
    print('==', name)
    for url, r in d['results'].items():
        for f in r.get('findings', []):
            if f.get('area') == 'canonical':
                print('  ', url, '->', json.dumps(f, ensure_ascii=False)[:300])
