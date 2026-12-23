import io, re

def card(href, tag, h2, p, meta):
    return '''          <a class="post-card" href="'''+href+'''">
            <span class="post-card__tag">'''+tag+'''</span>
            <h2>'''+h2+'''</h2>
            <p>'''+p+'''</p>
            <span class="post-card__meta">'''+meta+'''</span>
          </a>\n'''

algo_card = card('golpe-atualizacao-falsa-whatsapp.html','Segurança',
    'Golpe no WhatsApp: o falso "atualize o app" que infecta o celular',
    'A mensagem de "versão incompatível" instala malware que rouba senhas e se propaga. Os sinais pra reconhecer e o que fazer se clicou.',
    '23 de dezembro de 2026 · 5 min de leitura')
mavix_card = card('golpe-atualizacao-falsa-whatsapp.html','Segurança',
    'Golpe no WhatsApp: o falso "atualize o app" que infecta o celular',
    'Card falso de atualização baixa APK malicioso que rouba senhas e se manda pros seus contatos. Como identificar e se proteger.',
    '23 de dezembro de 2026 · 4 min de leitura')

for name, domain, c, excerpt in [
    ('algoritmovivo','algoritmovivo.com.br', algo_card, 'A mensagem de "versão incompatível" instala malware que rouba senhas e se propaga.'),
    ('mavix','mavix-ai.com.br', mavix_card, 'Card falso de atualização baixa APK malicioso que rouba senhas e se manda pros seus contatos.')]:
    # blog index
    p = r'F:\projetos_novos\sites\\' + name + r'\public\blog\index.html'
    s = io.open(p, encoding='utf-8').read()
    s = s.replace('<div class="blog-grid">\n', '<div class="blog-grid">\n' + c, 1)
    io.open(p,'w',encoding='utf-8',newline='').write(s)
    # sitemap
    p = r'F:\projetos_novos\sites\\' + name + r'\public\sitemap.xml'
    s = io.open(p, encoding='utf-8').read()
    s = s.replace('</urlset>', '  <url>\n    <loc>https://'+domain+'/blog/golpe-atualizacao-falsa-whatsapp.html</loc>\n    <lastmod>2026-12-23</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n</urlset>')
    io.open(p,'w',encoding='utf-8',newline='').write(s)
    # feed
    p = r'F:\projetos_novos\sites\\' + name + r'\public\blog\feed.xml'
    s = io.open(p, encoding='utf-8').read()
    item = ('    <item>\n      <title>Golpe no WhatsApp: o falso "atualize o app" que infecta o celular</title>\n'
            '      <link>https://'+domain+'/blog/golpe-atualizacao-falsa-whatsapp.html</link>\n'
            '      <guid>https://'+domain+'/blog/golpe-atualizacao-falsa-whatsapp.html</guid>\n'
            '      <pubDate>Tue, 23 Dec 2026 11:00:00 -0300</pubDate>\n'
            '      <description>'+excerpt+'</description>\n    </item>\n')
    s = s.replace('    <item>', item + '    <item>', 1)
    s = re.sub(r'<lastBuildDate>[^<]*</lastBuildDate>', '<lastBuildDate>Tue, 23 Dec 2026 11:00:00 -0300</lastBuildDate>', s, count=1)
    io.open(p,'w',encoding='utf-8',newline='').write(s)
    print(name,'ok')
