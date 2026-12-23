# -*- coding: utf-8 -*-
s = open(r'F:\projetos_novos\sites\_gen_batch.py', encoding='utf-8').read()
i = s.find('# ================= ALGO =================')
k = s.find('# ---- gerar ALGO ----')
tmpl = s[i:k]
hdr = "# -*- coding: utf-8 -*-\n# templates compartilhados dos posts (extraido de _gen_batch.py)\nimport json\n\n"
out = hdr + 'ROOT = r"F:\\projetos_novos\\sites"\n\n'
# helpers primeiro (esc, faq, jsonld) estao antes do bloco — extrair tb
j = s.find('def esc(')
helpers = s[j:s.find('# ================= ALGO =================')]
out = hdr + helpers + tmpl
open(r'F:\projetos_novos\sites\_post_templates.py', 'w', encoding='utf-8').write(out)
print('ok', len(out))
