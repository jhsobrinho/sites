import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
src = open('gen_mavix_port.py', encoding='utf-8').read()
exec(src.split('if __name__')[0])
SITE='https://mavix-ai.com.br'
items=[]
for p in POSTS:
    items.append(
        '    <item>\n'
        '      <title>{title}</title>\n'
        '      <link>{s}/blog/{slug}.html</link>\n'
        '      <guid>{s}/blog/{slug}.html</guid>\n'
        '      <pubDate>Mon, 22 Dec 2026 10:00:00 -0300</pubDate>\n'
        '      <description>{desc}</description>\n'
        '    </item>'.format(s=SITE, **p))
open('_feeditems.txt','w',encoding='utf-8').write('\n\n'.join(items)+'\n')
urls=[]
for p in SOLUCOES:
    urls.append('  <url>\n    <loc>{s}/solucoes/{slug}.html</loc>\n    <lastmod>2026-12-22</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>'.format(s=SITE,**p))
for p in POSTS:
    urls.append('  <url>\n    <loc>{s}/blog/{slug}.html</loc>\n    <lastmod>2026-12-22</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>'.format(s=SITE,**p))
open('_smurls.txt','w',encoding='utf-8').write('\n'.join(urls)+'\n')
print('feed items:', len(items), '| sitemap urls:', len(urls))
