# -*- coding: utf-8 -*-
# Build do blog satelite VoipSimples — template 100% proprio (anti-footprint)
import os, sys, io, json, datetime, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
from _voipdata import POSTS
from _voipdata2 import POSTS2
from _voipdata3 import POSTS3
from _voipdata4 import POSTS4
from _voipdata5 import POSTS5
from _voiptrend import TREND_POSTS
try:
    from _voip_i18n import EN, ES
except ImportError:
    EN, ES = {}, {}
ALL_POSTS = POSTS + POSTS2 + POSTS3 + POSTS4 + POSTS5
# gate de publicacao: publish_count.txt limita quantos posts saem (drip 1/dia via cron no servidor)
try:
    _N = int(open(os.path.join(_HERE,'publish_count.txt')).read().strip())
except Exception:
    _N = len(ALL_POSTS)
POSTS = ALL_POSTS[:_N] + TREND_POSTS  # posts de tendencia sempre publicam
# posts orfaos: publicados manualmente, nao constam no dataset do drip
EXTRA = [
 {'slug':'reforma-tributaria-empresas-tech',
  'title':'Reforma tributária adiada pra março: o que muda na conta de quem vende software e tecnologia',
  'desc':'Receita e CGIBS confirmaram: IBS e CBS só começam a ser cobrados em 1º de março de 2027. O que muda pra empresas de tecnologia.',
  'cat':'Tendência','date':'2026-12-24'},
]
DISP = POSTS + EXTRA  # lista completa pra index/feed/sitemap/llms

ROOT = os.environ.get('VOIP_PUBLIC', os.path.join(_HERE,'voipsimples','public'))
DOM = 'noticias.voipsimples.com.br'
BRAND = 'VoipSimples Blog'
KEY = 'b3f8a2c7d91e4f6a5b0c8d2e1f3a7b94'  # IndexNow key propria
DATE = datetime.date.today().isoformat()
_MESES = ['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']
DATE_H = f'{datetime.date.today().day} de {_MESES[datetime.date.today().month-1]} de {datetime.date.today().year}'

os.makedirs(os.path.join(ROOT,'artigos'), exist_ok=True)
os.makedirs(os.path.join(ROOT,'assets','css'), exist_ok=True)
os.makedirs(os.path.join(ROOT,'assets','img'), exist_ok=True)
for _lg in ('en','es'):
    os.makedirs(os.path.join(ROOT,_lg,'artigos'), exist_ok=True)

# ---------- i18n ----------
UI = {
 'pt':{'code':'pt-BR','home':'Início','arts':'Artigos','about':'Sobre','contact':'Contato',
   'priv':'Privacidade','terms':'Termos','faq':'Perguntas frequentes','also':'Leia também',
   'share':'Compartilhe','copy':'Copiar link','copied':'Link copiado!',
   'comments':'Comentários','cnote':'Discussão moderada pela equipe — seja respeitoso.',
   'team':'Equipe','tagline':'publicação sobre SaaS, microSaaS e software para pequenos negócios.',
   'colophon':'Conteúdo editorial sobre sistemas de software.'},
 'en':{'code':'en','home':'Home','arts':'Articles','about':'About','contact':'Contact',
   'priv':'Privacy','terms':'Terms','faq':'Frequently asked questions','also':'Read also',
   'share':'Share','copy':'Copy link','copied':'Link copied!',
   'comments':'Comments','cnote':'Discussion moderated by the team — be respectful.',
   'team':'Team','tagline':'a publication on SaaS, microSaaS and software for small businesses.',
   'colophon':'Editorial content about software systems.'},
 'es':{'code':'es','home':'Inicio','arts':'Artículos','about':'Acerca de','contact':'Contacto',
   'priv':'Privacidad','terms':'Términos','faq':'Preguntas frecuentes','also':'Lea también',
   'share':'Compartir','copy':'Copiar enlace','copied':'¡Enlace copiado!',
   'comments':'Comentarios','cnote':'Discusión moderada por el equipo — sé respetuoso.',
   'team':'Equipo','tagline':'publicación sobre SaaS, microSaaS y software para pequeñas empresas.',
   'colophon':'Contenido editorial sobre sistemas de software.'},
}
_MESES_EN = ['January','February','March','April','May','June','July','August','September','October','November','December']
_MESES_ES = ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
DATE_H_BY = {
 'pt': DATE_H,
 'en': f'{_MESES_EN[datetime.date.today().month-1]} {datetime.date.today().day}, {datetime.date.today().year}',
 'es': f'{datetime.date.today().day} de {_MESES_ES[datetime.date.today().month-1]} de {datetime.date.today().year}',
}
_LANGS = {'en': EN, 'es': ES}

def lpref(lang):
    return '' if lang=='pt' else '/'+lang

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
.share{margin-top:40px;border-top:1px solid var(--linha);padding-top:22px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.share span{font-size:13px;font-weight:700;color:var(--suave);text-transform:uppercase;letter-spacing:1px;margin-right:6px}
.share a,.share button{display:inline-flex;align-items:center;gap:6px;padding:8px 14px;border:1px solid var(--linha);border-radius:20px;background:var(--cartao);color:var(--tinta);font-size:13px;font-weight:600;text-decoration:none;cursor:pointer;font-family:inherit;transition:border-color .15s,color .15s}
.share a:hover,.share button:hover{border-color:var(--destaque);color:var(--destaque)}
.comentarios{margin-top:44px;border-top:2px solid var(--tinta);padding-top:30px}
.comentarios h2{font-family:Georgia,serif;font-size:24px;margin-bottom:6px}
.comentarios .nota{color:var(--suave);font-size:13px;margin-bottom:20px}
.langs{font-size:13px;margin-bottom:26px;color:var(--suave)}
.langs a{color:var(--suave);text-decoration:none;font-weight:600}
.langs a:hover{color:var(--destaque)}
.langs b{color:var(--tinta)}
@media(max-width:640px){.manchete h1{font-size:32px}.artigo h1{font-size:30px}.menu{flex-direction:column;gap:10px}}
'''

def share_html(p, lang='pt'):
    u = UI[lang]
    url = f'https://{DOM}{lpref(lang)}/artigos/{p["slug"]}.html'
    t = p['title']
    from urllib.parse import quote
    uq, tx = quote(url), quote(t)
    return f'''    <div class="share" aria-label="{u['share']}">
      <span>{u['share']}</span>
      <a href="https://wa.me/?text={tx}%20{uq}" target="_blank" rel="noopener">WhatsApp</a>
      <a href="https://x.com/intent/post?text={tx}&url={uq}" target="_blank" rel="noopener">X</a>
      <a href="https://www.facebook.com/sharer/sharer.php?u={uq}" target="_blank" rel="noopener">Facebook</a>
      <a href="https://t.me/share/url?url={uq}&text={tx}" target="_blank" rel="noopener">Telegram</a>
      <a href="https://www.linkedin.com/sharing/share-offsite/?url={uq}" target="_blank" rel="noopener">LinkedIn</a>
      <button type="button" onclick="navigator.clipboard.writeText('{url}');this.textContent='{u['copied']}'">{u['copy']}</button>
    </div>'''

def comments_html(p, lang='pt'):
    u = UI[lang]
    url = f'https://{DOM}{lpref(lang)}/artigos/{p["slug"]}.html'
    return f'''    <section class="comentarios" aria-label="{u['comments']}">
      <h2>{u['comments']}</h2>
      <p class="nota">{u['cnote']}</p>
      <div id="remark42"></div>
      <script>
        var remark_config = {{
          host: 'https://{DOM}/comments',
          site_id: 'voipsimples',
          url: '{url}',
          components: ['embed'],
          locale: '{lang}',
          theme: 'light',
          max_shown_comments: 15
        }};
        (function(c){{for(var i=0;i<c.length;i++){{var d=document,h=d.head||d.body,s=d.createElement('script');s.async=!0;s.defer=!0;s.src=remark_config.host+'/web/'+c[i]+'.js';h.appendChild(s);}}}})(remark_config.components||['embed']);
      </script>
    </section>'''

# ---------- JSON-LD ----------
def article_ld(slug, title, desc, breadcrumb, lang='pt'):
    url = f'https://{DOM}{lpref(lang)}/artigos/{slug}.html'
    return json.dumps({'@context':'https://schema.org','@graph':[
      {'@type':'BlogPosting','@id':url+'#artigo',
       'headline':title,'description':desc,'datePublished':DATE,'dateModified':DATE,
       'inLanguage':UI[lang]['code'],
       'author':{'@type':'Organization','name':BRAND,'@id':f'https://{DOM}/#organizacao'},
       'publisher':{'@type':'Organization','name':BRAND,'@id':f'https://{DOM}/#organizacao'},
       'mainEntityOfPage':url,
       'image':f'https://{DOM}/assets/img/og.png'},
      {'@type':'BreadcrumbList','itemListElement':[
        {'@type':'ListItem','position':1,'name':UI[lang]['home'],'item':f'https://{DOM}{lpref(lang)}/'},
        {'@type':'ListItem','position':2,'name':breadcrumb,'item':url}]},
      {'@type':'Organization','@id':f'https://{DOM}/#organizacao','name':BRAND,
       'url':f'https://{DOM}/','logo':f'https://{DOM}/assets/img/favicon.png'}
    ]}, ensure_ascii=False, indent=2)

def faq_ld(faq):
    return json.dumps({'@context':'https://schema.org','@type':'FAQPage',
      'mainEntity':[{'@type':'Question','name':q,
        'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faq]},
      ensure_ascii=False, indent=2)

def head(title_tag, desc, canonical, extra_ld='', og_title=None, og_desc=None, lang='pt', alternates=None):
    alts = ''
    if alternates:
        for code, url in alternates:
            alts += f'  <link rel="alternate" hreflang="{code}" href="{url}">\n'
    return f'''<!DOCTYPE html>
<html lang="{UI[lang]['code']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title_tag}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{canonical}">
{alts}  <meta name="robots" content="index, follow">
  <meta name="theme-color" content="#5b21b6">
  <link rel="icon" type="image/png" href="/assets/img/favicon.png">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="{BRAND}">
  <meta property="og:title" content="{esc(og_title or title_tag)}">
  <meta property="og:description" content="{esc(og_desc or desc)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="https://{DOM}/assets/img/og.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(og_title or title_tag)}">
  <meta name="twitter:description" content="{esc(og_desc or desc)}">
  <meta name="twitter:image" content="https://{DOM}/assets/img/og.png">
  <link rel="stylesheet" href="/assets/css/estilo.css">
  <link rel="alternate" type="application/rss+xml" title="{BRAND}" href="/feed.xml">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6060653582496436" crossorigin="anonymous"></script>
  {'<script type="application/ld+json">'+extra_ld+'</script>' if extra_ld else ''}
</head>'''

def nav(lang='pt'):
    u = UI[lang]; lp = lpref(lang)
    return f'''<header class="cabecalho">
  <nav class="menu" aria-label="Navegação principal">
    <a class="marca" href="{lp}/">VoipSimples <em>Blog</em></a>
    <div class="menu-links">
      <a href="{lp}/artigos/">{u['arts']}</a>
      <a href="{lp}/sobre.html">{u['about']}</a>
      <a href="{lp}/contato.html">{u['contact']}</a>
    </div>
  </nav>
</header>'''

def foot(lang='pt'):
    u = UI[lang]; lp = lpref(lang)
    return f'''<footer class="rodape">
  <div class="rodape-interno">
    <p><b>{BRAND}</b> — {u['tagline']}</p>
    <nav class="rodape-nav" aria-label="Rodapé">
      <a href="{lp}/sobre.html">{u['about']}</a>
      <a href="{lp}/contato.html">{u['contact']}</a>
      <a href="{lp}/privacidade.html">{u['priv']}</a>
      <a href="{lp}/termos.html">{u['terms']}</a>
      <a href="/feed.xml">RSS</a>
    </nav>
  </div>
  <p class="colofao">© 2026 {BRAND}. {u['colophon']}</p>
</footer>
</body>
</html>'''

NAV = nav('pt')
FOOT = foot('pt')

def langs_html(p, lang):
    links = [('pt','PT'),('en','EN'),('es','ES')]
    avail = [c for c,_ in links if c=='pt' or p['slug'] in _LANGS.get(c,{})]
    items = ' · '.join(
        (f'<a href="https://{DOM}{lpref(c)}/artigos/{p["slug"]}.html">{n}</a>' if c!=lang else f'<b>{n}</b>')
        for c,n in links if c in avail)
    return f'    <p class="langs" aria-label="Idiomas / Languages">🌐 {items}</p>\n' if len(avail)>1 else ''

def art_alternates(slug):
    alts = [('pt-BR', f'https://{DOM}/artigos/{slug}.html'),
            ('x-default', f'https://{DOM}/artigos/{slug}.html')]
    for lg in ('en','es'):
        if slug in _LANGS[lg]:
            alts.append((lg, f'https://{DOM}/{lg}/artigos/{slug}.html'))
    return alts

def faq_html(faq):
    out = ''
    for q,a in faq:
        out += f'''      <details class="pergunta">
        <summary>{q}</summary>
        <p>{a}</p>
      </details>
'''
    return out

def article_page(p, lang='pt'):
    u = UI[lang]
    related = ''
    for s in p['related']:
        if lang=='pt':
            r = next((x for x in POSTS if x['slug']==s), None)
            if r: related += f'        <li><a href="{r["slug"]}.html">{r["title"]}</a></li>\n'
        else:
            r = _LANGS[lang].get(s)
            if r: related += f'        <li><a href="{r["slug"]}.html">{r["title"]}</a></li>\n'
    leia = f'''  <aside class="leia">
    <h3>{u['also']}</h3>
    <ul>
{related}    </ul>
  </aside>''' if related else ''
    ld = article_ld(p['slug'], p['title'], p['desc'], p['breadcrumb'], lang)
    return (head(p['title_tag'], p['desc'],
        f'https://{DOM}{lpref(lang)}/artigos/{p["slug"]}.html', ld, p['title'], p['desc'],
        lang, art_alternates(p['slug']))
      + f'''<body>
{nav(lang)}
<main class="conteudo">
  <article class="artigo">
    <nav class="trilha" aria-label="Trilha"><a href="{lpref(lang)}/">{u['home']}</a> / <a href="{lpref(lang)}/">{u['arts']}</a> / {p['breadcrumb']}</nav>
    <span class="artigo-tag">{p['cat']}</span>
    <h1>{p['title']}</h1>
    <p class="meta"><time datetime="{DATE}">{DATE_H_BY[lang]}</time> · {p['readtime']} · {u['team']} {BRAND}</p>
{langs_html(p, lang)}    <div class="corpo">
{p['prose']}
    </div>
    <section class="perguntas" aria-label="{u['faq']}">
      <h2>{u['faq']}</h2>
{faq_html(p['faq'])}
    </section>
    <!-- AD-SLOT: espaco reservado pra anuncio pos-conteudo (inserir bloco adsbygoogle quando ativo) -->
    {share_html(p, lang)}
    {comments_html(p, lang)}
  </article>
{leia}
</main>
{foot(lang)}''').replace('<script type="application/ld+json"></script>',
      '<script type="application/ld+json">'+faq_ld(p['faq'])+'</script>') \
      .replace('</body>', f'''<script type="application/ld+json">
{faq_ld(p['faq'])}
  </script>
</body>''')

# ---------- gerar posts (PT + traducoes disponiveis) ----------
for p in POSTS:
    open(os.path.join(ROOT,'artigos',p['slug']+'.html'),'w',encoding='utf-8').write(article_page(p))
    print('post:', p['slug'])
for lg in ('en','es'):
    for slug, tp in _LANGS[lg].items():
        open(os.path.join(ROOT,lg,'artigos',slug+'.html'),'w',encoding='utf-8').write(article_page(tp, lg))
        print(f'post {lg}:', slug)

# ---------- index ----------
cards = ''
for i, p in enumerate(DISP):
    cards += f'''    <li>
      <span class="num">{i+1:02d}</span>
      <article>
        <a href="artigos/{p['slug']}.html">
          <span class="lista-cat">{p['cat']}</span>
          <h2 class="lista-titulo">{p['title']}</h2>
          <span class="lista-desc">{p['desc']}</span>
          <time class="lista-data" datetime="{p.get('date',DATE)}">{p.get('date_h',DATE_H)}</time>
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

# ---------- index por idioma (so os posts traduzidos) ----------
IDX_TXT = {
 'en':{'title':f'{BRAND} | SaaS and microSaaS in English',
   'desc':'Publication on SaaS and microSaaS systems: fundamentals, metrics, tool selection and software for small businesses.',
   'tag':'Publication about software','h1':'SaaS and microSaaS, in plain English and no jargon',
   'sub':'Fundamentals, metrics and how to choose software-as-a-service tools — written for those who use and those who build.'},
 'es':{'title':f'{BRAND} | SaaS y microSaaS en español',
   'desc':'Publicación sobre sistemas SaaS y microSaaS: fundamentos, métricas, elección de herramientas y software para pequeñas empresas.',
   'tag':'Publicación sobre software','h1':'SaaS y microSaaS, en español y sin jerga',
   'sub':'Fundamentos, métricas y elección de herramientas de software como servicio — escritos para quien usa y para quien construye.'},
}
for lg in ('en','es'):
    if not _LANGS[lg]: continue
    t = IDX_TXT[lg]; u = UI[lg]
    cards_l = ''
    for slug, tp in _LANGS[lg].items():
        cards_l += f'''    <li>
      <article>
        <a href="artigos/{slug}.html">
          <span class="lista-cat">{tp['cat']}</span>
          <h2 class="lista-titulo">{tp['title']}</h2>
          <span class="lista-desc">{tp['desc']}</span>
          <time class="lista-data" datetime="{DATE}">{DATE_H_BY[lg]}</time>
        </a>
      </article>
    </li>
'''
    alts = [(UI[l]['code'], f'https://{DOM}{lpref(l)}/') for l in ('pt','en','es')]
    alts.append(('x-default', f'https://{DOM}/'))
    idx_l = (head(t['title'], t['desc'], f'https://{DOM}/{lg}/', org_ld, lang=lg, alternates=alts)
      + f'''<body>
{nav(lg)}
<main class="conteudo">
  <header class="manchete">
    <span class="manchete-tag">{t['tag']}</span>
    <h1>{t['h1']}</h1>
    <p>{t['sub']}</p>
  </header>
  <ol class="lista">
{cards_l}  </ol>
</main>
{foot(lg)}''')
    open(os.path.join(ROOT,lg,'index.html'),'w',encoding='utf-8').write(idx_l)
    print(f'index {lg}')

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

# ---------- paginas institucionais EN/ES ----------
try:
    from _voip_i18n import I18N_PAGES
except ImportError:
    I18N_PAGES = {}
for lg in ('en','es'):
    for slug, pg in I18N_PAGES.get(lg, {}).items():
        u = UI[lg]
        html = (head(pg['title_tag'], pg['desc'], f'https://{DOM}/{lg}/{slug}.html', lang=lg)
          + f'''<body>
{nav(lg)}
<main class="conteudo">
  <article class="artigo pagina">
    <nav class="trilha"><a href="/{lg}/">{u['home']}</a> / {pg['title']}</nav>
    <h1>{pg['title']}</h1>
    <div class="corpo">
{pg['body']}
    </div>
  </article>
</main>
{foot(lg)}''')
        open(os.path.join(ROOT,lg,slug+'.html'),'w',encoding='utf-8').write(html)
        print(f'pagina {lg}:', slug)

# ---------- paginas-indice /artigos/ (pt/en/es) ----------
IDX_ART = {
 'pt':{'tt':'Todos os artigos','desc':'Todos os artigos do VoipSimples Blog: fundamentos de SaaS e microSaaS, métricas, escolha de ferramentas e software para pequenos negócios.'},
 'en':{'tt':'All articles','desc':'All VoipSimples Blog articles in English: SaaS and microSaaS fundamentals, metrics and software for small businesses.'},
 'es':{'tt':'Todos los artículos','desc':'Todos los artículos del VoipSimples Blog en español: fundamentos de SaaS y microSaaS, métricas y software para pequeñas empresas.'},
}
def _idx_alts(lg):
    a = [('pt-BR', f'https://{DOM}/artigos/'),
         ('en', f'https://{DOM}/en/artigos/'),
         ('es', f'https://{DOM}/es/artigos/'),
         ('x-default', f'https://{DOM}/artigos/')]
    return a
def artigos_index(lang='pt'):
    u = UI[lang]; lp = lpref(lang); t = IDX_ART[lang]
    posts = DISP if lang == 'pt' else [v for k, v in _LANGS.get(lang, {}).items()]
    slugs = [p['slug'] for p in posts]
    items = [{'@type':'ListItem','position':i+1,
              'url':f'https://{DOM}{lp}/artigos/{s}.html','name':p['title']}
             for i,(p,s) in enumerate(zip(posts,slugs))]
    ld = json.dumps({'@context':'https://schema.org','@type':'CollectionPage',
      '@id':f'https://{DOM}{lp}/artigos/#pagina','url':f'https://{DOM}{lp}/artigos/',
      'name':f'{t["tt"]} | {BRAND}','isPartOf':{'@id':f'https://{DOM}/#site'},
      'mainEntity':{'@type':'ItemList','numberOfItems':len(items),'itemListElement':items}},
      ensure_ascii=False, indent=2)
    lis = ''
    for i, p in enumerate(posts):
        lis += f'''    <li>
      <span class="num">{i+1:02d}</span>
      <article>
        <a href="{p['slug']}.html">
          <span class="lista-cat">{p['cat']}</span>
          <h2 class="lista-titulo">{p['title']}</h2>
          <span class="lista-desc">{p['desc']}</span>
          <time class="lista-data" datetime="{p.get('date',DATE)}">{p.get('date_h',DATE_H_BY[lang])}</time>
        </a>
      </article>
    </li>
'''
    html = (head(f'{t["tt"]} | {BRAND}', t['desc'], f'https://{DOM}{lp}/artigos/', ld,
                 lang=lang, alternates=_idx_alts(lang))
      + f'''<body>
{nav(lang)}
<main class="conteudo">
  <header class="manchete">
    <h1>{t['tt']}</h1>
    <p>{t['desc']}</p>
  </header>
  <ol class="lista">
{lis}  </ol>
</main>
{foot(lang)}''')
    out = os.path.join(ROOT, lp.strip('/') or '.', 'artigos', 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)
    print(f'indice {lang or "pt"}: {len(posts)} posts')

artigos_index('pt')
for lg in ('en','es'):
    if _LANGS.get(lg): artigos_index(lg)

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

# ads.txt — conta AdSense perito.holanda (pub-6060653582496436)
open(os.path.join(ROOT,'ads.txt'),'w',encoding='utf-8').write('''google.com, pub-6060653582496436, DIRECT, f08c47fec0942fa0
''')
print('ads.txt')

urls = [f'https://{DOM}/'] + [f'https://{DOM}/artigos/'] + \
       [f'https://{DOM}/artigos/{p["slug"]}.html' for p in DISP] + \
       [f'https://{DOM}/{pg}.html' for pg in ['sobre','contato','privacidade','termos']]
for lg in ('en','es'):
    urls += [f'https://{DOM}/{lg}/artigos/'] + \
            [f'https://{DOM}/{lg}/artigos/{s}.html' for s in _LANGS[lg]] + \
            [f'https://{DOM}/{lg}/{s}.html' for s in I18N_PAGES.get(lg,{})] + \
            ([f'https://{DOM}/{lg}/'] if _LANGS[lg] else [])
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for u in urls:
    pr = '1.0' if u.endswith(DOM+'/') else '0.7'
    alts = ''
    if '/artigos/' in u:
        slug = u.rsplit('/',1)[-1].replace('.html','')
        for code, au in art_alternates(slug):
            alts += f'    <xhtml:link rel="alternate" hreflang="{code}" href="{au}"/>\n'
    sm += f'  <url>\n    <loc>{u}</loc>\n{alts}    <lastmod>{DATE}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>{pr}</priority>\n  </url>\n'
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
for p in DISP:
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

_llms_arts = '\n'.join(f'- [{p["title"]}](https://{DOM}/artigos/{p["slug"]}.html): {p["desc"]}' for p in DISP)
_llms_en = ('\n## Articles (English)\n' + '\n'.join(
    f'- [{t["title"]}](https://{DOM}/en/artigos/{s}.html): {t["desc"]}' for s, t in EN.items()) + '\n') if EN else ''
_llms_es = ('\n## Artículos (Español)\n' + '\n'.join(
    f'- [{t["title"]}](https://{DOM}/es/artigos/{s}.html): {t["desc"]}' for s, t in ES.items()) + '\n') if ES else ''
_llms_pags = ''.join(
    f'- [{pg["title"]}](https://{DOM}/{lg}/{s}.html): {pg["desc"]}\n'
    for lg in ('en','es') for s, pg in I18N_PAGES.get(lg, {}).items())
open(os.path.join(ROOT,'llms.txt'),'w',encoding='utf-8').write(f'''# {BRAND}

> Publicação editorial em português sobre SaaS (Software as a Service) e microSaaS: fundamentos do modelo, métricas (MRR, churn, LTV), escolha de ferramentas e software para pequenos negócios.

## Conteúdo
- Artigos fundamentais sobre o modelo SaaS e microSaaS
- Métricas de negócio de software por assinatura
- Guias de escolha e segurança de SaaS pra empresas

## Artigos
{_llms_arts}
{_llms_en}{_llms_es}
## Páginas
- [Sobre](https://{DOM}/sobre.html): Quem escreve o VoipSimples Blog e por que existe.
- [Contato](https://{DOM}/contato.html): Fale com a equipe do VoipSimples Blog.
- [Política de Privacidade](https://{DOM}/privacidade.html): Como o blog trata dados dos leitores.
- [Termos de Uso](https://{DOM}/termos.html): Termos de uso do VoipSimples Blog.
{_llms_pags}## Índices
- Artigos (índice completo): https://{DOM}/artigos/
- Articles (English index): https://{DOM}/en/artigos/
- Artículos (índice español): https://{DOM}/es/artigos/

## URLs
- Home: https://{DOM}/
- Home (EN): https://{DOM}/en/
- Home (ES): https://{DOM}/es/
- Artigos: https://{DOM}/artigos/
- Feed RSS: https://{DOM}/feed.xml
- Sitemap: https://{DOM}/sitemap.xml
''')
print('llms')

# ---------- llms-full.txt: texto integral dos artigos (convencao algo/mavix) ----------
def _strip_html(h):
    t = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\n\s*\n\s*', '\n\n', re.sub(r'[ \t]+', ' ', t)).strip()

_full = f'# {DOM} — conteúdo completo (llms-full)\n\n'
for p in POSTS:
    _full += f'\n---\n\n## {p["title"]}\nSource: https://{DOM}/artigos/{p["slug"]}.html\n\n' \
             f'{p["title"]}\n\n{_strip_html(p["prose"])}\n\n'
    for q, a in p.get('faq', []):
        _full += f'**{q}**\n{a}\n\n'
for lg, D in (('en', EN), ('es', ES)):
    for s, t in D.items():
        _full += f'\n---\n\n## {t["title"]}\nSource: https://{DOM}/{lg}/artigos/{s}.html\n\n' \
                 f'{t["title"]}\n\n{_strip_html(t["prose"])}\n\n'
        for q, a in t.get('faq', []):
            _full += f'**{q}**\n{a}\n\n'
# secoes extras: homes, paginas institucionais, indices e posts orfaos —
# extrai o texto dos arquivos ja escritos em ROOT
_EXTRA_SEC = [
    ('index.html', f'https://{DOM}/'),
    ('sobre.html', f'https://{DOM}/sobre.html'),
    ('contato.html', f'https://{DOM}/contato.html'),
    ('privacidade.html', f'https://{DOM}/privacidade.html'),
    ('termos.html', f'https://{DOM}/termos.html'),
    ('artigos/index.html', f'https://{DOM}/artigos/'),
] + [
    (f'artigos/{p["slug"]}.html', f'https://{DOM}/artigos/{p["slug"]}.html')
    for p in EXTRA
] + [
    (f'{lg}/index.html', f'https://{DOM}/{lg}/')
    for lg in ('en','es') if _LANGS.get(lg)
] + [
    (f'{lg}/artigos/index.html', f'https://{DOM}/{lg}/artigos/')
    for lg in ('en','es') if _LANGS.get(lg)
] + [
    (f'{lg}/{s}.html', f'https://{DOM}/{lg}/{s}.html')
    for lg in ('en','es') for s in I18N_PAGES.get(lg, {})
]
for rel, url in _EXTRA_SEC:
    fp = os.path.join(ROOT, rel.replace('/', os.sep))
    if not os.path.isfile(fp):
        continue
    _h = io.open(fp, encoding='utf-8').read()
    _t = re.search(r'<title>(.*?)</title>', _h, re.S)
    _b = re.search(r'<main[^>]*>(.*?)</main>', _h, re.S)
    _tt = _t.group(1).strip() if _t else url
    _tx = _strip_html(_b.group(1)) if _b else _strip_html(_h)
    _full += f'\n---\n\n## {_tt}\nSource: {url}\n\n{_tx}\n\n'
open(os.path.join(ROOT,'llms-full.txt'),'w',encoding='utf-8').write(_full)
print('llms-full:', len(_full)//1024, 'KB')

# BingSiteAuth.xml — verificacao Bing Webmaster Tools (mesmo codigo conta algo/mavix)
open(os.path.join(ROOT,'BingSiteAuth.xml'),'w',encoding='utf-8').write(
    '<?xml version="1.0"?>\n<users>\n\t<user>7E03C54D7E2A2ABD10771447A97B8AD0</user>\n</users>\n')
print('bingsiteauth')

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
