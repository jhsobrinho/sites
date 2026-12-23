import io, re, json

def patch_head(s, slug, domain, sitename, title, desc, og_title, date, crumb):
    s = re.sub(r'<title>.*?</title>', '<title>'+title+'</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*"', '<meta name="description" content="'+desc+'"', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*"', '<link rel="canonical" href="https://'+domain+'/blog/'+slug+'.html"', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*"', '<meta property="og:title" content="'+og_title+'"', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*"', '<meta property="og:description" content="'+desc+'"', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*"', '<meta property="og:url" content="https://'+domain+'/blog/'+slug+'.html"', s, count=1)
    s = re.sub(r'<meta property="og:image" content="[^"]*"', '<meta property="og:image" content="https://'+domain+'/assets/img/og-image.png"', s, count=1)
    graph = {"@context":"https://schema.org","@graph":[
        {"@type":"BlogPosting","@id":"https://"+domain+"/blog/"+slug+".html#article","headline":og_title,"description":desc,"datePublished":date,"dateModified":date,"inLanguage":"pt-BR","author":{"@id":"https://"+domain+"/#organization"},"publisher":{"@id":"https://"+domain+"/#organization"},"mainEntityOfPage":"https://"+domain+"/blog/"+slug+".html","image":"https://"+domain+"/assets/img/og-image.png"},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"In\u00edcio","item":"https://"+domain+"/"},{"@type":"ListItem","position":2,"name":"Blog","item":"https://"+domain+"/blog/"},{"@type":"ListItem","position":3,"name":crumb,"item":"https://"+domain+"/blog/"+slug+".html"}]}
    ]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">\n'+json.dumps(graph, ensure_ascii=False, indent=2)+'\n</script>', s, count=1, flags=re.S)
    return s

def patch_headblock(s, h1, crumb, date_txt, mins):
    s = re.sub(r'<span class="current">[^<]*</span>', '<span class="current">'+crumb+'</span>', s, count=1)
    s = re.sub(r'<h1>[^<]*</h1>', '<h1>'+h1+'</h1>', s, count=1)
    s = re.sub(r'(<div class="article-meta">\s*<span>)[^<]*(</span>\s*<span>)[^<]*(</span>)', r'\g<1>'+date_txt+r'\g<2>'+mins+r' min de leitura\g<3>', s, count=1)
    return s

TPL_ALGO = r'F:\projetos_novos\sites\algoritmovivo\public\blog\ia-para-autopecas.html'
TPL_MAVIX = r'F:\projetos_novos\sites\mavix\public\blog\alternativa-ao-megazap.html'
ta = io.open(TPL_ALGO, encoding='utf-8').read()
tm = io.open(TPL_MAVIX, encoding='utf-8').read()

def algo(slug,title,desc,og,h1,crumb,mins,body,cta_p,cta_btn,cta_href,related,faqs=None):
    s = patch_head(ta, slug, 'algoritmovivo.com.br','Algoritmo Vivo', title, desc, og, '2026-12-23', crumb)
    s = patch_headblock(s, h1, crumb, '23 de dezembro de 2026', mins)
    s = re.sub(r'<article class="container article-body">.*?</article>',
        '<article class="container article-body">\n'+body+'\n\n      <div style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">\n        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> \u2014 empresa especializada em automa\u00e7\u00f5es com IA e sistemas omnichannel, criadora do sistema Mavix. De S\u00e3o Lu\u00eds - MA, do Brasil para o mundo. Pare de perder clientes.</p>\n      </div>\n    </article>', s, count=1, flags=re.S)
    s = re.sub(r'<div class="servico-cta">.*?</div>', '<div class="servico-cta">\n          <p>'+cta_p+'</p>\n          <a href="'+cta_href+'" class="btn btn--primary btn--lg">'+cta_btn+'</a>\n        </div>', s, count=1, flags=re.S)
    s = re.sub(r'<div class="related">.*?</div>', '<div class="related">\n'+related+'\n        </div>', s, count=1, flags=re.S)
    io.open(r'F:\projetos_novos\sites\algoritmovivo\public\blog\\'+slug+'.html','w',encoding='utf-8',newline='').write(s)
    print('algo', slug)

def mavix(slug,title,desc,og,h1,crumb,mins,body):
    s = patch_head(tm, slug, 'mavix-ai.com.br','Mavi', title, desc, og, '2026-12-23', crumb)
    s = patch_headblock(s, h1, crumb, '23 de dezembro de 2026', mins)
    s = re.sub(r'<div class="servico-prose">.*?</div>', '<div class="servico-prose">\n'+body+'\n          </div>', s, count=1, flags=re.S)
    io.open(r'F:\projetos_novos\sites\mavix\public\blog\\'+slug+'.html','w',encoding='utf-8',newline='').write(s)
    print('mavix', slug)

body_a1 = '''
      <p>O cliente encosta o carro, fotografa a peça quebrada e manda no WhatsApp da autopeças: "tem essa aí?". Hoje, alguém precisa parar o que está fazendo, reconhecer a peça, consultar o catálogo e responder — enquanto outros quatro clientes esperam. Com a IA, essa conversa roda sozinha: <strong>a foto vira peça identificada, a peça vira orçamento, o orçamento vira venda</strong>.</p>

      <h2>1. A foto vira identificação de peça</h2>
      <p>O cliente envia a imagem da peça — bomba d'água, sensor, pastilha. A IA cruza a imagem com o <strong>catálogo da loja</strong>: nome, código, fabricante e aplicações. Não reconhece com segurança? Ela faz a pergunta certa de volta: "É pro lado esquerdo ou direito?" ou "qual o ano do carro?" — como um balcão experiente faria.</p>

      <h2>2. Modelo do carro vira fitment certo</h2>
      <p>"Serve no Onix 2019?" — a pergunta que mais erra no balcão. A IA levanta <strong>marca, modelo, ano e motorização</strong> e confere se a peça se aplica àquele veículo. Quando a original não serve, sugere a equivalente ou a linha paralela que você também vende.</p>
      <ul>
        <li><b>Aplicação:</b> em quais veículos a peça se encaixa</li>
        <li><b>Equivalentes:</b> original, segunda linha e paralela com diferença de preço</li>
        <li><b>Kit relacionado:</b> junta, parafuso, correia do mesmo sistema — venda casada sem esforço</li>
      </ul>

      <h2>3. Consulta de catálogo sem abrir sistema</h2>
      <p>Disponibilidade, preço e prazo de encomenda respondidos na conversa, com base no estoque real via <a href="../solucoes/integracao-erp.html">integração com o ERP</a>. Peça em falta? A IA já oferece a encomenda com prazo verdadeiro — ou captura o contato pra avisar quando chegar.</p>

      <h2>4. Entrega ou retirada, decidido na conversa</h2>
      <p>Pedido fechado, a IA resolve o último metro: confirma endereço, informa taxa de entrega por região, agenda motoboy ou marca a retirada no balcão. O cliente sai da conversa com <strong>peça, preço e logística acertados</strong> — e o vendedor só vê o resumo pronto.</p>

      <h2>O que muda na operação</h2>
      <ul>
        <li><b>Vendedor entra no fim:</b> lead chega com foto, carro e peça identificados</li>
        <li><b>Menos erro de aplicação:</b> o fitment sai do catálogo, não da memória</li>
        <li><b>Balcão digital 24h:</b> cliente que fotografa à noite já tem resposta — e não liga pro concorrente de manhã</li>
      </ul>
      <p><a href="../index.html#contato">Quer ver identificando peça ao vivo?</a></p>
'''
algo('vender-pecas-no-whatsapp-com-ia',
     'Vender peças no WhatsApp: a IA identifica a peça por foto e fecha a venda — Blog Algoritmo Vivo',
     'Cliente manda foto da peça no WhatsApp e a IA identifica no catálogo, confirma o veículo certo, passa preço e resolve a entrega. O novo balcão digital da autopeças.',
     'Vender peças no WhatsApp: da foto da peça à entrega, tudo com IA',
     'Vender peças no WhatsApp: da foto da peça à entrega',
     'Vender peças com IA', '6', body_a1,
     'Peça identificada por foto, <b>venda fechada na conversa</b>.',
     'Automatizar minha autopeças', '../lp/whatsapp/',
     '''<a class="related__link" href="ia-para-autopecas.html"><b>IA para autopeças</b><small>O atendimento completo</small></a>
          <a class="related__link" href="integracao-erp-sem-trocar-sistema.html"><b>Integração ERP</b><small>Catálogo conectado</small></a>
          <a class="related__link" href="../solucoes/whatsapp-chatbot.html"><b>WhatsApp oficial</b><small>Canal do cliente</small></a>''')

body_m1 = '''
          <p>Seu cliente para o carro, tira uma foto da peça e manda no WhatsApp: "essa aqui quebrou, tem?". Na maioria das autopeças, essa conversa espera alguém livre pra responder — e muita venda morre na espera. A Mavi muda isso: <strong>recebe a foto, identifica a peça, confere o veículo e empurra até a entrega</strong> — sem ninguém tocar no teclado.</p>
          <h2>De uma foto, uma peça identificada</h2>
          <p>A imagem do cliente é cruzada com o seu catálogo: código, fabricante, nome técnico. Se a foto não basta, a Mavi pergunta o que falta — lado, posição, ano — igual um balcão bom faz, só que em segundos.</p>
          <h2>"Serve no meu carro?" — a pergunta resolvida</h2>
          <p>O erro mais caro da autopeças é vender peça errada. A Mavi coleta <strong>marca, modelo, ano e motor</strong> e valida a aplicação antes de oferecer. Não serve a original? Sugere a equivalente que você tem em prateleira — e ainda empurra o kit relacionado (junta, correia, parafuso) sem parecer venda forçada.</p>
          <h2>Catálogo e entrega dentro da conversa</h2>
          <ul>
            <li><strong>Disponibilidade real:</strong> consulta o estoque na hora, sem "deixa eu ver no sistema"</li>
            <li><strong>Encomenda honesta:</strong> sem a peça, informa prazo real de chegada</li>
            <li><strong>Logística fechada:</strong> entrega com taxa por região ou retirada agendada — o cliente decide ali mesmo</li>
          </ul>
          <h2>Resultado pra sua autopeças</h2>
          <p>O vendedor recebe um resumo pronto: foto + carro + peça + endereço. Menos devolução por fitment errado, menos cliente perdido pra espera, e o WhatsApp finalmente vendendo de verdade — inclusive à noite e domingo.</p>
          <p><a href="../lp/whatsapp/">Quer ver a Mavi identificando uma peça agora? Chama no WhatsApp.</a></p>
'''
mavix('vender-pecas-no-whatsapp-com-ia',
     'Vender peças no WhatsApp: a IA identifica a peça por foto e fecha a venda — Blog Mavi',
     'A Mavi recebe a foto da peça, identifica no seu catálogo, confirma a aplicação no veículo do cliente e resolve entrega ou retirada — tudo dentro do WhatsApp.',
     'Vender peças no WhatsApp: da foto da peça à entrega, tudo com IA',
     'Vender peças no WhatsApp: da foto da peça à entrega',
     'Vender peças com IA', '5', body_m1)

body_a2 = '''
      <p>Honorário atrasado é o calo de todo escritório de contabilidade: o cliente usa o serviço o mês inteiro, mas "esquece" de pagar — e cobrar pessoalmente é chato, toma tempo e desgasta a relação. A régua de cobrança automática resolve: <strong>a IA avisa o vencimento, manda o boleto no WhatsApp e cobra no tom certo</strong> — sem você ter que fingir que não viu o atraso.</p>

      <h2>A régua que roda sozinha</h2>
      <ul>
        <li><b>D-3:</b> lembrete amigável — "seu honorário de dezembro vence dia 20"</li>
        <li><b>D0:</b> boleto entregue — link de pagamento direto na conversa, sem o cliente caçar no e-mail</li>
        <li><b>D+3:</b> cobrança firme mas educada — segunda via + pergunta de previsão</li>
        <li><b>D+7:</b> tom final — condição de renegociação ou aviso de encerramento, conforme sua regra</li>
      </ul>
      <p>Cada mensagem sai <strong>no seu nome e no seu tom</strong> — formal, próximo ou sóbrio, você escolhe uma vez e a IA mantém.</p>

      <h2>Boleto dentro do WhatsApp, não perdido no e-mail</h2>
      <p>O e-mail com boleto morre na caixa de entrada. O WhatsApp é onde o cliente PJ responde em minutos. A IA envia o link ou código de barras direto na conversa — e quando o cliente paga, o status muda sozinho. Integrado ao seu sistema de gestão via <a href="../solucoes/integracao-erp.html">integração</a>, ninguém digita nada duas vezes.</p>

      <h2>O painel: quem pagou, quem deve, quem prometeu</h2>
      <p>Você abre o CRM e vê a carteira inteira: honorário pago, em aberto, promessa pra sexta, 30 dias de atraso. A IA ainda registra o que o cliente disse — "saiu hoje" vira anotação no card, não promessa no ar.</p>

      <h2>Bônus: cobrança como serviço pros seus clientes</h2>
      <p>A mesma régua que cobra seus honorários pode <strong>cobra os clientes das empresas que você atende</strong> — vira um serviço a mais no seu portfólio: "a gente cuida da sua régua de recebíveis". Receita recorrente nova sem contratar ninguém.</p>

      <h2>O que muda na prática</h2>
      <ul>
        <li><b>Inadimplência cai</b> porque a cobrança acontece sempre — não só quando alguém lembra</li>
        <li><b>Relação preservada</b> — quem cobra é "o sistema", não você</li>
        <li><b>Zero esforço operacional</b> — a régua roda todo mês, todo cliente</li>
      </ul>
      <p><a href="../index.html#contato">Vamos montar a régua do seu escritório?</a></p>
'''
algo('cobranca-automatica-para-contadores',
     'Cobrança automática para contadores: aviso, boleto no WhatsApp e régua sem constrangimento — Blog Algoritmo Vivo',
     'Escritório de contabilidade com honorários atrasados? A IA avisa o vencimento, envia o boleto no WhatsApp e cobra no tom certo — e você acompanha tudo no painel.',
     'Cobrança automática para contadores: honorários em dia sem desgaste',
     'Cobrança automática para contadores: honorários em dia, sem desgaste',
     'Cobrança para contadores', '5', body_a2,
     'Honorários em dia, <b>relação preservada</b>.',
     'Automatizar minha cobrança', '../lp/whatsapp/',
     '''<a class="related__link" href="automacao-para-contabilidade.html"><b>Automação p/ contabilidade</b><small>O escritório completo</small></a>
          <a class="related__link" href="../ferramentas/gerador-de-mensagem-de-cobranca/"><b>Gerador de cobrança</b><small>Textos prontos grátis</small></a>
          <a class="related__link" href="../ferramentas/calculadora-de-inadimplencia/"><b>Calc. de inadimplência</b><small>Quanto você perde</small></a>''')

body_m2 = '''
          <p>Cobrar honorário é a parte mais desconfortável da contabilidade: o cliente responde rápido pra tirar dúvida fiscal, mas some quando o boleto vence. A Mavi assume essa conversa — <strong>avisa antes, entrega o boleto no WhatsApp e cobra depois</strong>, sempre no tom que você definiu uma única vez.</p>
          <h2>A régua completa, sem você tocar</h2>
          <ul>
            <li><strong>3 dias antes:</strong> lembrete leve do vencimento</li>
            <li><strong>No dia:</strong> boleto e link de pagamento direto na conversa</li>
            <li><strong>3 dias depois:</strong> segunda via + pergunta de previsão</li>
            <li><strong>Uma semana:</strong> última via — renegociação ou encerramento, pela sua regra</li>
          </ul>
          <h2>Por que WhatsApp e não e-mail</h2>
          <p>O boleto que o e-mail esconde, o WhatsApp mostra — o cliente PJ vive nele. E o status atualiza sozinho: pagou, a IA agradece; não pagou, segue a régua. Tudo registrado no <a href="../solucoes/crm-embarcado.html">CRM</a>: quem pagou, quem deve, quem prometeu.</p>
          <h2>Escala inesperada: cobrar em nome dos seus clientes</h2>
          <p>Você pode oferecer a mesma régua como serviço às empresas que atende — "a gente cuida da sua cobrança de clientes". Uma receita recorrente nova usando a infra que já roda pro seu próprio escritório.</p>
          <h2>O que você ganha</h2>
          <p>Inadimplência menor (a cobrança sempre acontece), relação intacta (quem "cobre" é a IA, não você) e zero hora de trabalho operacional por mês.</p>
          <p><a href="../lp/whatsapp/">Quer ver a régua rodando? Chama a Mavi no WhatsApp.</a></p>
'''
mavix('cobranca-automatica-para-contadores',
     'Cobrança automática para contadores: aviso, boleto no WhatsApp e régua sem constrangimento — Blog Mavi',
     'A Mavi avisa o vencimento, envia o boleto no WhatsApp e cobra no tom certo — e o painel mostra quem pagou, quem deve e quem prometeu pagar.',
     'Cobrança automática para contadores: honorários em dia sem desgaste',
     'Cobrança automática para contadores: honorários em dia, sem desgaste',
     'Cobrança para contadores', '4', body_m2)

body_a3 = '''
      <p>O lead imobiliário nasce frio: viu um anúncio às 23h, perguntou "quanto é?" e sumiu. A corretora que responde de manhã já perdeu — outro corretor (ou outra imobiliária) respondeu antes. A automação de marketing fecha esse ciclo: <strong>resposta imediata, nutrição por perfil de busca, reativação de lead morto e visita agendada</strong> — tudo sem corretor segurando o telefone.</p>

      <h2>1. Lead do portal respondido em segundos</h2>
      <p>Vivareal, OLX, Instagram, site próprio — toda origem cai no mesmo funil. A IA responde na hora com as informações do imóvel (fotos, valor, condomínio) e já <strong>qualifica</strong>: faixa de preço, financiamento ou à vista, bairro preferido, urgência. O corretor recebe o lead quente e resumido, não a notificação crua do portal.</p>

      <h2>2. Nutrição por perfil de busca</h2>
      <p>O lead que busca "3 quartos com suíte até R$ 600 mil" recebe — automaticamente — os lançamentos que batem no perfil dele. Não é disparo em massa: é <strong>curadoria automática</strong>. Quando entra um imóvel novo compatível, ele chega no WhatsApp do lead antes do corretor lembrar que aquele cliente existia.</p>

      <h2>3. Reativação de lead morto</h2>
      <p>Sua base tem centenas de leads que perguntaram e esfriaram. A régua de reativação reengaja com gatilho real: baixa de preço no imóvel que ele visitou, lançamento no bairro que ele pediu, ou simplesmente "ainda procurando?". Uma parte volta — e lead reativado custa zero de mídia.</p>

      <h2>4. Visita agendada sozinha</h2>
      <p>Lead qualificado quer visitar? A IA oferece os horários livres da agenda do corretor, confirma no dia e remarca se o cliente pedir. O corretor entra <strong>só na visita</strong> — que é onde a venda realmente acontece.</p>

      <h2>O funil completo</h2>
      <ul>
        <li><b>Captação:</b> todo lead respondido, qualquer canal, qualquer hora</li>
        <li><b>Nutrição:</b> imóveis certos chegam sozinhos ao perfil certo</li>
        <li><b>Reativação:</b> base fria vira pipeline sem custo de anúncio</li>
        <li><b>Agendamento:</b> visita marcada sem troca de mensagens</li>
      </ul>
      <p><a href="../index.html#contato">Quer ver a automação imobiliária na sua operação?</a></p>
'''
algo('automacao-de-marketing-imobiliario',
     'Automação de marketing imobiliário: do lead do portal à visita agendada — Blog Algoritmo Vivo',
     'Resposta imediata, nutrição por perfil de busca, reativação de lead frio e visita agendada: o funil imobiliário completo rodando com IA, sem corretor no telefone.',
     'Automação de marketing imobiliário: do anúncio à visita, tudo automático',
     'Automação de marketing imobiliário: do anúncio à visita',
     'Marketing imobiliário', '5', body_a3,
     'Lead respondido, <b>visita agendada</b>.',
     'Automatizar minha imobiliária', '../lp/whatsapp/',
     '''<a class="related__link" href="automacao-para-imobiliarias.html"><b>Automação p/ imobiliárias</b><small>O atendimento completo</small></a>
          <a class="related__link" href="../solucoes/crm-embarcado.html"><b>CRM embarcado</b><small>Funil de imóveis</small></a>
          <a class="related__link" href="como-atender-leads-de-imoveis-mais-rapido.html"><b>Resposta rápida</b><small>O problema central</small></a>''')

body_m3 = '''
          <p>Lead imobiliário tem prazo de validade curto: perguntou "quanto?" às 23h e às 8h já tá falando com outra imobiliária. A Mavi trabalha como sua equipe de marketing que nunca dorme — <strong>responde, nutre com imóveis certos, reativa leads frios e agenda a visita</strong>.</p>
          <h2>Portal, Instagram, site — um funil só</h2>
          <p>Todo lead, de qualquer origem, recebe resposta em segundos com fotos, valor e detalhes do imóvel — e já sai qualificado: faixa de preço, forma de pagamento, bairro, urgência. O corretor vê o resumo, não a notificação crua do Vivareal.</p>
          <h2>Imóveis certos chegando ao lead certo</h2>
          <p>A Mavi guarda o perfil de cada um — "3 quartos com suíte até R$ 600 mil" — e dispara automaticamente quando entra um imóvel que bate. É curadoria, não spam: a taxa de resposta é alta porque o conteúdo é relevante praquela pessoa específica.</p>
          <h2>Reativando a base morta</h2>
          <p>Centenas de leads esquecidos na sua base recebem gatilhos reais de retorno: queda de preço no imóvel visitado, lançamento no bairro pedido. Lead reativado = lead de graça, sem real de mídia.</p>
          <h2>A visita se agenda sozinha</h2>
          <p>A Mavi oferece os horários do corretor, confirma no dia e remarca se precisar. O corretor aparece só na visita — que é onde ele ganha dinheiro.</p>
          <p><a href="../lp/whatsapp/">Quer ver o funil imobiliário rodando? Chama a Mavi no WhatsApp.</a></p>
'''
mavix('automacao-de-marketing-imobiliario',
     'Automação de marketing imobiliário: do lead do portal à visita agendada — Blog Mavi',
     'A Mavi responde leads de portais em segundos, nutre com imóveis certos pro perfil, reativa a base fria e agenda visitas — marketing imobiliário completo e automático.',
     'Automação de marketing imobiliário: do anúncio à visita, tudo automático',
     'Automação de marketing imobiliário: do anúncio à visita',
     'Marketing imobiliário', '4', body_m3)
