# -*- coding: utf-8 -*-
# Auditoria de links vs doc do Google (links-crawlable)
import os, re
from html.parser import HTMLParser

GENERIC = {'clique aqui', 'clique', 'aqui', 'saiba mais', 'leia mais', 'ver mais',
           'site', 'website', 'artigo', 'link', 'click here', 'read more', 'learn more'}

class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []          # (href, text, has_img_alt)
        self._a = None
        self._img_alt = None
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'a' and 'href' in d:
            self._a = d['href']; self._txt = []; self._img_alt = None
        elif tag == 'img' and self._a is not None:
            self._img_alt = d.get('alt')
    def handle_data(self, data):
        if self._a is not None: self._txt.append(data)
    def handle_endtag(self, tag):
        if tag == 'a' and self._a is not None:
            self.links.append((self._a, ' '.join(self._txt).strip(), self._img_alt))
            self._a = None

issues = {'js_href': [], 'empty': [], 'generic': [], 'img_noalt': []}
totals = {}

for site in ['algoritmovivo', 'mavix']:
    pub = rf'F:\projetos_novos\sites\{site}\public'
    for root, _, fs in os.walk(pub):
        for f in fs:
            if not f.endswith('.html') or f in ('404.html', 'admin.html', 'google3a3bd6ad4b521e66.html'): continue
            path = os.path.join(root, f)
            rel = os.path.relpath(path, pub).replace(os.sep, '/')
            p = P(); p.feed(open(path, encoding='utf-8').read())
            totals[site] = totals.get(site, 0) + len(p.links)
            for href, txt, img_alt in p.links:
                if href.strip().lower().startswith('javascript:'):
                    issues['js_href'].append((rel, href))
                if not txt and img_alt is None:
                    issues['empty'].append((rel, href))
                if not txt and img_alt is not None and not img_alt.strip():
                    issues['img_noalt'].append((rel, href))
                if txt.lower() in GENERIC:
                    issues['generic'].append((rel, href, txt))

print('total links:', totals)
for k, v in issues.items():
    print(f'\n== {k}: {len(v)}')
    for it in v[:15]: print('  ', it)
