import io, re
SITES = r'F:\projetos_novos\sites'
fixes = {
 r'algoritmovivo\public\blog\agente-de-ia-atendimento.html': 'O que é um agente de IA | Algoritmo Vivo',
 r'algoritmovivo\public\blog\como-escolher-chatbot-whatsapp.html': 'Como escolher chatbot para WhatsApp | Algoritmo Vivo',
 r'algoritmovivo\public\blog\disparo-em-massa-whatsapp.html': 'Disparo em massa no WhatsApp sem risco | Algoritmo Vivo',
 r'algoritmovivo\public\blog\quanto-custa-automatizar-whatsapp.html': 'Quanto custa automatizar o WhatsApp | Algoritmo Vivo',
 r'algoritmovivo\public\blog\reduzir-faltas-clinicas.html': 'Como clínicas reduzem faltas | Algoritmo Vivo',
 r'algoritmovivo\public\es\blog\envios-masivos-whatsapp.html': 'Envíos masivos en WhatsApp sin riesgo | Algoritmo Vivo',
 r'algoritmovivo\public\ferramentas\gerador-de-mensagem-de-cobranca\index.html': 'Gerador de mensagem de cobrança | Algoritmo Vivo',
 r'algoritmovivo\public\ferramentas\gerador-de-mensagem-de-confirmacao\index.html': 'Gerador de mensagem de confirmação | Algoritmo Vivo',
 r'algoritmovivo\public\pt\blog\envios-em-massa-whatsapp.html': 'Envios em massa no WhatsApp sem risco | Algoritmo Vivo',
 r'algoritmovivo\public\solucoes\integracao-erp.html': 'Integração com Qualquer ERP | Algoritmo Vivo',
 r'algoritmovivo\public\solucoes\sistemas-clinicas.html': 'Automação e Integração para Clínicas | Algoritmo Vivo',
 r'algoritmovivo\public\solucoes\voicebot.html': 'Voicebot com Voz Humanizada | Algoritmo Vivo',
 r'mavix\public\termos-uso.html': 'Termos Gerais de Uso | Mavi',
 r'mavix\public\blog\pdv-cardapio-digital.html': 'Cardápio digital e PDV pra loja | Mavi',
}
for rel, nt in fixes.items():
    fp = SITES + '\\' + rel
    s = io.open(fp, encoding='utf-8').read()
    s = re.sub(r'<title>.*?</title>', '<title>'+nt+'</title>', s, count=1, flags=re.S)
    io.open(fp,'w',encoding='utf-8',newline='').write(s)
    print(nt)
