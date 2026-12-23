import io

def card(href, tag, h2, p, meta):
    return '''          <a class="post-card" href="'''+href+'''">
            <span class="post-card__tag">'''+tag+'''</span>
            <h2>'''+h2+'''</h2>
            <p>'''+p+'''</p>
            <span class="post-card__meta">'''+meta+'''</span>
          </a>\n'''

d = '23 de dezembro de 2026'

algo_cards = (
  card('vender-pecas-no-whatsapp-com-ia.html','Vendas',
    'Vender peças no WhatsApp: da foto da peça à entrega',
    'Cliente manda foto da peça e a IA identifica no catálogo, confirma o veículo certo e resolve a entrega — o balcão digital 24h.',
    d+' · 6 min de leitura') +
  card('cobranca-automatica-para-contadores.html','Cobrança',
    'Cobrança automática para contadores: honorários em dia, sem desgaste',
    'A IA avisa o vencimento, envia o boleto no WhatsApp e cobra no tom certo — e a régua ainda vira serviço pros seus clientes.',
    d+' · 5 min de leitura') +
  card('automacao-de-marketing-imobiliario.html','Imobiliário',
    'Automação de marketing imobiliário: do anúncio à visita',
    'Resposta imediata ao lead do portal, nutrição por perfil de busca, reativação da base fria e visita agendada sozinha.',
    d+' · 5 min de leitura')
)

mavix_cards = (
  card('vender-pecas-no-whatsapp-com-ia.html','Vendas',
    'Vender peças no WhatsApp: da foto da peça à entrega',
    'A Mavi recebe a foto, identifica a peça no catálogo, confirma a aplicação no veículo e fecha entrega ou retirada.',
    d+' · 5 min de leitura') +
  card('cobranca-automatica-para-contadores.html','Cobrança',
    'Cobrança automática para contadores: honorários em dia, sem desgaste',
    'Aviso de vencimento, boleto no WhatsApp e régua de cobrança no seu tom — honorários em dia sem constranger o cliente.',
    d+' · 4 min de leitura') +
  card('automacao-de-marketing-imobiliario.html','Imobiliário',
    'Automação de marketing imobiliário: do anúncio à visita',
    'Lead de portal respondido em segundos, imóveis certos chegando ao perfil certo e visita agendada sem corretor no telefone.',
    d+' · 4 min de leitura')
)

for name, cards in [('algoritmovivo', algo_cards), ('mavix', mavix_cards)]:
    p = r'F:\projetos_novos\sites\\' + name + r'\public\blog\index.html'
    s = io.open(p, encoding='utf-8').read()
    s = s.replace('<div class="blog-grid">\n', '<div class="blog-grid">\n' + cards, 1)
    io.open(p,'w',encoding='utf-8',newline='').write(s)
    print(name, 'cards ok')
