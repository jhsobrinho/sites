# -*- coding: utf-8 -*-
# Adiciona title ao whatsapp-float (fallback de anchor text do Google)
import os, re

pat = re.compile(r'(<a href="https://wa\.me/[^"]*"[^>]*class="whatsapp-float"[^>]*aria-label="([^"]+)")')
n_files = n_subs = 0
for site in ['algoritmovivo', 'mavix']:
    pub = rf'F:\projetos_novos\sites\{site}\public'
    for root, _, fs in os.walk(pub):
        for f in fs:
            if not f.endswith('.html'): continue
            path = os.path.join(root, f)
            s = open(path, encoding='utf-8').read()
            if 'whatsapp-float' not in s or 'class="whatsapp-float" title=' in s: continue
            def repl(m):
                pre, label = m.group(1), m.group(2)
                return pre + f' title="{label}"'
            s2 = pat.sub(repl, s)
            if s2 != s:
                open(path, 'w', encoding='utf-8').write(s2)
                n_files += 1; n_subs += len(pat.findall(s))
print(f'{n_subs} links corrigidos em {n_files} arquivos')
