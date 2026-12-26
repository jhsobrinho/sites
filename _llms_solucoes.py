# -*- coding: utf-8 -*-
# llms.txt: +6 links solucoes por locale. llms-full.txt: +30 secoes.
import io, re, sys, os
sys.path.insert(0, 'algoritmovivo/_dev/build')
from algo_i18n_p_solucoes import S_META

PUB = 'algoritmovivo/public'
SITE = 'https://algoritmovivo.com.br'
SLUGS = ['whatsapp-chatbot', 'agentes-de-ia', 'integracao-erp',
         'sistemas-clinicas', 'telefonia-voip', 'voicebot']
LOCS = [('en', 'English'), ('es', 'Español'), ('it', 'Italiano'),
        ('pt', 'Português (PT)'), ('fr', 'Français')]
LABEL = {'en': 'Solutions:', 'es': 'Soluciones:', 'it': 'Soluzioni:',
         'pt': 'Soluções:', 'fr': 'Solutions :'}

# ---- llms.txt ----
f = os.path.join(PUB, 'llms.txt')
h = io.open(f, encoding='utf-8').read()
for loc, name in LOCS:
    if '/%s/solucoes/' % loc in h:
        continue
    lines = [LABEL[loc]]
    for s in SLUGS:
        t = S_META[s]['title'][loc]
        t = re.sub(r'\s*[—|]\s*Algoritmo Vivo\s*$', '', t)
        d = S_META[s]['desc'][loc]
        lines.append('- [%s](%s/%s/solucoes/%s.html): %s' % (t, SITE, loc, s, d))
    marker = '\n### %s\n' % name
    assert marker in h, name
    h = h.replace(marker, '\n\n' + '\n'.join(lines) + marker, 1)
io.open(f, 'w', encoding='utf-8').write(h)
print('llms.txt ok')

# ---- llms-full.txt ----
f = os.path.join(PUB, 'llms-full.txt')
full = io.open(f, encoding='utf-8').read()
def strip_tags(x):
    x = re.sub(r'<script[^>]*>.*?</script>', '', x, flags=re.S)
    x = re.sub(r'<style[^>]*>.*?</style>', '', x, flags=re.S)
    x = re.sub(r'<[^>]+>', '\n', x)
    import html as hm
    x = hm.unescape(x)
    x = re.sub(r'\n\s*\n+', '\n\n', x)
    return x.strip()

blocks = []
for loc, name in LOCS:
    for s in SLUGS:
        url = '%s/%s/solucoes/%s.html' % (SITE, loc, s)
        if url in full:
            continue
        p = os.path.join(PUB, loc, 'solucoes', s + '.html')
        hp = io.open(p, encoding='utf-8').read()
        title = re.search(r'<title>([^<]+)</title>', hp).group(1)
        art = re.search(r'<article class="servico-prose">(.*?)</article>', hp, re.S)
        body = strip_tags(art.group(1)) if art else strip_tags(hp)
        h1 = re.search(r'<h1>([^<]+)</h1>', hp)
        blocks.append('---\n\n## %s\nSource: %s\n\n# %s\n\n%s\n'
                      % (title, url, h1.group(1) if h1 else title, body))
if blocks:
    if not full.endswith('\n'):
        full += '\n'
    full += '\n' + '\n'.join(blocks)
    io.open(f, 'w', encoding='utf-8').write(full)
print('llms-full: +%d secoes' % len(blocks))
