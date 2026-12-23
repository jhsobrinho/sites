# -*- coding: utf-8 -*-
# Rodada 3: converte <div class="X" ...> com atributos extras/multi-classe; so onde ainda <10%
import re, os, sys, io, math
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

SEM = {'header','nav','main','article','section','aside','footer','figure','time','mark','details',
       'h1','h2','h3','h4','h5','h6'}

CONVERTERS = [
    ('servico-prose', 'article'),
    ('container servico-prose', 'article'),
    ('related', 'nav'),
    ('faq', 'section'),
    ('servico-cta', 'aside'),
    ('section__head', 'header'),
    ('blog-grid', 'section'),
    ('wademo', 'figure'),
    ('watool', 'article'),
    ('legal__layout', 'article'),
    ('topbar', 'nav'),
    ('topbar__links', 'nav'),
    ('topbar__social', 'nav'),
    ('cookie-banner', 'aside'),
    ('dropdown', 'nav'),
    ('container page-head__inner', 'header'),   # h1+breadcrumb do page-head
    ('calc', 'article'),                        # ferramenta autocontida
    ('calc__bars', 'figure'),                   # painel de barras = viz
    ('calc__result', 'aside'),                  # painel de resultado
    ('calc__inputs', 'aside'),                  # painel de inputs
    ('wcalc__out', 'aside'),
    ('hero__visual', 'figure'),
    ('kanban', 'figure'),
    ('copilot', 'figure'),
    ('article-meta', 'header'),                 # meta da pagina/post
]

def match_div_close(s, open_end):
    depth = 1; pos = open_end
    while depth:
        no = s.find('<div', pos); nc = s.find('</div>', pos)
        if nc < 0: return -1
        if 0 <= no < nc: depth += 1; pos = no + 4
        else:
            depth -= 1
            if depth == 0: return nc
            pos = nc + 6
    return -1

def convert(s, cls, new):
    # class exata (pode ter outros atributos/posicao); class attr inteiro = cls
    m = re.search(r'<div\b[^>]*\bclass="' + re.escape(cls) + r'"[^>]*>', s)
    if not m: return s, False
    tag_open = m.group(0)
    j = match_div_close(s, m.end())
    if j < 0: return s, False
    new_open = '<' + new + tag_open[4:]           # troca so o nome da tag
    return s[:m.start()] + new_open + s[m.end():j] + f'</{new}>' + s[j+6:], True

def counts(s):
    tags = [t.lower() for t in re.findall(r'<([a-zA-Z0-9]+)[\s>]', s)]
    return len(tags), sum(1 for t in tags if t in SEM)

fixed, left = 0, []
for site in ['algoritmovivo','mavix']:
    pub = rf'F:\projetos_novos\sites\{site}\public'
    for root,_,fs in os.walk(pub):
        for f in fs:
            if not f.endswith('.html') or f in ('404.html','admin.html','google3a3bd6ad4b521e66.html'): continue
            path = os.path.join(root,f)
            s = open(path, encoding='utf-8').read()
            total, sem = counts(s)
            if not total or sem/(total-sem) >= 0.10: continue
            for cls, new in CONVERTERS:
                while sem/(total-sem) < 0.10:
                    s2, ok = convert(s, cls, new)
                    if not ok: break
                    s = s2; sem += 1
                if sem/(total-sem) >= 0.10: break
            total2, sem2 = counts(s)
            if sem2/(total2-sem2) >= 0.10:
                open(path,'w',encoding='utf-8').write(s); fixed += 1
            else:
                rel = os.path.relpath(path, pub).replace(os.sep,'/')
                left.append((site, rel, total2, sem2, round(sem2/(total2-sem2),3), math.ceil(total2/11)-sem2))

print('fixed:', fixed)
print('ainda abaixo:')
for l in left: print('  ', l)
