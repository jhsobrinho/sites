# -*- coding: utf-8 -*-
# Build do blog satelite VoipSimples — template 100% proprio (anti-footprint)
import os, sys, io, json, datetime
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, r'F:\projetos_novos\sites')
from _voipdata import POSTS
from _voipdata2 import POSTS2
from _voipdata3 import POSTS3
POSTS = POSTS + POSTS2 + POSTS3

ROOT = r'F:\projetos_novos\sites\voipsimples\public'
DOM = 'noticias.voipsimples.com.br'
BRAND = 'VoipSimples Blog'
KEY = 'b3f8a2c7d91e4f6a5b0c8d2e1f3a7b94'  # IndexNow key propria
DATE = datetime.date.today().isoformat()
DATE_H = f'{datetime.date.today().day} de dezembro de 2026'

os.makedirs(os.path.join(ROOT,'artigos'), exist_ok=True)
os.makedirs(os.path.join(ROOT,'assets','css'), exist_ok=True)
os.makedirs(os.path.join(ROOT,'assets','img'), exist_ok=True)

def esc(s):
    return s.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;').replace('>','&gt;')

# ---------- CSS proprio (visual editorial, diferente dos outros 2 sites) ----------
CSS = '''/* VoipSimples Blog — estilo editorial proprio */
:root{
  --papel:#faf6ee; --tinta:#221c15; --suave:#6f6455;
  --destaque:#5b21b6; --acento:#b45309; --linha:#e3dccd; --cartao:#fffdf7;
}
*{margin:0;padding:0;box-sizing:border-box}
body{background:var(--papel);color:var(--tinta);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;font-size:17px;line-height:1.7}
.cabecalho{border-bottom:2px solid var(--tinta);background:var(--cartao)}
.menu{max-width:780px;margin:0 auto;padding:18px 24px;display:flex;justify-content:space-between;align-items:center}
.marca{font-family:Georgia,"Times New Roman",serif;font-size:22px;font-weight:700;color:var(--tinta);text-decoration:none}
.marca em{color:var(--destaque);font-style:normal}
.menu-links{display:flex;gap:22px}
.menu-links a{color:var(--suave);text-decoration:none;font-size:14px;font-weight:600;letter-spacing:.3px}
.menu-links a:hover{color:var(--destaque)}
.conteudo{max-width:780px;margin:0 auto;padding:48px 24px 64px}
.manchete{border-bottom:1px solid var(--linha);padding-bottom:40px;margin-bottom:40px}
.manchete-tag{font-size:12px;font-weight:700;color:var(--acento);text-transform:uppercase;letter-spacing:1.5px}
.manchete h1{font-family:Georgia,serif;font-size:42px;line-height:1.15;margin:10px 0 14px}
.manchete p{color:var(--suave);font-size:19px}
.lista{list-style:none}
.lista li{border-bottom:1px solid var(--linha);padding:26px 0;display:flex;gap:24px;align-items:baseline}
.lista .num{font-family:Georgia,serif;font-size:26px;color:var(--linha);min-width:44px;font-weight:700}
.lista a{color:var(--tinta);text-decoration:none}
.lista a:hover .lista-titulo{color:var(--destaque)}
.lista-titulo{font-family:Georgia,serif;font-size:22px;font-weight:700;line-height:1.3;display:block;margin:2px 0}
.lista-desc{color:var(--suave);font-size:15px;margin-top:6px;display:block}
.lista-data{color:var(--suave);font-size:12px;display:block;margin-top:8px}
.lista-cat{font-size:11px;font-weight:700;color:var(--acento);text-transform:uppercase;letter-spacing:1.2px}
.artigo{max-width:720px;margin:0 auto}
.trilha{font-size:13px;color:var(--suave);margin-bottom:28px}
.trilha a{color:var(--suave);text-decoration:none}
.trilha a:hover{color:var(--destaque)}
.artigo-tag{font-size:12px;font-weight:700;color:var(--acento);text-transform:uppercase;letter-spacing:1.5px}
.artigo h1{font-family:Georgia,serif;font-size:38px;line-height:1.2;margin:10px 0 18px}
.artigo .meta{color:var(--suave);font-size:14px;border-bottom:1px solid var(--linha);padding-bottom:22px;margin-bottom:32px}
.corpo h2{font-family:Georgia,serif;font-size:26px;margin:40px 0 14px;color:var(--tinta)}
.corpo p{margin:0 0 20px;color:#3d362d}
.corpo ul,.corpo ol{margin:0 0 22px 24px;color:#3d362d}
.corpo li{margin-bottom:10px}
.corpo a{color:var(--destaque)}
.corpo strong{color:var(--tinta)}
.perguntas{margin-top:48px;border-top:2px solid var(--tinta);padding-top:30px}
.perguntas h2{font-family:Georgia,serif;font-size:24px;margin-bottom:18px}
.pergunta{border:1px solid var(--linha);background:var(--cartao);border-radius:6px;margin-bottom:12px;padding:0}
.pergunta summary{font-weight:600;padding:16px 18px;cursor:pointer;list-style:none}
.pergunta summary::-webkit-details-marker{display:none}
.pergunta summary::before{content:"+ ";color:var(--destaque);font-weight:700}
.pergunta[open] summary::before{content:"− "}
.pergunta p{padding:0 18px 16px;color:var(--suave);font-size:15px}
.leia{margin-top:44px;background:var(--cartao);border:1px solid var(--linha);border-radius:8px;padding:26px 28px}
.leia h3{font-family:Georgia,serif;font-size:19px;margin-bottom:14px}
.leia ul{list-style:none;margin:0}
.leia li{margin-bottom:8px}
.leia a{color:var(--destaque);text-decoration:none}
.leia a:hover{text-decoration:underline}
.rodape{border-top:2px solid var(--tinta);background:var(--cartao);margin-top:64px}
.rodape-interno{max-width:780px;margin:0 auto;padding:36px 24px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:24px}
.rodape p{color:var(--suave);font-size:13px}
.rodape-nav{display:flex;gap:20px}
.rodape-nav a{color:var(--suave);text-decoration:none;font-size:13px}
.rodape-nav a:hover{color:var(--destaque)}
.colofao{max-width:780px;margin:0 auto;padding:0 24px 32px;color:var(--suave);font-size:12px}
.pagina h1{font-family:Georgia,serif;font-size:36px;margin-bottom:24px}
.pagina .corpo p,.pagina .corpo li{color:#3d362d}
@media(max-width:640px){.manchete h1{font-size:32px}.artigo h1{font-size:30px}.menu{flex-direction:column;gap:10px}}
'''

# ---------- JSON-LD ----------
def article_ld(slug, title, desc, breadcrumb):
    return json.dumps({'@context':'https://schema.org','@graph':[
      {'@type':'BlogPosting','@id':f'https://{DOM}/artigos/{slug}.html#artigo',
       'headline':title,'description':desc,'datePublished':DATE,'dateModified':DATE,
       'inLanguage':'pt-BR',
       'author':{'@type':'Organization','name':BRAND,'@id':f'https://{DOM}/#organizacao'},
       'publisher':{'@type':'Organization','name':BRAND,'@id':f'https://{DOM}/#organizacao'},
       'mainEntityOfPage':f'https://{DOM}/artigos/{slug}.html',
       'image':f'https://{DOM}/assets/img/og.png'},
      {'@type':'BreadcrumbList','itemListElement':[
        {'@type':'ListItem','position':1,'name':'Início','item':f'https://{DOM}/'},
        {'@type':'ListItem','position':2,'name':breadcrumb,'item':f'https://{DOM}/artigos/{slug}.html'}]},
      {'@type':'Organization','@id':f'https://{DOM}/#organizacao','name':BRAND,
       'url':f'https://{DOM}/','logo':f'https://{DOM}/assets/img/favicon.png'}
    ]}, ensure_ascii=False, indent=2)

def faq_ld(faq):
    return json.dumps({'@context':'https://schema.org','@type':'FAQPage',
      'mainEntity':[{'@type':'Question','name':q,
        'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faq]},
      ensure_ascii=False, indent=2)

def head(title_tag, desc, canonical, extra_ld='', og_title=None, og_desc=None):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title_tag}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="index, follow">
  <meta name="theme-color" content="#5b21b6">
  <link rel="icon" type="image/png" href="/assets/img/favicon.png">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="{BRAND}">
  <meta property="og:title" content="{esc(og_title or title_tag)}">
  <meta property="og:description" content="{esc(og_desc or desc)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="https://{DOM}/assets/img/og.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="/assets/css/estilo.css">
  <link rel="alternate" type="application/rss+xml" title="{BRAND}" href="/feed.xml">
  <!-- ADSENSE: quando aprovado (conta separada perito.holanda), inserir aqui o script adsbygoogle.js com o pub-id -->
  {'<script type="application/ld+json">'+extra_ld+'</script>' if extra_ld else ''}
</head>'''

NAV = f'''<header class="cabecalho">
  <nav class="menu" aria-label="Navegação principal">
    <a class="marca" href="/">VoipSimples <em>Blog</em></a>
    <div class="menu-links">
      <a href="/">Artigos</a>
      <a href="/sobre.html">Sobre</a>
      <a href="/contato.html">Contato</a>
    </div>
  </nav>
</header>'''

FOOT = f'''<footer class="rodape">
  <div class="rodape-interno">
    <p><b>{BRAND}</b> — publicação sobre SaaS, microSaaS e software para pequenos negócios.</p>
    <nav class="rodape-nav" aria-label="Rodapé">
      <a href="/sobre.html">Sobre</a>
      <a href="/contato.html">Contato</a>
      <a href="/privacidade.html">Privacidade</a>
      <a href="/termos.html">Termos</a>
      <a href="/feed.xml">RSS</a>
    </nav>
  </div>
  <p class="colofao">© 2026 {BRAND}. Conteúdo editorial sobre sistemas de software.</p>
</footer>
</body>
</html>'''

def faq_html(faq):
    out = ''
    for q,a in faq:
        out += f'''      <details class="pergunta">
        <summary>{q}</summary>
        <p>{a}</p>
      </details>
'''
    return out

def article_page(p):
    related = ''
    for s in p['related']:
        r = next((x for x in POSTS if x['slug']==s), None)
        if r: related += f'        <li><a href="{r["slug"]}.html">{r["title"]}</a></li>\n'
    ld = article_ld(p['slug'], p['title'], p['desc'], p['breadcrumb'])
    return (head(p['title_tag'], p['desc'],
        f'https://{DOM}/artigos/{p["slug"]}.html', ld, p['title'], p['desc'])
      + f'''<body>
{NAV}
<main class="conteudo">
  <article class="artigo">
    <nav class="trilha" aria-label="Trilha"><a href="/">Início</a> / <a href="/">Artigos</a> / {p['breadcrumb']}</nav>
    <span class="artigo-tag">{p['cat']}</span>
    <h1>{p['title']}</h1>
    <p class="meta"><time datetime="{DATE}">{DATE_H}</time> · {p['readtime']} · Equipe {BRAND}</p>
    <div class="corpo">
{p['prose']}
    </div>
    <section class="perguntas" aria-label="Perguntas frequentes">
      <h2>Perguntas frequentes</h2>
{faq_html(p['faq'])}
    </section>
    <!-- AD-SLOT: espaco reservado pra anuncio pos-conteudo (inserir bloco adsbygoogle quando ativo) -->
  </article>
  <aside class="leia">
    <h3>Leia também</h3>
    <ul>
{related}    </ul>
  </aside>
</main>
{FOOT}''').replace('<script type="application/ld+json"></script>',
      '<script type="application/ld+json">'+faq_ld(p['faq'])+'</script>') \
      .replace('</body>', f'''<script type="application/ld+json">
{faq_ld(p['faq'])}
  </script>
</body>''')

# ---------- gerar posts ----------
for p in POSTS:
    open(os.path.join(ROOT,'artigos',p['slug']+'.html'),'w',encoding='utf-8').write(article_page(p))
    print('post:', p['slug'])

# ---------- index ----------
cards = ''
for i, p in enumerate(POSTS):
    cards += f'''    <li>
      <span class="num">{i+1:02d}</span>
      <article>
        <a href="artigos/{p['slug']}.html">
          <span class="lista-cat">{p['cat']}</span>
          <h2 class="lista-titulo">{p['title']}</h2>
          <span class="lista-desc">{p['desc']}</span>
          <time class="lista-data" datetime="{DATE}">{DATE_H}</time>
        </a>
      </article>
    </li>
'''
first = POSTS[0]
org_ld = json.dumps({'@context':'https://schema.org','@type':'Organization',
  '@id':f'https://{DOM}/#organizacao','name':BRAND,'url':f'https://{DOM}/',
  'description':'Publicação editorial sobre SaaS, microSaaS e software para pequenos negócios.',
  'logo':f'https://{DOM}/assets/img/favicon.png'}, ensure_ascii=False, indent=2)
idx = (head(f'{BRAND} | SaaS e microSaaS em português',
    'Publicação sobre sistemas SaaS e microSaaS: fundamentos, métricas, escolha de ferramentas e software para pequenos negócios.',
    f'https://{DOM}/', org_ld)
  + f'''<body>
{NAV}
<main class="conteudo">
  <header class="manchete">
    <span class="manchete-tag">Publicação sobre software</span>
    <h1>SaaS e microSaaS, em português e sem jargão</h1>
    <p>Fundamentos, métricas e escolha de ferramentas de software como serviço — escritos pra quem usa e pra quem constrói.</p>
  </header>
  <ol class="lista">
{cards}  </ol>
</main>
{FOOT}''')
open(os.path.join(ROOT,'index.html'),'w',encoding='utf-8').write(idx)
print('index')

# ---------- paginas institucionais ----------
def simple_page(slug, title, desc, body):
    html = (head(f'{title} | {BRAND}', desc, f'https://{DOM}/{slug}.html')
      + f'''<body>
{NAV}
<main class="conteudo">
  <article class="artigo pagina">
    <nav class="trilha"><a href="/">Início</a> / {title}</nav>
    <h1>{title}</h1>
    <div class="corpo">
{body}
    </div>
  </article>
</main>
{FOOT}''')
    open(os.path.join(ROOT,slug+'.html'),'w',encoding='utf-8').write(html)
    print('pagina:', slug)

simple_page('sobre','Sobre','Quem escreve o VoipSimples Blog e por que existe.', '''        <p>O <strong>VoipSimples Blog</strong> é uma publicação editorial sobre software como serviço — SaaS, microSaaS e as ferramentas que pequenos negócios usam pra trabalhar.</p>
        <p>Nosso foco é o conteúdo que falta em português: explicar o modelo SaaS sem jargão, mostrar as métricas que importam, ajudar a escolher ferramenta sem cair em furada e mapear os nichos de software que o Brasil precisa.</p>
        <p>Escrevemos pra dois públicos: o dono de pequena empresa que precisa decidir qual software usar — e o empreendedor que quer construir o próximo microSaaS de nicho.</p>''')

simple_page('contato','Contato','Fale com a equipe do VoipSimples Blog.', '''        <p>Sugestões de pauta, correções e parcerias de conteúdo:</p>
        <p><a href="mailto:contato@voipsimples.com.br">contato@voipsimples.com.br</a></p>
        <p>Respondemos em dias úteis. Pra propostas de guest post, mande o tema e um resumo — avaliamos conteúdo que agregue ao leitor, não peça publicitária.</p>''')

simple_page('privacidade','Política de Privacidade','Como o VoipSimples Blog trata dados dos leitores.', '''        <p>O {0} coleta o mínimo necessário pra funcionar: dados de navegação anonimizados (analytics) e o e-mail que você envia voluntariamente ao nos contatar.</p>
        <p>Não vendemos dados e não compartilhamos com terceiros pra marketing.</p>
        <p><strong>Publicidade</strong>: este site pode exibir anúncios de terceiros (ex.: Google AdSense). Quando ativos, esses serviços usam cookies pra personalizar anúncios — um aviso de consentimento aparece no site nesse caso. Você pode desativar anúncios personalizados nas configurações de anúncios do Google.</p>
        <p>Pelo LGPD, você pode pedir acesso, correção ou exclusão dos seus dados a qualquer momento pelo e-mail <a href="mailto:contato@voipsimples.com.br">contato@voipsimples.com.br</a>.</p>'''.format(BRAND))

simple_page('termos','Termos de Uso','Termos de uso do VoipSimples Blog.', '''        <p>O conteúdo do {0} é informativo e editorial — não constitui aconselhamento jurídico, contábil ou técnico específico. Decisões de negócio devem considerar seu contexto.</p>
        <p>Citações de produtos e serviços de terceiros são feitas com propósito editorial; a presença de um link não implica endosso nem relação comercial, salvo quando declarado.</p>
        <p>Reprodução de trechos é permitida com atribuição e link pra fonte.</p>'''.format(BRAND))

# ---------- robots / sitemap / feed / llms ----------
open(os.path.join(ROOT,'robots.txt'),'w',encoding='utf-8').write('''User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

Sitemap: https://noticias.voipsimples.com.br/sitemap.xml
''')
print('robots')

# ads.txt placeholder — preencher com o pub-id quando o AdSense for aprovado
open(os.path.join(ROOT,'ads.txt'),'w',encoding='utf-8').write('''# ads.txt — VoipSimples Blog
# Aguardando aprovacao do Google AdSense.
# Quando aprovado, substituir por:
# google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0
''')
print('ads.txt')

urls = [f'https://{DOM}/'] + [f'https://{DOM}/artigos/{p["slug"]}.html' for p in POSTS] + \
       [f'https://{DOM}/{pg}.html' for pg in ['sobre','contato','privacidade','termos']]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    pr = '1.0' if u.endswith(DOM+'/') else '0.7'
    sm += f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{DATE}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>{pr}</priority>\n  </url>\n'
sm += '</urlset>'
open(os.path.join(ROOT,'sitemap.xml'),'w',encoding='utf-8').write(sm)
print('sitemap:', len(urls), 'urls')

feed = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>{BRAND}</title>
  <link>https://{DOM}/</link>
  <description>SaaS e microSaaS em português — fundamentos, métricas e ferramentas de software para pequenos negócios.</description>
  <language>pt-br</language>
  <lastBuildDate>{datetime.datetime.now().strftime('%a, %d %b %Y %H:%M:%S GMT')}</lastBuildDate>
  <atom:link href="https://{DOM}/feed.xml" rel="self" type="application/rss+xml"/>
'''
for p in POSTS:
    feed += f'''  <item>
    <title>{esc(p['title'])}</title>
    <link>https://{DOM}/artigos/{p['slug']}.html</link>
    <guid isPermaLink="true">https://{DOM}/artigos/{p['slug']}.html</guid>
    <description>{esc(p['desc'])}</description>
    <pubDate>{DATE}T12:00:00Z</pubDate>
    <category>{p['cat']}</category>
  </item>
'''
feed += '</channel>\n</rss>'
open(os.path.join(ROOT,'feed.xml'),'w',encoding='utf-8').write(feed)
print('feed')

open(os.path.join(ROOT,'llms.txt'),'w',encoding='utf-8').write(f'''# {BRAND}

> Publicação editorial em português sobre SaaS (Software as a Service) e microSaaS: fundamentos do modelo, métricas (MRR, churn, LTV), escolha de ferramentas e software para pequenos negócios.

## Conteúdo
- Artigos fundamentais sobre o modelo SaaS e microSaaS
- Métricas de negócio de software por assinatura
- Guias de escolha e segurança de SaaS pra empresas

## URLs
- Home: https://{DOM}/
- Artigos: https://{DOM}/artigos/
- Feed RSS: https://{DOM}/feed.xml
- Sitemap: https://{DOM}/sitemap.xml
''')
print('llms')

open(os.path.join(ROOT, KEY+'.txt'),'w',encoding='utf-8').write(KEY)
print('indexnow key')

# ---------- 404 ----------
open(os.path.join(ROOT,'404.html'),'w',encoding='utf-8').write(
  head('Página não encontrada | '+BRAND,'A página que você procurava não existe.',
       f'https://{DOM}/404.html')
  + f'''<body>
{NAV}
<main class="conteudo">
  <article class="artigo pagina">
    <h1>Página não encontrada</h1>
    <div class="corpo"><p>O endereço não existe ou foi movido. <a href="/">Voltar pro início</a>.</p></div>
  </article>
</main>
{FOOT}''')
print('404')

# ---------- css + favicon + og ----------
open(os.path.join(ROOT,'assets','css','estilo.css'),'w',encoding='utf-8').write(CSS)
print('css')

from PIL import Image, ImageDraw, ImageFont
def font(sz):
    for f in ['georgia.ttf','georgiab.ttf','arial.ttf']:
        try: return ImageFont.truetype(f, sz)
        except: pass
    return ImageFont.load_default()

img = Image.new('RGB',(1200,630),'#5b21b6')
d = ImageDraw.Draw(img)
d.rectangle([60,60,1140,570], outline='#faf6ee', width=4)
d.text((120,220),'VoipSimples', font=font(120), fill='#faf6ee')
d.text((120,360),'Blog — SaaS e microSaaS em português', font=font(44), fill='#e9d5ff')
img.save(os.path.join(ROOT,'assets','img','og.png'))
fav = Image.new('RGB',(64,64),'#5b21b6')
df = ImageDraw.Draw(fav)
df.text((16,10),'V', font=font(44), fill='white')
fav.save(os.path.join(ROOT,'assets','img','favicon.png'))
print('imagens')
print('BUILD COMPLETO')
