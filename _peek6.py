# -*- coding: utf-8 -*-
import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from collections import Counter

for label, path in [
    ('soluc-mavix', r'F:\projetos_novos\sites\mavix\public\solucoes\whatsapp-chatbot.html'),
    ('enpost-mavix', r'F:\projetos_novos\sites\mavix\public\en\blog\whatsapp-bulk-messaging.html'),
    ('blogidx-algo', r'F:\projetos_novos\sites\algoritmovivo\public\blog\index.html'),
    ('home-mavix', r'F:\projetos_novos\sites\mavix\public\index.html'),
    ('termos-mavix', r'F:\projetos_novos\sites\mavix\public\termos-uso.html'),
]:
    s = open(path, encoding='utf-8').read()
    print('='*14, label)
    divs = Counter(re.findall(r'<div class="([^"]+)"', s))
    print('divs:', divs.most_common(16))
    # ja-semantics existentes
    print('sem:', Counter(t.lower() for t in re.findall(r'<(header|nav|main|article|section|aside|footer|figure|time|mark|details|h[1-6])[\s>]', s)).most_common())
