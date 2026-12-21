import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for f in [r'F:\projetos_novos\sites\mavix\public\en\index.html',
          r'F:\projetos_novos\sites\mavix\public\en\blog\multiple-agents-whatsapp.html',
          r'F:\projetos_novos\sites\mavix\public\es\lp\whatsapp\index.html',
          r'F:\projetos_novos\sites\mavix\public\en\blog\index.html']:
    h = open(f,encoding='utf-8').read()
    h2 = re.sub(r'<script[^>]*>.*?</script>','',h,flags=re.S)
    texts = [t.strip() for t in re.findall(r'>([^<>{]+)<', h2) if t.strip()]
    pt_left = [t for t in texts if re.search(r'\b(atendimento|mensagem|cliente|empresa|você|nossa|nosso|equipe|resposta|leads|gratuit|dias|horas|seu |sua |para o|para a|conversas|disponibilidade|avaliação|depoimento|dúvida|pergunta|enviar|aceitar|recusar|soluções|contato|quem somos|como funciona|institucional|ferramentas|privacidade|calculadora|fatura|acesso|início|leitura|demonstração|diagnóstico|simulação|piloto|lançamento|agende|agendamento|treinamos|conectamos|transfer|follow-up de|vendedor|copilot faz|não dorme)\b', t, re.I) and not re.search(r'whatsapp|mavix|algoritmo|voip|pabx|copilot|live|olx|meta', t, re.I)]
    print('=====', f.split(chr(92))[-3:], '| strings PT pendentes:', len(pt_left))
    for t in pt_left[:15]: print('   ', t[:90])
