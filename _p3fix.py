import io, re
fixes = {
 'ia-para-autopecas.html': 'IA para autopeças: "tem a peça?" respondido em segundos',
 'vender-pecas-no-whatsapp-com-ia.html': 'Vender peças no WhatsApp: da foto da peça à entrega, tudo com IA',
 'cobranca-automatica-para-contadores.html': 'Cobrança automática para contadores: honorários em dia sem desgaste',
 'automacao-de-marketing-imobiliario.html': 'Automação de marketing imobiliário: do anúncio à visita, tudo automático',
}
base = r'F:\projetos_novos\sites\algoritmovivo\public\blog\\'
for slug, val in fixes.items():
    p = base + slug
    s = io.open(p, encoding='utf-8').read()
    safe = val.replace('"', '&quot;')
    s = re.sub(r'<meta property="og:title" content="[^"]*"[^/]*/>', '<meta property="og:title" content="'+safe+'" />', s, count=1)
    io.open(p,'w',encoding='utf-8',newline='').write(s)
    print('fixed', slug)
