# -*- coding: utf-8 -*-
import io, json, os, sys
sys.path.insert(0, r'F:\projetos_novos\sites')
from _faqdata_mavix import FAQS

DIR = r'F:\projetos_novos\sites\mavix\public\blog'
LABEL = 'Perguntas frequentes'

def faq_html(faqs):
    items = ''.join(
        f'          <details class="faq__item">\n            <summary>{q}</summary>\n            <p>{a}</p>\n          </details>\n'
        for q, a in faqs)
    return f'          <h2>{LABEL}</h2>\n          <div class="faq">\n{items}          </div>\n'

def faq_ld(faqs):
    g = {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return '\n<script type="application/ld+json">\n' + json.dumps(g, ensure_ascii=False, indent=2) + '\n</script>'

ANCHORS = ['          <div class="servico-cta">',
           '<div class="servico-cta">']
fail = []
for slug, faqs in FAQS.items():
    p = os.path.join(DIR, slug)
    s = io.open(p, encoding='utf-8').read()
    if 'faq__item' in s:
        continue
    done = False
    for a in ANCHORS:
        if s.count(a) == 1:
            s = s.replace(a, faq_html(faqs) + a)
            done = True
            break
    if not done:
        fail.append(slug)
        print('FALHOU', slug)
        continue
    s = s.replace('</body>', faq_ld(faqs) + '\n</body>')
    io.open(p, 'w', encoding='utf-8').write(s)
    print('OK', slug)
print('-- falhas:', len(fail))
