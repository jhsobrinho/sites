# -*- coding: utf-8 -*-
import io, re, os
for loc, slug in [('en','whatsapp-chatbot'),('fr','voicebot'),('es','sistemas-clinicas'),('it','integracao-erp'),('pt','agentes-de-ia')]:
    h = io.open('algoritmovivo/public/%s/solucoes/%s.html' % (loc, slug), encoding='utf-8').read()
    print('=== %s/%s ===' % (loc, slug))
    for m in re.finditer(r'href="([^"]*(?:blog|lp/|live/)[^"]*)"', h):
        u = m.group(1)
        # existe?
        if u.startswith('/'):
            exists = u.endswith('/') and os.path.isdir('algoritmovivo/public' + u) or \
                     u.endswith('.html') and os.path.exists('algoritmovivo/public' + u)
            print('  %-70s exists=%s' % (u, exists))
        else:
            print('  REL:', u)
