# -*- coding: utf-8 -*-
import re, os
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self._a=None
    def handle_starttag(self, tag, attrs):
        d=dict(attrs)
        if tag=='a' and 'href' in d:
            self._a=(d['href'],d.get('title'),d.get('aria-label')); self._txt=[]; self._alt=None
        elif tag=='img' and self._a is not None:
            self._alt=d.get('alt')
    def handle_data(self,d):
        if self._a is not None: self._txt.append(d)
    def handle_endtag(self,tag):
        if tag=='a' and self._a is not None:
            self.links.append((self._a[0],' '.join(self._txt).strip(),self._alt,self._a[1],self._a[2])); self._a=None

from collections import Counter
for site in ['algoritmovivo','mavix']:
    pub=rf'F:\projetos_novos\sites\{site}\public'
    bad=[]
    for root,_,fs in os.walk(pub):
        for f in fs:
            if not f.endswith('.html'): continue
            rel=os.path.relpath(os.path.join(root,f),pub).replace(os.sep,'/')
            p=P(); p.feed(open(os.path.join(root,f),encoding='utf-8').read())
            for h,t,a,ti,al in p.links:
                if not t and not a and not ti:
                    bad.append((site,rel,h,al))
    c=Counter((h,al) for _,_,h,al in bad)
    print(site, 'empty-without-title:', len(bad))
    for k,v in c.most_common(10): print('  ',v,k)
