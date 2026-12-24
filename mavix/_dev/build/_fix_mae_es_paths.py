# -*- coding: utf-8 -*-
# Corrige a mae ES: paths de root (assets/solucoes/ferramentas/privacidade/termos)
# estavam com 2 niveis (../../) quando precisam de 3 (../../../) a partir de /es/lp/whatsapp/.
import io, os

f = os.path.join(os.path.dirname(__file__), "..", "..", "public", "es", "lp", "whatsapp", "index.html")
h = io.open(f, encoding="utf-8").read()

for p in ['../../assets/', '../../solucoes/', '../../ferramentas/',
          '../../privacidade.html', '../../termos-uso.html']:
    h = h.replace(p, '../' + p)

# faixa de nichos: rotulo estava em PT
h = h.replace('aria-label="Segmentos atendidos"', 'aria-label="Sectores atendidos"')
h = h.replace('<b style="color:var(--ink)">Segmentos atendidos:</b>',
              '<b style="color:var(--ink)">Sectores atendidos:</b>')

io.open(f, "w", encoding="utf-8", newline="\n").write(h)
print("mae ES corrigida:", len(h))
