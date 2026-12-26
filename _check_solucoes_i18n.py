# -*- coding: utf-8 -*-
import re, io, glob, json, html as hm
LOCS = ["en","es","it","pt","fr"]
SLUGS = ["whatsapp-chatbot","agentes-de-ia","integracao-erp","sistemas-clinicas","telefonia-voip","voicebot"]
PT_WORDS = re.compile(r'\b(atendimento|automação|sua empresa|você|equipe|dúvidas|contato|soluções|recepção|confirmação|remarcação|bloqueio|ligação|operadores|encontre|consulta|paciente|clínica|prontuário|estoque|notas fiscais|fornecedor|avisei|horários)\b', re.I)
for loc in LOCS:
    for slug in SLUGS:
        f = 'algoritmovivo/public/%s/solucoes/%s.html' % (loc, slug)
        h = io.open(f, encoding='utf-8').read()
        probs = []
        if '<html lang="pt-BR"' in h: probs.append('lang pt-BR')
        can = re.search(r'rel="canonical" href="([^"]+)"', h)
        exp = 'https://algoritmovivo.com.br/%s/solucoes/%s.html' % (loc, slug)
        if not can or can.group(1) != exp: probs.append('canonical: %s' % (can.group(1) if can else 'NONE'))
        hl = re.findall(r'hreflang="([^"]+)"', h)
        if len(hl) != 7: probs.append('hreflang=%d' % len(hl))
        if '"inLanguage": "pt-BR"' in h: probs.append('inLanguage pt-BR')
        for m in re.finditer(r'<(h1|h2|p|li|b|small|a|span|strong)[^>]*>([^<]{8,})<', h):
            t = m.group(2).strip()
            if PT_WORDS.search(t): probs.append('PT:' + t[:70]); break
        # links quebrando pra pt-BR solucoes
        for m in re.finditer(r'href="(\.\./)+solucoes/([^"]+)"', h): probs.append('ptBR solucoes link: ' + m.group(0))
        # title
        ti = re.search(r'<title>([^<]+)</title>', h)
        if ti and len(ti.group(1)) > 70: probs.append('title %dc' % len(ti.group(1)))
        if probs:
            print('%s/%s:' % (loc, slug))
            for p in probs[:6]: print('   -', p)
print('CHECK DONE')
