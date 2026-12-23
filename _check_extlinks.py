# -*- coding: utf-8 -*-
import os, re
from html.parser import HTMLParser
from collections import Counter

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.hrefs=[]
    def handle_starttag(self, tag, attrs):
        if tag=='a':
            d=dict(attrs)
            if 'href' in d: self.hrefs.append(d['href'])

for site in ['algoritmovivo','mavix']:
    pub=rf'F:\projetos_novos\sites\{site}\public'
    ext=Counter(); per_file={}
    for root,_,fs in os.walk(pub):
        for f in fs:
            if not f.endswith('.html') or f in ('404.html','admin.html'): continue
            rel=os.path.relpath(os.path.join(root,f),pub).replace(os.sep,'/')
            p=P(); p.feed(open(os.path.join(root,f),encoding='utf-8').read())
            exts=[h for h in p.hrefs if h.startswith('http') and 'algoritmovivo.com.br' not in h and 'mavix-ai.com.br' not in h]
            if rel.startswith('blog/'):
                per_file[rel]=len([h for h in exts if not any(x in h for x in ['wa.me','instagram','google.com/maps','facebook','linkedin'])])
            for h in exts:
                dom=re.sub(r'^https?://(www\.)?','',h).split('/')[0]
                ext[dom]+=1
    print(site, 'external domains:', dict(ext.most_common(10)))
    nz=[k for k,v in per_file.items() if v>0]
    print(f'  blog posts w/ external source links: {len(nz)}/{len(per_file)}')
