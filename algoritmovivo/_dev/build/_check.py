import json, re, io, sys, glob
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
files = glob.glob(r'F:\projetos_novos\sites\mavix\public\blog\*.html') + glob.glob(r'F:\projetos_novos\sites\mavix\public\solucoes\*.html')
new = ['mavix-como-funciona','o-que-e-omnichannel','como-escolher-chatbot-whatsapp','chatbot-whatsapp-api-oficial','quanto-custa-automatizar-whatsapp','pdv-cardapio-digital','cardapio-digital-lojas-veiculos','contratar-automacao-sem-cair-em-furada','reduzir-faltas-clinicas','automacao-para-imobiliarias','automacao-para-escolas','automacao-para-contabilidade','automacao-para-advocacia','atender-leads-olx-revendas','integracao-erp-sem-trocar-sistema','agente-de-ia-atendimento','voicebot-vs-ura','voicebot.html','telefonia-voip.html','integracao-erp.html','sistemas-clinicas.html']
ok=0; errs=[]; checked=0
for f in files:
    if not any(n in f for n in new): continue
    checked+=1
    h=open(f,encoding='utf-8').read()
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try: json.loads(m.group(1)); ok+=1
        except Exception as e: errs.append((f.split(chr(92))[-1],str(e)[:80]))
print('paginas checadas:',checked,'| jsonld ok:',ok,'| erros:',errs[:5])
h=open(r'F:\projetos_novos\sites\mavix\public\blog\mavix-como-funciona.html',encoding='utf-8').read()
print('title:',re.search(r'<title>(.*?)</title>',h).group(1))
print('canonical:',re.search(r'rel="canonical" href="([^"]+)"',h).group(1))
