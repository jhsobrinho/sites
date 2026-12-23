import io
p = r'F:\projetos_novos\sites\algoritmovivo\public\blog\automacao-de-marketing-imobiliario.html'
s = io.open(p, encoding='utf-8').read()
s = s.replace('<a class="related__link" href="../solucoes/crm-embarcado.html"><b>CRM embarcado</b><small>Funil de imóveis</small></a>',
              '<a class="related__link" href="../solucoes/whatsapp-chatbot.html"><b>WhatsApp oficial</b><small>Canal dos leads</small></a>')
s = s.replace('<a class="related__link" href="como-atender-leads-de-imoveis-mais-rapido.html"><b>Resposta rápida</b><small>O problema central</small></a>',
              '<a class="related__link" href="atender-leads-olx-revendas.html"><b>Resposta rápida</b><small>O problema central</small></a>')
io.open(p,'w',encoding='utf-8',newline='').write(s)
print('fixed')
