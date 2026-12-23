import io

feed_items = {
 'algoritmovivo': [
   ('Vender peças no WhatsApp: da foto da peça à entrega','vender-pecas-no-whatsapp-com-ia','Cliente manda foto da peça e a IA identifica no catálogo, confirma o veículo certo e resolve a entrega.'),
   ('Cobrança automática para contadores: honorários em dia, sem desgaste','cobranca-automatica-para-contadores','A IA avisa o vencimento, envia o boleto no WhatsApp e cobra no tom certo — e a régua ainda vira serviço pros seus clientes.'),
   ('Automação de marketing imobiliário: do anúncio à visita','automacao-de-marketing-imobiliario','Resposta imediata ao lead do portal, nutrição por perfil de busca, reativação da base fria e visita agendada sozinha.'),
 ],
 'mavix': [
   ('Vender peças no WhatsApp: da foto da peça à entrega','vender-pecas-no-whatsapp-com-ia','A Mavi recebe a foto, identifica a peça no catálogo, confirma a aplicação no veículo e fecha entrega ou retirada.'),
   ('Cobrança automática para contadores: honorários em dia, sem desgaste','cobranca-automatica-para-contadores','Aviso de vencimento, boleto no WhatsApp e régua de cobrança no seu tom — honorários em dia sem constranger o cliente.'),
   ('Automação de marketing imobiliário: do anúncio à visita','automacao-de-marketing-imobiliario','Lead de portal respondido em segundos, imóveis certos chegando ao perfil certo e visita agendada sem corretor no telefone.'),
 ],
}

for name, domain in [('algoritmovivo','algoritmovivo.com.br'), ('mavix','mavix-ai.com.br')]:
    p = r'F:\projetos_novos\sites\\' + name + r'\public\blog\feed.xml'
    s = io.open(p, encoding='utf-8').read()
    items = ''
    for title, sl, desc in feed_items[name]:
        items += ('    <item>\n      <title>'+title+'</title>\n'
                  '      <link>https://'+domain+'/blog/'+sl+'.html</link>\n'
                  '      <guid>https://'+domain+'/blog/'+sl+'.html</guid>\n'
                  '      <pubDate>Tue, 23 Dec 2026 10:00:00 -0300</pubDate>\n'
                  '      <description>'+desc+'</description>\n    </item>\n')
    s = s.replace('    <item>', items + '    <item>', 1)
    io.open(p,'w',encoding='utf-8',newline='').write(s)
    print(name, 'items inserted')
