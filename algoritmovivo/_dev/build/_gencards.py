import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
src = open('gen_mavix_port.py', encoding='utf-8').read()
exec(src.split('if __name__')[0])
cards = []
for p in POSTS:
    cards.append(
        '          <a class="post-card" href="{slug}.html">\n'
        '            <span class="post-card__tag">{tag}</span>\n'
        '            <h2>{title}</h2>\n'
        '            <p>{desc}</p>\n'
        '            <span class="post-card__meta">22 de dezembro de 2026 · {read} min de leitura</span>\n'
        '          </a>'.format(**p)
    )
open('_cards.txt','w',encoding='utf-8').write('\n'.join(cards))
print('cards ok:', len(cards))
