# -*- coding: utf-8 -*-
# Rodada 2: conversoes honestas div->semantico ate ratio >= 10% (formula real: sem/(all-sem))
import re, os, sys, io, math
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

SEM = {'header','nav','main','article','section','aside','footer','figure','time','mark','details',
       'h1','h2','h3','h4','h5','h6'}

# ordem = prioridade; todas semanticamente corretas
CONVERTERS = [
    ('servico-prose', 'article'),   # corpo do post/pagina de servico
    ('related', 'nav'),             # links relacionados
    ('faq', 'section'),             # sobra de rodada 1
    ('servico-cta', 'aside'),       # sobra de rodada 1
    ('section__head', 'header'),    # cabecalho de <section> (varios por pagina)
    ('blog-grid', 'section'),       # grade de posts = agrupamento tematico
    ('wademo', 'figure'),           # demo de conversa = figura ilustrativa
    ('watool', 'article'),          # ferramenta autocontida
    ('legal__layout', 'article'),   # documento legal
    ('topbar', 'nav'),              # barra de links utilitarios
    ('topbar__links', 'nav'),       # grupo de links do topbar
    ('cookie-banner', 'aside'),     # banner tangencial
    ('dropdown', 'nav'),            # menu dropdown de links
    ('wcalc__out', 'aside'),        # painel de resultado (tangencial ao form)
    ('hero__visual', 'figure'),     # ilustracao do hero
    ('kanban', 'figure'),           # mock de kanban ilustrativo
    ('copilot', 'figure'),          # mock ilustrativo
    ('pixel', 'figure'),            # mock ilustrativo
]

def match_div_close(s, open_end):
    """posicao do </div> que fecha o <div> aberto antes de open_end (depth-aware)"""
    depth = 1
    pos = open_end
    while depth:
        no = s.find('<div', pos)
        nc = s.find('</div>', pos)
        if nc < 0: return -1
        if 0 <= no < nc:
            depth += 1; pos = no + 4
        else:
            depth -= 1
            if depth == 0: return nc
            pos = nc + 6
    return -1

def convert(s, cls, new):
    """converte UM <div class="cls"> em <new>; retorna (s, ok)"""
    pat = f'<div class="{cls}">'
    i = s.find(pat)
    if i < 0: return s, False
    open_end = i + len(pat)
    j = match_div_close(s, open_end)
    if j < 0: return s, False
    return s[:i] + f'<{new} class="{cls}">' + s[open_end:j] + f'</{new}>' + s[j+6:], True

def counts(s):
    tags = [t.lower() for t in re.findall(r'<([a-zA-Z0-9]+)[\s>]', s)]
    return len(tags), sum(1 for t in tags if t in SEM)

results = {'fixed':0, 'partial':0, 'skipped':0}
left = []
for site in ['algoritmovivo','mavix']:
    pub = rf'F:\projetos_novos\sites\{site}\public'
    for root,_,fs in os.walk(pub):
        for f in fs:
            if not f.endswith('.html') or f in ('404.html','admin.html','google3a3bd6ad4b521e66.html'): continue
            path = os.path.join(root,f)
            s = open(path, encoding='utf-8').read()
            total, sem = counts(s)
            if not total or sem >= math.ceil(total/11): continue
            need = math.ceil(total/11) - sem
            applied = []
            for cls, new in CONVERTERS:
                while sem < math.ceil((total)/11):
                    s2, ok = convert(s, cls, new)
                    if not ok: break
                    s = s2; total += 0  # conversao nao muda total
                    sem += 1; applied.append(f'{cls}>{new}')
                if sem >= math.ceil(total/11): break
            total2, sem2 = counts(s)
            rel = os.path.relpath(path, pub).replace(os.sep,'/')
            if sem2/(total2-sem2) >= 0.10:
                open(path,'w',encoding='utf-8').write(s)
                results['fixed'] += 1
            else:
                if s != open(path,encoding='utf-8').read():
                    open(path,'w',encoding='utf-8').write(s)
                results['partial'] += 1
                left.append((site, rel, total2, sem2, round(sem2/(total2-sem2),3), math.ceil(total2/11)-sem2))

print(results)
print('ainda abaixo:')
for l in left: print('  ', l)
