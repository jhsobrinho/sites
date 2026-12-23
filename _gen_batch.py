# -*- coding: utf-8 -*-
# Gera os 11 posts novos nos 2 sites + cards no blog index + entradas no sitemap
import json, os, sys, io, html
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, r'F:\projetos_novos\sites')
from _postdata import POSTS_ALGO, DATE, DATE_HUMAN
from _postdata_mavix import POSTS_MAVIX

ROOT = r'F:\projetos_novos\sites'

def esc(s):  # para atributos HTML
    return s.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;').replace('>','&gt;')

def faq_html(faq):
    out = ''
    for q,a in faq:
        out += f'''      <details class="faq__item">
        <summary>{q}</summary>
        <p>{a}</p>
      </details>
'''
    return out

def faq_jsonld(faq):
    me = [{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faq]
    return json.dumps({'@context':'https://schema.org','@type':'FAQPage','mainEntity':me},
                      ensure_ascii=False, indent=2)

def jsonld_head(domain, slug, headline, desc, breadcrumb):
    g = {'@context':'https://schema.org','@graph':[
        {'@type':'BlogPosting','@id':f'https://{domain}/blog/{slug}.html#article',
         'headline':headline,'description':desc,'datePublished':DATE,'dateModified':DATE,
         'inLanguage':'pt-BR',
         'author':{'@id':f'https://{domain}/#organization'},
         'publisher':{'@id':f'https://{domain}/#organization'},
         'mainEntityOfPage':f'https://{domain}/blog/{slug}.html',
         'image':f'https://{domain}/assets/img/og-image.png'},
        {'@type':'BreadcrumbList','itemListElement':[
          {'@type':'ListItem','position':1,'name':'Início','item':f'https://{domain}/'},
          {'@type':'ListItem','position':2,'name':'Blog','item':f'https://{domain}/blog/'},
          {'@type':'ListItem','position':3,'name':breadcrumb,'item':f'https://{domain}/blog/{slug}.html'}]}]}
    return json.dumps(g, ensure_ascii=False, indent=2)

# ================= ALGO =================
ALGO_HEAD = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title_tag}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="https://algoritmovivo.com.br/blog/{slug}.html" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#0ea9de" />
  <link rel="icon" type="image/png" sizes="48x48" href="../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Algoritmo Vivo" />
  <meta property="og:title" content="{og_title}" />
  <meta property="og:description" content="{og_desc}" />
  <meta property="og:url" content="https://algoritmovivo.com.br/blog/{slug}.html" />
  <meta property="og:image" content="https://algoritmovivo.com.br/assets/img/og-image.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{og_title}" />
  <meta name="twitter:description" content="{og_desc}" />
  <meta name="twitter:image" content="https://algoritmovivo.com.br/assets/img/og-image.png" />
  <link rel="preload" href="../assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="../assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link href="../assets/css/fonts.css" rel="stylesheet" />
  <link rel="alternate" type="application/rss+xml" title="Blog Algoritmo Vivo" href="https://algoritmovivo.com.br/blog/feed.xml" />
  <link rel="stylesheet" href="../assets/css/style.min.css?v=20261220" />
  <script type="application/ld+json">
{jsonld}
</script>
</head>
<body>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="../" class="brand" aria-label="Algoritmo Vivo — início" title="Algoritmo Vivo — início">
        <img src="../assets/img/logo.png" alt="Logo da Algoritmo Vivo" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="../#solucoes" class="nav__link">Soluções</a></li>
          <li><a href="../blog/" class="nav__link">Blog</a></li>
          <li><a href="../#faq" class="nav__link">Dúvidas</a></li>
          <li><a href="../#contato" class="nav__link">Contato</a></li>
        </ul>
        <span class="nav__lang"><b title="Português">🇧🇷</b><a href="/en/" hreflang="en" title="English" aria-label="English">🇺🇸</a><a href="/es/" hreflang="es" title="Español" aria-label="Español">🇪🇸</a><a href="/it/" hreflang="it" title="Italiano" aria-label="Italiano">🇮🇹</a><a href="/pt/" hreflang="pt-PT" title="Português (Portugal)" aria-label="Português (Portugal)">🇵🇹</a></span>
        <a href="../#contato" class="btn btn--primary nav__cta">Fale com a gente</a>
      </nav>
      <button class="burger" id="burger" aria-label="Abrir menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>
'''

ALGO_MAIN = '''
  <main>
    <section class="page-head">
      <header class="container page-head__inner">
        <nav class="breadcrumb" aria-label="Trilha de navegação">
          <a href="../">Início</a>
          <span class="sep">/</span>
          <a href="./">Blog</a>
          <span class="sep">/</span>
          <span class="current">{breadcrumb}</span>
        </nav>
        <h1>{h1}</h1>
        <header class="article-meta">
          <time datetime="{date}">{date_human}</time>
          <span>{readtime}</span>
        </header>
      </header>
    </section>

    <article class="container article-body">
{prose}
      <h2>Perguntas frequentes</h2>
      <section class="faq">
{faq}      </section>
    </article>

    <section class="section" style="padding-top:0;">
      <div class="container">
        <aside class="servico-cta">
          <p>{cta_text}</p>
          <a href="../lp/whatsapp/" class="btn btn--primary btn--lg">{cta_btn}</a>
        </aside>
                        <nav class="related">
{related}        </nav>
      </div>
    </section>
  </main>
'''

ALGO_TAIL = '''
  <footer class="footer">
    <div class="container footer__inner">
      <div class="footer__brand">
        <img src="../assets/img/logo.png" alt="Logo da Algoritmo Vivo" class="footer__logo" width="44" height="44" loading="lazy" decoding="async" />
        <p>Empresa especializada em automações com IA e sistemas omnichannel. Criadora do sistema Mavix.</p>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Soluções</strong>
        <a href="../solucoes/whatsapp-chatbot.html">Chatbot WhatsApp</a>
        <a href="../solucoes/agentes-de-ia.html">Agentes de IA</a>
        <a href="../solucoes/voicebot.html">Voicebot</a>
        <a href="../solucoes/integracao-erp.html">Integração ERP</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Empresa</strong>
        <a href="../blog/">Blog</a>
        <a href="../#o-que-fazemos">O que fazemos</a>
        <a href="../#contato">Contato</a>
        <a href="../privacidade.html">Privacidade</a>
        <a href="../calculadora.html">Calculadora</a>
        <a href="../live/">Mavix Live</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Ferramentas</strong>
        <a href="../ferramentas/gerador-de-link-whatsapp/">Gerador de link WhatsApp</a>
        <a href="../ferramentas/gerador-de-qr-code-whatsapp/">Gerador de QR code</a>
        <a href="../ferramentas/gerador-de-mensagem-de-cobranca/">Mensagem de cobrança</a>
        <a href="../ferramentas/mensagens-prontas-whatsapp/">Mensagens prontas</a>
        <a href="../ferramentas/gerador-de-mensagem-de-confirmacao/">Confirmação de consulta</a>
        <a href="../ferramentas/calculadora-de-inadimplencia/">Calculadora de inadimplência</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Contato</strong>
        <a href="mailto:contato@algoritmovivo.com.br">contato@algoritmovivo.com.br</a>
        <a href="https://wa.me/5598996157203" target="_blank" rel="noopener">(98) 99615-7203</a>
        <a href="https://www.instagram.com/mavixtecnologia/" target="_blank" rel="noopener">Instagram</a>
      </div>
    </div>
    <div class="footer__bar">
      <div class="container footer__bar-inner">
        <span>© 2026 Algoritmo Vivo Ltda · CNPJ 58.647.562/0001-01</span>
        <span class="footer__nap">Av. Um, Qd. 29, Nº 21 — Residencial Pinheiros, São Luís - MA, 65064-421 · (98) 99615-7203</span>
        <span class="footer__lang"><b>🇧🇷 Português</b> · <a href="/en/" hreflang="en">🇺🇸 English</a> · <a href="/es/" hreflang="es">🇪🇸 Español</a> · <a href="/it/" hreflang="it">🇮🇹 Italiano</a> · <a href="/pt/" hreflang="pt-PT">🇵🇹 Português (PT)</a></span>
        <span>Feito com 💚 em São Luís - MA</span>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/5598996157203" target="_blank" rel="noopener" class="whatsapp-float" aria-label="Falar no WhatsApp" title="Falar no WhatsApp">
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.4.4-.5.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
  </a>

  <aside class="cookie-banner" id="cookie-banner" hidden>
    <div class="cookie-banner__inner">
      <p>🍪 Usamos cookies para medir acessos e melhorar o site, em conformidade com a LGPD. Veja nossa <a href="../privacidade.html">Política de Privacidade</a>.</p>
      <div class="cookie-banner__actions">
        <button class="btn btn--ghost" id="cookie-reject">Recusar</button>
        <button class="btn btn--primary" id="cookie-accept">Aceitar</button>
      </div>
    </div>
  </aside>

  <script>!function(w,d,s,u){if(w.oaiq)return;var q=function(){q.q.push(arguments)};q.q=[];w.oaiq=q;var j=d.createElement(s);j.async=1;j.src=u;var f=d.getElementsByTagName(s)[0];f.parentNode.insertBefore(j,f);}(window,document,"script","https://bzrcdn.openai.com/sdk/oaiq.min.js");oaiq("init",{pixelId:"4EchFnQuSPkStQP58Qtx2H",debug:false});</script>
  <script>
    window.MAVI_TRACKING = { gtmId: '', ga4Id: 'G-3VN01CWXJ0' };
  </script>
  <script src="../assets/js/tracking.min.js?v=20261220" defer></script>
  <script src="../assets/js/cookies.min.js?v=20261220" defer></script>
  <script src="../assets/js/main.min.js?v=20261221" defer></script>

<script type="application/ld+json">
{faqjson}
</script>
</body>
</html>
'''

# ================= MAVIX =================
MAVIX_HEAD = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title_tag}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="https://mavix-ai.com.br/blog/{slug}.html" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#101418" />
  <link rel="icon" type="image/png" sizes="48x48" href="../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png" />
  <meta name="google-site-verification" content="google3a3bd6ad4b521e66" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Mavi" />
  <meta property="og:title" content="{og_title}" />
  <meta property="og:description" content="{og_desc}" />
  <meta property="og:url" content="https://mavix-ai.com.br/blog/{slug}.html" />
  <meta property="og:image" content="https://mavix-ai.com.br/assets/img/og-image.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{og_title}" />
  <meta name="twitter:description" content="{og_desc}" />
  <meta name="twitter:image" content="https://mavix-ai.com.br/assets/img/og-image.png" />
  <link rel="preconnect" href="https://www.googletagmanager.com" />
  <link rel="preload" href="../assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="../assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link href="../assets/css/fonts.css?v=20261222" rel="stylesheet" />
  <link rel="alternate" type="application/rss+xml" title="Blog Mavi" href="https://mavix-ai.com.br/blog/feed.xml" />
  <link rel="stylesheet" href="../assets/css/style.min.css?v=20261222" />
  <script type="application/ld+json">
{jsonld}
</script>
</head>
<body>

  <nav class="topbar">
    <div class="container topbar__inner">
      <nav class="topbar__links">
        <a href="../#contato">Acesso gestor</a>
        <a href="../#contato">Acesso agente</a>
        <a href="../#contato">Fatura</a>
      </nav>
    </div>
  </nav>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="../" class="brand" aria-label="Mavi — início" title="Mavi — início">
        <img src="../assets/img/logo.png" alt="Logo da Mavi" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="../#solucoes" class="nav__link">Soluções</a></li>
          <li><a href="../#crm" class="nav__link">CRM</a></li>
          <li><a href="./" class="nav__link">Blog</a></li>
          <li><a href="../#contato" class="nav__link">Contato</a></li>
        </ul>
        <a href="../#contato" class="btn btn--primary nav__cta">Fale com a gente</a>
      </nav>
      <button class="burger" id="burger" aria-label="Abrir menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>
'''

MAVIX_MAIN = '''
  <main>
    <section class="page-head">
      <header class="container page-head__inner">
        <nav class="breadcrumb" aria-label="Trilha de navegação">
          <a href="../">Início</a>
          <span class="sep">/</span>
          <a href="./">Blog</a>
          <span class="sep">/</span>
          <span class="current">{breadcrumb}</span>
        </nav>
        <h1>{h1}</h1>
        <header class="article-meta">
          <time datetime="{date}">{date_human}</time>
          <span>{readtime}</span>
        </header>
      </header>
    </section>

    <section class="section">
      <div class="container">
        <article class="servico-prose">
{prose}
      <h2>Perguntas frequentes</h2>
      <section class="faq">
{faq}      </section>
        </article>
      </div>
    </section>
  </main>
'''

MAVIX_TAIL = '''
  <footer class="footer">
    <div class="container footer__inner">
      <div class="footer__brand">
        <img src="../assets/img/logo.png" alt="Logo da Mavi" class="footer__logo" width="44" height="44" loading="lazy" decoding="async" />
        <p>Plataforma de atendimento com IA e omnichannel para empresas que querem vender mais e atender melhor.</p>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Soluções</strong>
        <a href="../solucoes/agente-de-ia.html">Agente de IA</a>
        <a href="../solucoes/whatsapp-chatbot.html">WhatsApp + ChatBot</a>
        <a href="../solucoes/crm-embarcado.html">CRM embarcado</a>
        <a href="../solucoes/plataforma-omnichannel.html">Omnichannel</a>
        <a href="../solucoes/voicebot.html">Voicebot</a>
        <a href="../solucoes/telefonia-voip.html">Telefonia VoIP</a>
        <a href="../solucoes/integracao-erp.html">Integração ERP</a>
        <a href="../solucoes/sistemas-clinicas.html">Sistemas de clínicas</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Institucional</strong>
        <a href="../#quem-somos">Quem somos</a>
        <a href="./">Blog</a>
        <a href="../privacidade.html">Privacidade</a>
        <a href="../calculadora.html">Calculadora</a>
        <a href="../live/">Mavix Live</a>
        <a href="../termos-uso.html">Termos de uso</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Ferramentas</strong>
        <a href="../ferramentas/gerador-de-link-whatsapp/">Gerador de link WhatsApp</a>
        <a href="../ferramentas/gerador-de-qr-code-whatsapp/">Gerador de QR code</a>
        <a href="../ferramentas/gerador-de-mensagem-de-cobranca/">Mensagem de cobrança</a>
        <a href="../ferramentas/mensagens-prontas-whatsapp/">Mensagens prontas</a>
        <a href="../ferramentas/gerador-de-mensagem-de-confirmacao/">Confirmação de consulta</a>
        <a href="../ferramentas/calculadora-de-inadimplencia/">Calculadora de inadimplência</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Contato</strong>
        <a href="mailto:contato@algoritmovivo.com.br">contato@algoritmovivo.com.br</a>
        <a href="https://wa.me/5598996157203" target="_blank" rel="noopener">(98) 99615-7203</a>
      </div>
    </div>
    <div class="footer__bar">
      <div class="container footer__bar-inner">
        <span>© 2026 Mavi · CNPJ 58.647.562/0001-01 · Todos os direitos reservados.</span>
        <span class="footer__nap">Av. Um, Qd. 29, Nº 21 — Residencial Pinheiros, São Luís - MA, 65064-421 · (98) 99615-7203</span>
        <span>Feito com 💚 por <a href="https://algoritmovivo.com.br" target="_blank" rel="noopener">Algoritmo Vivo</a></span>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/5598996157203" target="_blank" rel="noopener" class="whatsapp-float" aria-label="Falar no WhatsApp" title="Falar no WhatsApp">
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.4.4-.5.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
  </a>

  <aside class="cookie-banner" id="cookie-banner" hidden>
    <div class="cookie-banner__inner">
      <p>🍪 Usamos cookies para medir acessos e melhorar o site, em conformidade com a LGPD. Veja nossa <a href="../privacidade.html">Política de Privacidade</a>.</p>
      <div class="cookie-banner__actions">
        <button class="btn btn--ghost" id="cookie-reject">Recusar</button>
        <button class="btn btn--primary" id="cookie-accept">Aceitar</button>
      </div>
    </div>
  </aside>

  <script>
    window.MAVI_TRACKING = { gtmId: '', ga4Id: 'G-R67S4S8V2M' };
  </script>
  <script src="../assets/js/tracking.min.js?v=20261222" defer></script>
  <script src="../assets/js/cookies.min.js?v=20261222" defer></script>
  <script src="../assets/js/main.min.js?v=20261221" defer></script>

<script type="application/ld+json">
{faqjson}
</script>
</body>
</html>
'''

def card_html(p):
    return f'''<a class="post-card" href="{p['slug']}.html">
            <span class="post-card__tag">{p['tag']}</span>
            <h2>{p['title']}</h2>
            <p>{p['desc']}</p>
            <span class="post-card__meta">{DATE_HUMAN} · {p['readtime']}</span>
          </a>'''

# ---- gerar ALGO ----
for p in POSTS_ALGO:
    html_doc = (ALGO_HEAD.format(
        title_tag=p['title_tag'], desc=esc(p['desc']), slug=p['slug'],
        og_title=esc(p['title']), og_desc=esc(p['desc']),
        jsonld=jsonld_head('algoritmovivo.com.br', p['slug'], p['title'], p['desc'], p['breadcrumb']))
      + ALGO_MAIN.format(
        breadcrumb=p['breadcrumb'], h1=p['title'], date=DATE, date_human=DATE_HUMAN,
        readtime=p['readtime'], prose=p['prose'], faq=faq_html(p['faq']),
        cta_text=p['cta'][0], cta_btn=p['cta'][1],
        related=''.join(f'          <a class="related__link" href="{u}"><b>{t}</b><small>{d}</small></a>\n' for u,t,d in p['related']))
      + ALGO_TAIL.replace('{faqjson}', faq_jsonld(p['faq'])))
    path = os.path.join(ROOT, 'algoritmovivo', 'public', 'blog', p['slug']+'.html')
    open(path,'w',encoding='utf-8').write(html_doc)
    print('algo:', p['slug'])

# ---- gerar MAVIX ----
for p in POSTS_MAVIX:
    html_doc = (MAVIX_HEAD.format(
        title_tag=p['title_tag'], desc=esc(p['desc']), slug=p['slug'],
        og_title=esc(p['title']), og_desc=esc(p['desc']),
        jsonld=jsonld_head('mavix-ai.com.br', p['slug'], p['title'], p['desc'], p['breadcrumb']))
      + MAVIX_MAIN.format(
        breadcrumb=p['breadcrumb'], h1=p['title'], date=DATE, date_human=DATE_HUMAN,
        readtime=p['readtime'], prose=p['prose'], faq=faq_html(p['faq']))
      + MAVIX_TAIL.replace('{faqjson}', faq_jsonld(p['faq'])))
    path = os.path.join(ROOT, 'mavix', 'public', 'blog', p['slug']+'.html')
    open(path,'w',encoding='utf-8').write(html_doc)
    print('mavix:', p['slug'])

# ---- blog index: insere cards no topo (novos primeiro) ----
for site, posts in [('algoritmovivo',POSTS_ALGO), ('mavix',POSTS_MAVIX)]:
    idx = os.path.join(ROOT, site, 'public', 'blog', 'index.html')
    s = open(idx, encoding='utf-8').read()
    cards = '\n          '.join(card_html(p) for p in posts)
    # insere antes do primeiro post-card existente
    anchor = '<a class="post-card"'
    i = s.find(anchor)
    s = s[:i] + cards + '\n          ' + s[i:]
    open(idx,'w',encoding='utf-8').write(s)
    print(site, 'index: +', len(posts), 'cards')

# ---- sitemaps ----
for site, posts, dom in [('algoritmovivo',POSTS_ALGO,'algoritmovivo.com.br'),
                          ('mavix',POSTS_MAVIX,'mavix-ai.com.br')]:
    sm = os.path.join(ROOT, site, 'public', 'sitemap.xml')
    s = open(sm, encoding='utf-8').read()
    entries = ''.join(f'''  <url>
    <loc>https://{dom}/blog/{p['slug']}.html</loc>
    <lastmod>{DATE}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
''' for p in posts)
    s = s.replace('</urlset>', entries + '</urlset>')
    open(sm,'w',encoding='utf-8').write(s)
    print(site, 'sitemap: +', len(posts), 'urls')
print('DONE')
