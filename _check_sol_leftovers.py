# -*- coding: utf-8 -*-
import io, re, glob
PTW = re.compile(r'\b(você|equipe|atendimento|automação|dúvida|recepção|consulta|ligação|remarca|bloqueio|operação|pedidos|agendamento|confirma|prontuário|treinado|funciona)\b', re.I)
for f in glob.glob('algoritmovivo/public/*/solucoes/*.html'):
    h = io.open(f, encoding='utf-8').read()
    m = re.search(r'<article class="servico-prose">(.*?)</article>', h, re.S)
    if not m:
        print('NO-ARTICLE:', f); continue
    art = m.group(1)
    for mm in re.finditer(r'>([^<]{10,})<', art):
        t = mm.group(1).strip()
        if PTW.search(t):
            print(f, '->', t[:90])
    # scripts wademo
    for mm in re.finditer(r"txt: '([^']{10,})'", h):
        if PTW.search(mm.group(1)):
            print(f, 'JS->', mm.group(1)[:90])
print('DONE')
