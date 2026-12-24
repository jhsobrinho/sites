# -*- coding: utf-8 -*-
import os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, r'F:\projetos_novos\sites')
from _post_templates import (MAVIX_HEAD, MAVIX_MAIN, MAVIX_TAIL,
                             esc, faq_html, faq_jsonld, jsonld_head, card_html, DATE, DATE_HUMAN)
from _postdata_trend_mavix import POSTS_MAVIX

ROOT = r'F:\projetos_novos\sites'

def write_mavix(p):
    doc = (MAVIX_HEAD.format(
        title_tag=p['title_tag'], desc=esc(p['desc']), slug=p['slug'],
        og_title=esc(p['title']), og_desc=esc(p['desc']),
        jsonld=jsonld_head('mavix-ai.com.br', p['slug'], p['title'], p['desc'], p['breadcrumb']))
      + MAVIX_MAIN.format(
        breadcrumb=p['breadcrumb'], h1=p['title'], date=DATE, date_human=DATE_HUMAN,
        readtime=p['readtime'], prose=p['prose'], faq=faq_html(p['faq']))
      + MAVIX_TAIL.replace('{faqjson}', faq_jsonld(p['faq'])))
    open(os.path.join(ROOT,'mavix','public','blog',p['slug']+'.html'),'w',encoding='utf-8').write(doc)

for p in POSTS_MAVIX: write_mavix(p); print('mavix', p['slug'])

idx = os.path.join(ROOT,'mavix','public','blog','index.html')
s = open(idx, encoding='utf-8').read()
i = s.find('<a class="post-card"')
s = s[:i] + ''.join(card_html(p) for p in POSTS_MAVIX) + '\n          ' + s[i:]
open(idx,'w',encoding='utf-8').write(s)

sm = os.path.join(ROOT,'mavix','public','sitemap.xml')
s = open(sm, encoding='utf-8').read()
entries = ''.join(f'''  <url>
    <loc>https://mavix-ai.com.br/blog/{p['slug']}.html</loc>
    <lastmod>{DATE}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
''' for p in POSTS_MAVIX)
s = s.replace('</urlset>', entries + '</urlset>')
open(sm,'w',encoding='utf-8').write(s)
print('mavix index+sitemap ok')
print('DONE')
