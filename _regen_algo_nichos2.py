# -*- coding: utf-8 -*-
import os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, r'F:\projetos_novos\sites')
from _post_templates import (ALGO_HEAD, ALGO_MAIN, ALGO_TAIL,
                             esc, faq_html, faq_jsonld, jsonld_head)
from _postdata_nichos2 import POSTS_ALGO, DATE

ROOT = r'F:\projetos_novos\sites'
for p in POSTS_ALGO:
    doc = (ALGO_HEAD.format(
        title_tag=p['title_tag'], desc=esc(p['desc']), slug=p['slug'],
        og_title=esc(p['title']), og_desc=esc(p['desc']),
        jsonld=jsonld_head('algoritmovivo.com.br', p['slug'], p['title'], p['desc'], p['breadcrumb']))
      + ALGO_MAIN.format(
        breadcrumb=p['breadcrumb'], h1=p['title'], date=DATE, date_human='23 de dezembro de 2026',
        readtime=p['readtime'], prose=p['prose'], faq=faq_html(p['faq']),
        cta_text=p['cta'][0], cta_btn=p['cta'][1],
        related=''.join(f'          <a class="related__link" href="{u}"><b>{t}</b><small>{d}</small></a>\n' for u,t,d in p['related']))
      + ALGO_TAIL.replace('{faqjson}', faq_jsonld(p['faq'])))
    open(os.path.join(ROOT,'algoritmovivo','public','blog',p['slug']+'.html'),'w',encoding='utf-8').write(doc)
    print('regen', p['slug'])

# valida: todos os related links existem
import re
ok = True
for p in POSTS_ALGO:
    for u, t, d in p['related']:
        exists = os.path.exists(os.path.join(ROOT,'algoritmovivo','public','blog',u))
        if not exists:
            ok = False
            print('BROKEN', p['slug'], '->', u)
print('links ok' if ok else 'BROKEN LINKS')
