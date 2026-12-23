# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
s = open(r'C:\Users\monit\.agents\skills\seo-suite\scripts\site_audit.py', encoding='utf-8').read()
i = 0
while True:
    i = s.lower().find('semantic', i)
    if i < 0: break
    print('='*20, 'pos', i)
    print(s[max(0,i-500):i+900])
    i += 1
