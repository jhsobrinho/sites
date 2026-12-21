import re
f = r'F:\projetos_novos\sites\mavix\public\sitemap.xml'
h = open(f, encoding='utf-8').read()
S='https://mavix-ai.com.br'
locs=['en','es','it','pt']
slugs={'en':['multiple-agents-whatsapp','whatsapp-bulk-messaging','whatsapp-chatbot-no-code'],
 'es':['varios-agentes-whatsapp','envios-masivos-whatsapp','chatbot-whatsapp-sin-codigo'],
 'it':['piu-operatori-whatsapp','invii-di-massa-whatsapp','chatbot-whatsapp-senza-codice'],
 'pt':['varios-agentes-whatsapp','envios-em-massa-whatsapp','chatbot-whatsapp-sem-codigo']}
urls=[]
for loc in locs:
    urls.append('  <url>\n    <loc>%s/%s/</loc>\n    <lastmod>2026-12-22</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>' % (S,loc))
    urls.append('  <url>\n    <loc>%s/%s/blog/</loc>\n    <lastmod>2026-12-22</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.6</priority>\n  </url>' % (S,loc))
    for s in slugs[loc]:
        urls.append('  <url>\n    <loc>%s/%s/blog/%s.html</loc>\n    <lastmod>2026-12-22</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>' % (S,loc,s))
urls.append('  <url>\n    <loc>%s/es/lp/whatsapp/</loc>\n    <lastmod>2026-12-22</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>' % S)
block='\n'.join(urls)+'\n'
h=h.replace('</urlset>', block+'</urlset>')
open(f,'w',encoding='utf-8').write(h)
import xml.dom.minidom; xml.dom.minidom.parse(f)
print('sitemap:',len(re.findall(r'<loc>',h)),'urls | XML ok')
