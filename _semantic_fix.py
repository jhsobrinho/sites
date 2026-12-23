# -*- coding: utf-8 -*-
# Converte blocos genericos <div> em elementos semanticos corretos:
#   <div class="faq">          -> <section class="faq">       (agrupamento tematico)
#   <div class="servico-cta">  -> <aside class="servico-cta"> (conteudo tangencial)
#   <div class="related">      -> <nav class="related">       (links de navegacao)
#   <div class="article-meta"><span>DATA -> <time datetime>   (data de publicacao)
#   caixa "Sobre" (div/p)      -> <aside>                     (info tangencial)
import re, os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def swap_tag(s, cls, new):
    """<div class="cls">...</div>  ->  <new class="cls">...</new>
    assume: conteudo do bloco nao tem <div> aninhado"""
    old_open = f'<div class="{cls}">'
    i = s.find(old_open)
    if i < 0:
        return s, False
    j = s.find('</div>', i)
    if j < 0:
        return s, False
    s = s[:i] + f'<{new} class="{cls}">' + s[i+len(old_open):j] + f'</{new}>' + s[j+6:]
    return s, True

stats = {'time':0, 'faq':0, 'cta':0, 'related':0, 'sobre':0}
files = 0

for site in ['algoritmovivo','mavix']:
    pub = rf'F:\projetos_novos\sites\{site}\public'
    for root,_,fs in os.walk(pub):
        for f in fs:
            if not f.endswith('.html') or f in ('404.html','admin.html','google3a3bd6ad4b521e66.html'):
                continue
            path = os.path.join(root,f)
            s = open(path, encoding='utf-8').read()
            orig = s

            # 1) data no article-meta -> <time>
            m = re.search(r'"datePublished":\s*"(\d{4}-\d{2}-\d{2})"', s)
            if m:
                dp = m.group(1)
                s2 = re.sub(r'(<div class="article-meta">\s*)<span>([^<]+)</span>',
                            lambda mm: mm.group(1) + f'<time datetime="{dp}">{mm.group(2)}</time>',
                            s, count=1)
                if s2 != s: stats['time'] += 1; s = s2

            # 2) faq div -> section
            s, ok = swap_tag(s, 'faq', 'section')
            if ok: stats['faq'] += 1

            # 3) servico-cta div -> aside
            s, ok = swap_tag(s, 'servico-cta', 'aside')
            if ok: stats['cta'] += 1

            # 4) related div -> nav
            s, ok = swap_tag(s, 'related', 'nav')
            if ok: stats['related'] += 1

            # 5) caixa Sobre
            # variante A (algo): <div style="margin-top:36px; ..."><p>...Sobre...</p></div>
            m = re.search(r'<div style="margin-top:36px[^"]*">', s)
            if m and 'Sobre ' in s[m.end():m.end()+900]:
                j = s.find('</div>', m.end())
                s = s[:m.start()] + '<aside' + s[m.start()+4:m.end()] + s[m.end():j] + '</aside>' + s[j+6:]
                stats['sobre'] += 1
            else:
                # variante B (mavix): <p style="border-left:3px solid var(--teal)...">...Sobre...</p>
                m = re.search(r'<p style="border-left:3px solid var\(--teal\)[^"]*">.*?</p>', s, re.S)
                if m and 'Sobre ' in m.group(0):
                    s = s[:m.start()] + '<aside>' + m.group(0) + '</aside>' + s[m.end():]
                    stats['sobre'] += 1

            if s != orig:
                open(path, 'w', encoding='utf-8').write(s)
                files += 1

print('transforms:', stats, '| arquivos:', files)
