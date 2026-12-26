# -*- coding: utf-8 -*-
# Upgrade nav das 6 solucoes pt-BR -> menu completo (mesmo do blog pos-fix)
import io, re
NAV = '''<ul class="nav__list">
          <li><a href="../#o-que-fazemos" class="nav__link">O que fazemos</a></li>
          <li><a href="../#mavix" class="nav__link">Mavix</a></li>
          <li><a href="/live/" class="nav__link nav__link--live">Mavix Live<span class="nav__new">Novo</span></a></li>
          <li><a href="../#solucoes" class="nav__link">Soluções</a></li>
          <li><a href="../#integracoes" class="nav__link">Integrações</a></li>
          <li><a href="/blog/" class="nav__link">Blog</a></li>
          <li><a href="../#faq" class="nav__link">Dúvidas</a></li>
          <li><a href="../#contato" class="nav__link">Contato</a></li>
        </ul>'''
for s in ['whatsapp-chatbot','agentes-de-ia','integracao-erp','sistemas-clinicas','telefonia-voip','voicebot']:
    f = 'algoritmovivo/public/solucoes/%s.html' % s
    h = io.open(f, encoding='utf-8').read()
    h2 = re.sub(r'<ul class="nav__list">.*?</ul>', NAV, h, count=1, flags=re.S)
    assert h2 != h, s
    io.open(f, 'w', encoding='utf-8').write(h2)
    print('nav->full:', s)
