# -*- coding: utf-8 -*-
import io, json, os, sys
sys.path.insert(0, r'F:\projetos_novos\sites')
from _faqdata_algo import FAQS as FAQS_ALGO
from _faqdata_mavix import FAQS as FAQS_MAVIX

SITES = {
    'algo': dict(dir=r'F:\projetos_novos\sites\algoritmovivo\public\blog',
                 anchor='    </article>', label='Perguntas frequentes', faqs=FAQS_ALGO),
    'mavix': dict(dir=r'F:\projetos_novos\sites\mavix\public\blog',
                  anchor='\n\n          </div>\n      </div>\n    </section>',
                  label='Perguntas frequentes', faqs=FAQS_MAVIX),
}

def faq_html(label, faqs):
    items = ''.join(
        f'      <details class="faq__item">\n        <summary>{q}</summary>\n        <p>{a}</p>\n      </details>\n'
        for q, a in faqs)
    return f'      <h2>{label}</h2>\n      <div class="faq">\n{items}      </div>\n'

def faq_ld(faqs):
    g = {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return '\n<script type="application/ld+json">\n' + json.dumps(g, ensure_ascii=False, indent=2) + '\n</script>'

fail = []
for site, cfg in SITES.items():
    for slug, faqs in cfg['faqs'].items():
        p = os.path.join(cfg['dir'], slug)
        try:
            s = io.open(p, encoding='utf-8').read()
            assert 'faq__item' not in s, 'ja tem faq'
            a = cfg['anchor']
            assert s.count(a) == 1, f'anchor x{s.count(a)}'
            block = faq_html(cfg['label'], faqs)
            if site == 'algo':
                s = s.replace(a, block + a)
            else:
                s = s.replace(a, '\n' + block + a.lstrip('\n'))
            s = s.replace('</body>', faq_ld(faqs) + '\n</body>')
            io.open(p, 'w', encoding='utf-8').write(s)
            print('OK', site, slug)
        except Exception as e:
            fail.append((site, slug, str(e)))
            print('FALHOU', site, slug, e)
print('\n-- falhas:', len(fail))
for f in fail: print(' ', f)
