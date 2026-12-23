# -*- coding: utf-8 -*-
import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
s = open(r'C:\Users\monit\.agents\skills\seo-suite\scripts\site_audit.py', encoding='utf-8').read()
for m in re.finditer(r'SEMANTIC_TAGS|semantic', s):
    i = m.start()
    if i < 5000: continue
    print('='*20, 'pos', i)
    print(s[max(0,i-400):i+700])
    if i > 60000: break
