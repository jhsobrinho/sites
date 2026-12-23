import io, re
for site in ['algoritmovivo','mavix']:
    p = r'F:\projetos_novos\sites\\'+site+r'\public\blog\golpe-atualizacao-falsa-whatsapp.html'
    s = io.open(p, encoding='utf-8').read()
    s = re.sub(r'<meta property="og:title" content="[^"]*"[^/]*/>',
        '<meta property="og:title" content="Golpe no WhatsApp: o falso &quot;atualize o app&quot; que infecta o celular" />', s, count=1)
    io.open(p,'w',encoding='utf-8',newline='').write(s)
    print(site,'fixed')
