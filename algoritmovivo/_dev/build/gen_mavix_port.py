# -*- coding: utf-8 -*-
# gen_mavix_port.py — gera posts/solucoes portados pro mavix-ai.com.br
# Copy REESCRITA (nao copia o algo) pra evitar conteudo duplicado entre dominios.
# Uso: python gen_mavix_port.py
import io, os

OUT_BLOG = r"F:\projetos_novos\sites\mavix\public\blog"
OUT_SOL = r"F:\projetos_novos\sites\mavix\public\solucoes"
DATE = "22 de dezembro de 2026"
DATE_ISO = "2026-12-22"
SITE = "https://mavix-ai.com.br"

BLOG_SHELL = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — Blog Mavi</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{site}/blog/{slug}.html" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#101418" />
  <link rel="icon" type="image/png" sizes="48x48" href="../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png" />
  <meta name="google-site-verification" content="google3a3bd6ad4b521e66" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Mavi" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{site}/blog/{slug}.html" />
  <meta property="og:image" content="{site}/assets/img/og-image.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preconnect" href="https://www.googletagmanager.com" />
  <link rel="preload" href="../assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="../assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link href="../assets/css/fonts.css" rel="stylesheet" />
  <link rel="alternate" type="application/rss+xml" title="Blog Mavi" href="{site}/blog/feed.xml" />
  <link rel="stylesheet" href="../assets/css/style.min.css" />
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "BlogPosting",
        "@id": "{site}/blog/{slug}.html#article",
        "headline": "{title}",
        "description": "{desc}",
        "datePublished": "{date_iso}",
        "dateModified": "{date_iso}",
        "inLanguage": "pt-BR",
        "author": {{ "@id": "{site}/#organization" }},
        "publisher": {{ "@id": "{site}/#organization" }},
        "mainEntityOfPage": "{site}/blog/{slug}.html",
        "image": "{site}/assets/img/og-image.png"
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Início", "item": "{site}/" }},
          {{ "@type": "ListItem", "position": 2, "name": "Blog", "item": "{site}/blog/" }},
          {{ "@type": "ListItem", "position": 3, "name": "{crumb}", "item": "{site}/blog/{slug}.html" }}
        ]
      }}
    ]
  }}
  </script>
   <script>!function(w,d,s,u){{if(w.oaiq)return;var q=function(){{q.q.push(arguments)}};q.q=[];w.oaiq=q;var j=d.createElement(s);j.async=1;j.src=u;var f=d.getElementsByTagName(s)[0];f.parentNode.insertBefore(j,f);}}(window,document,"script","https://bzrcdn.openai.com/sdk/oaiq.min.js");oaiq("init",{{pixelId:"4EchFnQuSPkStQP58Qtx2H",debug:false}});</script>
</head>
<body>

  <div class="topbar">
    <div class="container topbar__inner">
      <div class="topbar__links">
        <a href="../index.html#contato">Acesso gestor</a>
        <a href="../index.html#contato">Acesso agente</a>
        <a href="../index.html#contato">Fatura</a>
      </div>
    </div>
  </div>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="../index.html" class="brand" aria-label="Mavi — início">
        <img src="../assets/img/logo.png" alt="Logo da Mavi" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="../index.html#solucoes" class="nav__link">Soluções</a></li>
          <li><a href="../index.html#crm" class="nav__link">CRM</a></li>
          <li><a href="./" class="nav__link">Blog</a></li>
          <li><a href="../index.html#contato" class="nav__link">Contato</a></li>
        </ul>
        <a href="../index.html#contato" class="btn btn--primary nav__cta">Fale com a gente</a>
      </nav>
      <button class="burger" id="burger" aria-label="Abrir menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>

  <main>
    <section class="page-head">
      <div class="container page-head__inner">
        <nav class="breadcrumb" aria-label="Trilha de navegação">
          <a href="../index.html">Início</a>
          <span class="sep">/</span>
          <a href="./">Blog</a>
          <span class="sep">/</span>
          <span class="current">{crumb}</span>
        </nav>
        <h1>{h1}</h1>
        <div class="article-meta">
          <span>{date}</span>
          <span>{read} min de leitura</span>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="servico-prose">
{body}
          <p style="border-left:3px solid var(--teal); padding:14px 18px; background:var(--paper-soft); border-radius:10px; font-size:14px;"><b>Sobre a Mavi</b> — plataforma de atendimento com IA e omnichannel criada pela <a href="https://algoritmovivo.com.br">Algoritmo Vivo</a> — de São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
          <div class="related">
{related}
          </div>
        </div>
      </div>
    </section>
  </main>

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
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Institucional</strong>
        <a href="../index.html#quem-somos">Quem somos</a>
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
        <span>Feito com 💚 por <a href="https://algoritmovivo.com.br" target="_blank" rel="noopener">Algoritmo Vivo</a></span>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/5598996157203" target="_blank" rel="noopener" class="whatsapp-float" aria-label="Falar no WhatsApp">
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.4.4-.5.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
  </a>

  <div class="cookie-banner" id="cookie-banner" hidden>
    <div class="cookie-banner__inner">
      <p>🍪 Usamos cookies para medir acessos e melhorar o site, em conformidade com a LGPD. Veja nossa <a href="../privacidade.html">Política de Privacidade</a>.</p>
      <div class="cookie-banner__actions">
        <button class="btn btn--ghost" id="cookie-reject">Recusar</button>
        <button class="btn btn--primary" id="cookie-accept">Aceitar</button>
      </div>
    </div>
  </div>

  <script>
    window.MAVI_TRACKING = {{ gtmId: '', ga4Id: 'G-R67S4S8V2M' }};
  </script>
  <script src="../assets/js/tracking.min.js" defer></script>
  <script src="../assets/js/cookies.min.js" defer></script>
  <script src="../assets/js/main.min.js?v=20261221" defer></script>
</body>
</html>
"""

SOL_SHELL = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — Mavi</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{site}/solucoes/{slug}.html" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#101418" />
  <link rel="icon" type="image/png" sizes="48x48" href="../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png" />
  <meta name="google-site-verification" content="google3a3bd6ad4b521e66" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Mavi" />
  <meta property="og:title" content="{title} — Mavi" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{site}/solucoes/{slug}.html" />
  <meta property="og:image" content="{site}/assets/img/og-image.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preconnect" href="https://www.googletagmanager.com" />
  <link rel="preload" href="../assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="../assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link href="../assets/css/fonts.css" rel="stylesheet" />
  <link rel="stylesheet" href="../assets/css/style.min.css" />
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "Service",
        "@id": "{site}/solucoes/{slug}.html#service",
        "name": "{name}",
        "serviceType": "{svc_type}",
        "description": "{desc}",
        "provider": {{ "@id": "{site}/#organization" }},
        "areaServed": {{ "@type": "Country", "name": "Brasil" }},
        "url": "{site}/solucoes/{slug}.html"
      }},
      {{
        "@type": "WebPage",
        "@id": "{site}/solucoes/{slug}.html#webpage",
        "url": "{site}/solucoes/{slug}.html",
        "name": "{title}",
        "inLanguage": "pt-BR"
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Início", "item": "{site}/" }},
          {{ "@type": "ListItem", "position": 2, "name": "Soluções", "item": "{site}/#solucoes" }},
          {{ "@type": "ListItem", "position": 3, "name": "{crumb}", "item": "{site}/solucoes/{slug}.html" }}
        ]
      }}
    ]
  }}
  </script>
   <script>!function(w,d,s,u){{if(w.oaiq)return;var q=function(){{q.q.push(arguments)}};q.q=[];w.oaiq=q;var j=d.createElement(s);j.async=1;j.src=u;var f=d.getElementsByTagName(s)[0];f.parentNode.insertBefore(j,f);}}(window,document,"script","https://bzrcdn.openai.com/sdk/oaiq.min.js");oaiq("init",{{pixelId:"4EchFnQuSPkStQP58Qtx2H",debug:false}});</script>
</head>
<body>

  <div class="topbar">
    <div class="container topbar__inner">
      <div class="topbar__links">
        <a href="../index.html#contato">Acesso gestor</a>
        <a href="../index.html#contato">Acesso agente</a>
        <a href="../index.html#contato">Fatura</a>
      </div>
    </div>
  </div>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="../index.html" class="brand" aria-label="Mavi — início">
        <img src="../assets/img/logo.png" alt="Logo da Mavi" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="../index.html#solucoes" class="nav__link">Soluções</a></li>
          <li><a href="../index.html#crm" class="nav__link">CRM</a></li>
          <li><a href="../index.html#copilot" class="nav__link">Copilot</a></li>
          <li><a href="../index.html#contato" class="nav__link">Contato</a></li>
        </ul>
        <a href="../index.html#contato" class="btn btn--primary nav__cta">Fale com a gente</a>
      </nav>
      <button class="burger" id="burger" aria-label="Abrir menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>

  <main>
    <section class="page-head">
      <div class="container page-head__inner">
        <nav class="breadcrumb" aria-label="Trilha de navegação">
          <a href="../index.html">Início</a>
          <span class="sep">/</span>
          <a href="../index.html#solucoes">Soluções</a>
          <span class="sep">/</span>
          <span class="current">{crumb}</span>
        </nav>
        <h1>{h1}</h1>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="servico-prose">
{body}
        </div>

        <div class="related">
{related}
        </div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="container footer__inner">
      <div class="footer__brand">
        <img src="../assets/img/logo.png" alt="Logo da Mavi" class="footer__logo" width="44" height="44" loading="lazy" decoding="async" />
        <p>Plataforma de atendimento com IA e omnichannel para empresas que querem vender mais e atender melhor.</p>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Soluções</strong>
        <a href="agente-de-ia.html">Agente de IA</a>
        <a href="whatsapp-chatbot.html">WhatsApp + ChatBot</a>
        <a href="crm-embarcado.html">CRM embarcado</a>
        <a href="plataforma-omnichannel.html">Omnichannel</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Institucional</strong>
        <a href="../index.html#quem-somos">Quem somos</a>
        <a href="../index.html#contato">Contato</a>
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
        <span>Feito com 💚 por <a href="https://algoritmovivo.com.br" target="_blank" rel="noopener">Algoritmo Vivo</a></span>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/5598996157203" target="_blank" rel="noopener" class="whatsapp-float" aria-label="Falar no WhatsApp">
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.4.4-.5.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
  </a>

  <div class="cookie-banner" id="cookie-banner" hidden>
    <div class="cookie-banner__inner">
      <p>🍪 Usamos cookies para medir acessos e melhorar o site, em conformidade com a LGPD. Veja nossa <a href="../privacidade.html">Política de Privacidade</a>.</p>
      <div class="cookie-banner__actions">
        <button class="btn btn--ghost" id="cookie-reject">Recusar</button>
        <button class="btn btn--primary" id="cookie-accept">Aceitar</button>
      </div>
    </div>
  </div>

  <script>
    window.MAVI_TRACKING = {{ gtmId: '', ga4Id: 'G-R67S4S8V2M' }};
  </script>
  <script src="../assets/js/tracking.min.js" defer></script>
  <script src="../assets/js/cookies.min.js" defer></script>
  <script src="../assets/js/main.min.js?v=20261221" defer></script>
</body>
</html>
"""

def rel(items):
    return "\n".join(
        '            <a class="related__link" href="{0}"><b>{1}</b><small>{2}</small></a>'.format(*i)
        for i in items
    )

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("  ", path)

def emit_blog(p):
    html = BLOG_SHELL.format(
        site=SITE, slug=p["slug"], title=p["title"], desc=p["desc"],
        crumb=p["crumb"], h1=p["h1"], date=DATE, date_iso=DATE_ISO,
        read=p.get("read", 5), body=p["body"], related=rel(p["related"]),
    )
    write(os.path.join(OUT_BLOG, p["slug"] + ".html"), html)

def emit_sol(p):
    html = SOL_SHELL.format(
        site=SITE, slug=p["slug"], title=p["title"], desc=p["desc"],
        name=p["name"], svc_type=p["svc_type"], crumb=p["crumb"], h1=p["h1"],
        body=p["body"], related=rel(p["related"]),
    )
    write(os.path.join(OUT_SOL, p["slug"] + ".html"), html)

# ------------------------------------------------------------------
# Conteúdo — copy reescrita (mesmo tema/keyword do algo, outras palavras)
# ------------------------------------------------------------------

SOLUCOES = [
    {
        "slug": "voicebot",
        "name": "Voicebot com IA",
        "svc_type": "Atendimento telefônico automatizado com inteligência artificial",
        "title": "Voicebot com IA: telefone que atende sozinho, 24h",
        "desc": "Voicebot com inteligência artificial que atende ligações, entende o que o cliente quer e resolve — ou transfere com contexto pro time. Sem URA de menu.",
        "crumb": "Voicebot",
        "h1": "Voicebot com IA — o telefone que atende sozinho",
        "body": """          <p>Cliente liga, a IA atende na primeira chamada, entende o pedido em linguagem natural e resolve: informa status, agenda, confirma dados ou encaminha pro humano certo <strong>já com o contexto da conversa</strong>. Nada de "digite 1 para vendas".</p>
          <h2>O que o voicebot faz</h2>
          <ul>
            <li><b>Atende 24h:</b> madrugada, feriado e horário de pico sem fila de espera.</li>
            <li><b>Entende fala natural:</b> o cliente fala normal — sem decorar opções de menu.</li>
            <li><b>Resolve de verdade:</b> consulta pedido, confirma consulta, registra protocolo, agenda retorno.</li>
            <li><b>Transfere com contexto:</b> quando precisa de gente, o atendente já recebe o resumo do que foi falado.</li>
            <li><b>Integra com a central:</b> a mesma base de conhecimento do WhatsApp — resposta igual em qualquer canal.</li>
          </ul>
          <h2>Pra quem ainda depende de telefone</h2>
          <p>Clínica com confirmação por ligação, provedor com suporte por telefone, loja com central de pedidos — todo volume repetitivo que hoje ocupa uma pessoa o dia inteiro o voicebot absorve. E ligação atendida em 1 toque converte muito mais que caixa postal.</p>
          <div class="servico-cta">
            <p>Telefone atendido <b>no primeiro toque</b>, a qualquer hora.</p>
            <a href="../index.html#contato" class="btn btn--primary btn--lg">Quero ouvir uma demonstração</a>
          </div>""",
        "related": [
            ("agente-de-ia.html", "Agente de IA", "A mesma IA no WhatsApp"),
            ("plataforma-omnichannel.html", "Plataforma Omnichannel", "Voz + texto na mesma fila"),
            ("whatsapp-chatbot.html", "WhatsApp + ChatBot", "O canal onde o cliente já está"),
        ],
    },
    {
        "slug": "telefonia-voip",
        "name": "Telefonia VoIP e PABX virtual",
        "svc_type": "Telefonia em nuvem para empresas",
        "title": "Telefonia VoIP e PABX virtual sem aparelho caro",
        "desc": "PABX virtual e telefonia VoIP: ramais no celular e no computador, gravação de chamadas, relatórios — sem central física nem fio novo.",
        "crumb": "Telefonia VoIP",
        "h1": "Telefonia VoIP — sua empresa com PABX de verdade, sem central física",
        "body": """          <p>PABX virtual é a central telefônica que mora na nuvem: ramais funcionam no celular, no computador ou no telefone IP que você já tem. Sem equipamento proprietário, sem fio puxado, sem contrato de manutenção de central.</p>
          <h2>O que entra no pacote</h2>
          <ul>
            <li><b>Ramais em qualquer lugar:</b> atenda o ramal da empresa pelo app, de casa ou da rua.</li>
            <li><b>Número fixo da empresa:</b> portabilidade do seu número atual ou DDD novo em qualquer cidade.</li>
            <li><b>Gravação e relatórios:</b> cada ligação registrada — treinamento e disputa resolvidos com prova.</li>
            <li><b>URA inteligente + voicebot:</b> fila com opções ou a IA que já entende o pedido — você escolhe.</li>
            <li><b>Custo previsível:</b> mensalidade por ramal, sem surpresa de conta.</li>
          </ul>
          <h2>VoIP + WhatsApp = central completa</h2>
          <p>A Mavi junta as ligações na mesma caixa de entrada das mensagens: o atendente vê o histórico do cliente — ligou ontem, mandou WhatsApp hoje — num só lugar. Telefonia deixa de ser um mundo separado do atendimento digital.</p>
          <div class="servico-cta">
            <p>PABX de verdade <b>sem comprar central</b>.</p>
            <a href="../index.html#contato" class="btn btn--primary btn--lg">Pedir proposta de telefonia</a>
          </div>""",
        "related": [
            ("voicebot.html", "Voicebot", "A IA que atende a ligação"),
            ("plataforma-omnichannel.html", "Plataforma Omnichannel", "Ligação + mensagem na mesma fila"),
            ("crm-embarcado.html", "CRM embarcado", "Cada ligação vira histórico"),
        ],
    },
    {
        "slug": "integracao-erp",
        "name": "Integração com ERP e sistemas",
        "svc_type": "Integração de sistemas e automação de dados",
        "title": "Integração com ERP: seu sistema conversando com o WhatsApp",
        "desc": "A Mavi conecta seu ERP, sistema de clínica ou software de gestão ao atendimento: pedido, agenda e cadastro consultados e atualizados na conversa.",
        "crumb": "Integração ERP",
        "h1": "Integração com ERP — o atendimento que enxerga seu sistema",
        "body": """          <p>Chatbot que só responde FAQ é metade do trabalho. A parte que vale dinheiro é quando a IA <strong>consulta e atualiza o sistema de verdade</strong>: status do pedido no ERP, horário livre na agenda da clínica, cadastro do cliente, boleto em aberto.</p>
          <h2>O que a integração destrava</h2>
          <ul>
            <li><b>"Cadê meu pedido?" respondido sozinho:</b> a IA consulta o ERP e responde o status real, na hora.</li>
            <li><b>Agendamento que grava na agenda:</b> cliente marca no WhatsApp, cai direto no sistema da clínica.</li>
            <li><b>Cobrança com dado real:</b> segunda via e régua de cobrança lidos do financeiro — sem planilha paralela.</li>
            <li><b>Cadastro sem redigitação:</b> o que o cliente informa na conversa alimenta o cadastro.</li>
            <li><b>Sem trocar de sistema:</b> integramos com o ERP/gestão que você já usa — via API, webhook ou banco.</li>
          </ul>
          <h2>Como funciona na prática</h2>
          <p>Mapeamos as consultas e ações mais repetidas do seu atendimento, conectamos a Mavi ao sistema (API oficial, webhook ou integração direta) e a IA passa a operar em cima do dado real — com log de tudo que leu e escreveu.</p>
          <div class="servico-cta">
            <p>Atendimento que <b>consulta o sistema</b>, não só conversa.</p>
            <a href="../index.html#contato" class="btn btn--primary btn--lg">Quero integrar meu sistema</a>
          </div>""",
        "related": [
            ("agente-de-ia.html", "Agente de IA", "A IA que opera no sistema"),
            ("sistemas-clinicas.html", "Sistemas de clínicas", "Agenda e paciente integrados"),
            ("whatsapp-chatbot.html", "WhatsApp + ChatBot", "A conversa com dado real"),
        ],
    },
    {
        "slug": "sistemas-clinicas",
        "name": "Sistemas para clínicas",
        "svc_type": "Agendamento e atendimento automatizado para clínicas",
        "title": "Sistema para clínica: agenda cheia e menos falta",
        "desc": "Automação para clínicas: confirmação automática de consulta, remarcação por WhatsApp, lista de espera e lembrete de retorno — no sistema que você já usa.",
        "crumb": "Sistemas de clínicas",
        "h1": "Automação para clínicas — agenda cheia, menos no-show",
        "body": """          <p>O problema da clínica quase nunca é falta de paciente — é agenda furada: quem marca e não vem, quem desmarca em cima da hora, quem some do retorno. A Mavi ataca os três com automação no WhatsApp, <strong>integrada ao sistema de gestão que a clínica já tem</strong>.</p>
          <h2>O que roda automático</h2>
          <ul>
            <li><b>Confirmação ativa D-2/D-1:</b> paciente responde 1 pra confirmar, 2 pra remarcar — a agenda já sabe antes do dia.</li>
            <li><b>Remarcação no WhatsApp:</b> paciente troca de horário sem ligar pra recepção.</li>
            <li><b>Lista de espera:</b> vaga cancelada é oferecida automaticamente pra quem estava esperando.</li>
            <li><b>Lembrete de retorno:</b> paciente que precisa voltar recebe o aviso na janela certa.</li>
            <li><b>Instruções de preparo:</b> jejum, documento, convênio — tudo enviado na véspera.</li>
          </ul>
          <h2>A recepção para de ligar</h2>
          <p>Em vez de 40 ligações por dia confirmando consulta, a recepção olha a agenda já confirmada — e só fala com quem realmente precisa. Clínicas que confirmam ativamente cortam o no-show pela metade e lotam a lista de espera.</p>
          <div class="servico-cta">
            <p>Menos falta, <b>agenda mais cheia</b>.</p>
            <a href="../lp/whatsapp/clinicas/" class="btn btn--primary btn--lg">Ver a automação pra clínicas</a>
          </div>""",
        "related": [
            ("integracao-erp.html", "Integração ERP", "Conecta no sistema da clínica"),
            ("agente-de-ia.html", "Agente de IA", "A recepção que nunca dorme"),
            ("../blog/ia-para-clinicas.html", "IA para clínicas", "O cenário completo no blog"),
        ],
    },
]
POSTS = []

POSTS = [
    {
        "slug": "agente-de-ia-atendimento",
        "tag": "IA",
        "crumb": "Agente de IA",
        "title": "Agente de IA no atendimento: o que ele resolve sozinho e o que passa pra equipe",
        "desc": "Agente de IA não é autoresponder: ele entende contexto, consulta sistema e decide quando chamar um humano. Veja o que já roda automático.",
        "h1": "Agente de IA no atendimento: o que já dá pra delegar",
        "read": 6,
        "body": """          <p>Autoresponder repete um texto. Um <strong>agente de IA</strong> lê a conversa, entende a intenção, consulta os dados da empresa e decide o próximo passo — inclusive quando é hora de chamar uma pessoa. É a diferença entre um menu automático e um funcionário digital.</p>
          <h2>O que a IA já resolve sozinha</h2>
          <ul>
            <li><b>Primeira resposta instantânea:</b> ninguém espera — nem às 3 da manhã.</li>
            <li><b>Perguntas frequentes com contexto:</b> preço, horário, endereço, status — respondidas com o dado certo, não com texto fixo.</li>
            <li><b>Qualificação de lead:</b> coleta nome, necessidade e urgência antes de passar pro vendedor.</li>
            <li><b>Agendamento e confirmação:</b> marca, remarca e confirma direto na agenda.</li>
            <li><b>Cobrança e segunda via:</b> lembra, negocia e manda o documento.</li>
          </ul>
          <h2>O que continua com humano</h2>
          <ul>
            <li>Negociação de valor, condição especial e fechamento complexo.</li>
            <li>Cliente irritado ou situação sensível — a IA detecta o tom e escala.</li>
            <li>Pedidos fora do escopo treinado — ela admite que não sabe e transfere.</li>
          </ul>
          <h2>A regra de ouro</h2>
          <p>A transferência é o ponto-chave: quando passa pro humano, o atendente recebe o <b>resumo completo</b> — quem é, o que pediu, o que já foi dito. O cliente nunca repete a história. É isso que separa uma IA boa de um robô irritante.</p>
          <div class="servico-cta">
            <p>Veja um agente de IA <b>atendendo de verdade</b>.</p>
            <a href="../lp/whatsapp/" class="btn btn--primary btn--lg">Testar a Mavi agora</a>
          </div>""",
        "related": [
            ("../solucoes/agente-de-ia.html", "Agente de IA", "A solução completa"),
            ("chatbot-whatsapp-api-oficial.html", "API oficial do WhatsApp", "A base segura"),
            ("../lp/whatsapp/", "Demonstração", "Fale com a IA"),
        ],
    },
    {
        "slug": "mavix-como-funciona",
        "tag": "Produto",
        "crumb": "Como a Mavi funciona",
        "title": "Como a Mavi funciona: da mensagem do cliente ao lead no CRM",
        "desc": "Como a Mavi funciona na prática: a IA responde no WhatsApp, qualifica, agenda e registra tudo no CRM — veja o fluxo completo em 5 etapas.",
        "h1": "Como a Mavi funciona: o fluxo completo, da mensagem ao CRM",
        "read": 5,
        "body": """          <p>A Mavi é a central de atendimento com IA da Algoritmo Vivo. Em vez de descrever recursos, vale mostrar o <strong>caminho que uma mensagem percorre</strong> — do primeiro "oi" do cliente até o lead quente no funil.</p>
          <h2>1. O cliente chama — a IA responde na hora</h2>
          <p>WhatsApp, Instagram ou site: a mensagem cai na caixa única e a IA responde em segundos, já no tom da sua empresa. Fora do horário, funciona igual.</p>
          <h2>2. A IA entende o pedido</h2>
          <p>Não é árvore de opções. Ela interpreta linguagem natural — "quanto custa?", "tem vaga amanhã?", "quero falar com vendas" — e puxa a informação certa do que você ensinou.</p>
          <h2>3. Resolve ou qualifica</h2>
          <p>Dúvida simples? Resolvida ali. Interesse de compra? A IA coleta os dados do lead (nome, o que procura, urgência) em conversa natural — sem formulário chato.</p>
          <h2>4. Tudo vira registro no CRM</h2>
          <p>Cada conversa gera um card no <a href="../solucoes/crm-embarcado.html">funil</a>, com origem, histórico e estágio. Nada depende de alguém lembrar de anotar.</p>
          <h2>5. O humano entra no ponto certo</h2>
          <p>Quando o lead tá quente ou o caso pede gente, a IA transfere — e o atendente recebe o resumo pronto. A equipe gasta tempo só onde converte.</p>
          <div class="servico-cta">
            <p>O melhor jeito de entender é <b>conversando com ela</b>.</p>
            <a href="../lp/whatsapp/" class="btn btn--primary btn--lg">Falar com a Mavi</a>
          </div>""",
        "related": [
            ("agente-de-ia-atendimento.html", "Agente de IA", "O motor por trás"),
            ("../solucoes/crm-embarcado.html", "CRM embarcado", "Onde o lead cai"),
            ("../lp/whatsapp/", "Demonstração", "Veja funcionando"),
        ],
    },
    {
        "slug": "chatbot-whatsapp-api-oficial",
        "tag": "WhatsApp",
        "crumb": "API oficial do WhatsApp",
        "title": "Chatbot no WhatsApp pela API oficial: o caminho sem risco de banimento",
        "desc": "Chatbot WhatsApp só é seguro na API oficial da Meta. Entenda a diferença pro QR pirata, o que a API permite e como começar sem perder o número.",
        "h1": "Chatbot no WhatsApp pela API oficial — o caminho seguro",
        "read": 6,
        "body": """          <p>Todo chatbot de WhatsApp entrega resultado parecido na superfície. A diferença real está embaixo: <strong>por qual porta ele entra no WhatsApp</strong>. E só existe uma porta legítima — a API oficial da Meta.</p>
          <h2>API oficial vs. gambiarra do QR</h2>
          <ul>
            <li><b>API oficial (Meta):</b> conexão autorizada, número verificado, templates aprovados, disparos permitidos e zero risco de banimento por automação.</li>
            <li><b>Apps piratas via QR:</b> emulam o WhatsApp Web. Funcionam até a Meta detectar — e quando detecta, o número cai. Junto cai o histórico e a confiança dos clientes.</li>
          </ul>
          <h2>O que a API oficial libera</h2>
          <ul>
            <li>Vários atendentes e sistemas no mesmo número, simultâneos.</li>
            <li>Disparo proativo com templates aprovados (lembrete, cobrança, campanha).</li>
            <li>Selo de verificação no perfil — o cliente vê que é empresa de verdade.</li>
            <li>Automação de verdade: IA, integrações, filas — sem medo de queda.</li>
          </ul>
          <h2>Por onde começar</h2>
          <p>Você não precisa lidar com a burocracia da Meta: a Mavi já roda em cima da API oficial — a implantação é em dias, com seu número atual migrado ou um número novo. O risco técnico fica com a gente.</p>
          <div class="servico-cta">
            <p>Automação <b>sem apostar o número</b>.</p>
            <a href="../solucoes/whatsapp-chatbot.html" class="btn btn--primary btn--lg">Ver WhatsApp + ChatBot</a>
          </div>""",
        "related": [
            ("../solucoes/whatsapp-chatbot.html", "WhatsApp + ChatBot", "API oficial pronta"),
            ("varios-atendentes-whatsapp.html", "Vários atendentes", "Um número, toda a equipe"),
            ("disparo-em-massa-whatsapp.html", "Disparo em massa", "O jeito certo de enviar"),
        ],
    },
    {
        "slug": "o-que-e-omnichannel",
        "tag": "Omnichannel",
        "crumb": "O que é omnichannel",
        "title": "O que é omnichannel de verdade — e por que multicanal não é a mesma coisa",
        "desc": "Omnichannel não é estar em toda rede: é o cliente trocar de canal sem repetir a história. Entenda a diferença prática pra sua empresa.",
        "h1": "O que é omnichannel (e o que não é)",
        "read": 5,
        "body": """          <p>Resposta curta: <strong>omnichannel é quando o cliente muda de canal e a conversa continua de onde parou</strong>. Ele manda direct no Instagram de manhã, chama no WhatsApp à tarde — e quem atende já sabe de tudo, sem ele repetir nada.</p>
          <h2>Omnichannel ≠ multicanal</h2>
          <ul>
            <li><b>Multicanal:</b> você tem WhatsApp, Instagram e telefone — cada um num app, cada um com sua fila, cada um sem saber do outro.</li>
            <li><b>Omnichannel:</b> os canais dividem a mesma caixa de entrada e o mesmo histórico por cliente. Um atendimento só, em qualquer canal.</li>
          </ul>
          <h2>Por que isso muda o jogo</h2>
          <ul>
            <li><b>Nenhuma mensagem se perde:</b> tudo numa fila com dono e prioridade.</li>
            <li><b>Cliente não repete:</b> o contexto viaja com ele entre os canais.</li>
            <li><b>Métrica por canal:</b> você finalmente sabe de onde vêm as vendas.</li>
            <li><b>Mesma qualidade em todo lugar:</b> a IA responde com o mesmo padrão em qualquer canal.</li>
          </ul>
          <h2>Como é na Mavi</h2>
          <p>WhatsApp, Instagram, Facebook, OLX, LinkedIn, e-mail, SMS e telefonia na mesma fila — com a IA respondendo em todos e cada contato virando card no CRM. É omnichannel de verdade, não presença em rede social.</p>
          <div class="servico-cta">
            <p>Uma caixa só. <b>Todos os canais.</b></p>
            <a href="../solucoes/plataforma-omnichannel.html" class="btn btn--primary btn--lg">Ver a plataforma omnichannel</a>
          </div>""",
        "related": [
            ("omnichannel-na-pratica.html", "Omnichannel na prática", "Os canais na mesma fila"),
            ("../solucoes/plataforma-omnichannel.html", "Plataforma omnichannel", "A solução"),
            ("agente-de-ia-atendimento.html", "Agente de IA", "A mesma IA em todo canal"),
        ],
    },
    {
        "slug": "como-escolher-chatbot-whatsapp",
        "tag": "Chatbot",
        "crumb": "Como escolher chatbot",
        "title": "Como escolher chatbot pra WhatsApp: 7 perguntas antes de contratar",
        "desc": "Antes de contratar um chatbot pra WhatsApp, faça essas 7 perguntas — API oficial, IA de verdade, CRM, preço escondido e o que acontece se der errado.",
        "h1": "Como escolher chatbot pra WhatsApp sem cair em furada",
        "read": 6,
        "body": """          <p>O mercado está cheio de "chatbot pra WhatsApp" — de R$50/mês a milhares. As demos parecem iguais. As diferenças só aparecem depois da assinatura. Estas 7 perguntas separam os fornecedores:</p>
          <h2>1. Roda na API oficial da Meta?</h2>
          <p>Se a resposta for enrolada, é QR pirata — e seu número pode cair. Pergunte direto: "é WhatsApp Business API ou emulador de WhatsApp Web?"</p>
          <h2>2. A IA responde ou só joga menu?</h2>
          <p>Menu "digite 1, 2, 3" é autoresponder dos anos 2000. Peça pra ver a IA respondendo uma pergunta fora do script — é aí que se vê a diferença.</p>
          <h2>3. Quantos atendentes cabem no número?</h2>
          <p>Alguns cobram por agente. Se sua equipe cresce, a conta explode. Multi-atendente deveria ser base, não upgrade.</p>
          <h2>4. Tem CRM ou é só chat?</h2>
          <p>Conversa sem registro vira lead perdido. Veja se cada contato cai num funil com origem e histórico.</p>
          <h2>5. O que acontece quando a IA não sabe?</h2>
          <p>A resposta certa: transfere pro humano com o resumo da conversa. A errada: trava, repete ou inventa.</p>
          <h2>6. Quanto custa de verdade?</h2>
          <p>Setup + mensalidade + taxa por conversa + fidelidade — peça o número final. "A partir de" esconde o preço real.</p>
          <h2>7. Se eu sair, levo meus dados?</h2>
          <p>Histórico de conversas e base de clientes são seus. Confirme que a exportação é simples — refém de fornecedor não é parceria.</p>
          <div class="servico-cta">
            <p>Faça essas perguntas <b>pra gente também</b>.</p>
            <a href="../lp/whatsapp/" class="btn btn--primary btn--lg">Testar a Mavi de graça</a>
          </div>""",
        "related": [
            ("chatbot-whatsapp-api-oficial.html", "API oficial", "A pergunta nº 1"),
            ("quanto-custa-automatizar-whatsapp.html", "Quanto custa", "Os números reais"),
            ("contratar-automacao-sem-cair-em-furada.html", "Sem furada", "O checklist completo"),
        ],
    },
    {
        "slug": "quanto-custa-automatizar-whatsapp",
        "tag": "Preço",
        "crumb": "Quanto custa",
        "title": "Quanto custa automatizar o WhatsApp em 2026: os números honestos",
        "desc": "Quanto custa automatizar o WhatsApp: faixas de preço de chatbot, o que encarece, o que é embutido e quanto custa NÃO automatizar.",
        "h1": "Quanto custa automatizar o WhatsApp — os números honestos",
        "read": 6,
        "body": """          <p>A resposta frustrante: depende. A resposta útil: depende de <strong>4 coisas</strong> — e dá pra mapear cada uma antes de qualquer proposta.</p>
          <h2>O que compõe o preço</h2>
          <ul>
            <li><b>Plataforma:</b> a mensalidade do software (a parte que aparece no anúncio).</li>
            <li><b>Custo por conversa Meta:</b> a API oficial cobra por conversa iniciada pela empresa (templates) — centavos por mensagem, varia por categoria.</li>
            <li><b>Implantação:</b> configuração, treino da IA, migração do número — cobrada à parte ou embutida.</li>
            <li><b>Agentes/canais:</b> alguns fornecedores cobram por atendente ou por canal extra.</li>
          </ul>
          <h2>Faixas realistas do mercado</h2>
          <ul>
            <li><b>App Business grátis:</b> R$0 — mas é você respondendo, sem automação de verdade.</li>
            <li><b>Ferramentas self-service:</b> R$100-500/mês — você monta, você mantém, IA limitada.</li>
            <li><b>Plataformas completas:</b> R$500-2.000+/mês — API oficial, IA real, CRM, suporte.</li>
            <li><b>Sob medida/enterprise:</b> proposta — integrações, volume alto, requisitos especiais.</li>
          </ul>
          <h2>A conta que ninguém faz</h2>
          <p>O custo de NÃO automatizar: um atendente dedicado ao WhatsApp custa R$2.500-4.000/mês (salário + encargos) — e atende em horário comercial, com fila, esquecendo lead. Se a automação recupera 2 vendas por mês, ela já se paga.</p>
          <div class="servico-cta">
            <p>Preço fechado depende do seu volume — <b>pedir cotação é grátis</b>.</p>
            <a href="../index.html#contato" class="btn btn--primary btn--lg">Pedir proposta</a>
          </div>""",
        "related": [
            ("../calculadora.html", "Calculadora", "Faça a conta na hora"),
            ("como-escolher-chatbot-whatsapp.html", "Como escolher", "As 7 perguntas"),
            ("../lp/whatsapp/", "Demonstração", "Veja antes de pagar"),
        ],
    },
]
POSTS += [
    {
        "slug": "automacao-para-advocacia",
        "tag": "Advocacia",
        "crumb": "Advocacia",
        "title": "Automação para escritório de advocacia: triagem de caso pelo WhatsApp",
        "desc": "Automação pra advocacia: a IA faz a triagem do cliente, coleta os dados do caso e agenda a consulta — o advogado só fala com quem já veio qualificado.",
        "h1": "Automação para advocacia: triagem de cliente sem ocupar o advogado",
        "read": 5,
        "body": """          <p>Escritório de advocacia vive um paradoxo: quanto mais contato chega no WhatsApp, mais tempo se perde separando caso bom de curioso. A automação resolve exatamente essa triagem — <strong>sem o advogado abrir o app</strong>.</p>
          <h2>O que a IA faz antes da consulta</h2>
          <ul>
            <li><b>Triagem do caso:</b> identifica a área (trabalhista, família, cível...) e a urgência em conversa natural.</li>
            <li><b>Coleta de dados:</b> nome, situação, documentos disponíveis — tudo estruturado, não perdido no histórico.</li>
            <li><b>Agenda a consulta:</b> marca direto na agenda, confirma D-1 e manda orientações de preparo.</li>
            <li><b>Filtra curioso:</b> quem quer "só uma informação grátis" recebe a resposta institucional sem ocupar agenda.</li>
          </ul>
          <h2>Cuidado com o sigilo</h2>
          <p>Detalhe sensível do setor: a conversa de triagem coleta dados objetivos do caso — a profundidade fica pra consulta com o advogado. Na Mavi a régua de perguntas é configurável por área, e o cliente é avisado que a conversa é com uma IA.</p>
          <div class="servico-cta">
            <p>Mais consultas marcadas. <b>Menos triagem manual.</b></p>
            <a href="../lp/whatsapp/advocacia/" class="btn btn--primary btn--lg">Ver pra advocacia</a>
          </div>""",
        "related": [
            ("../lp/whatsapp/advocacia/", "LP Advocacia", "A página do segmento"),
            ("agente-de-ia-atendimento.html", "Agente de IA", "A triagem automática"),
            ("../lp/whatsapp/", "Demonstração", "Teste agora"),
        ],
    },
    {
        "slug": "automacao-para-escolas",
        "tag": "Educação",
        "crumb": "Escolas",
        "title": "Automação para escolas: matrícula, dúvida de pai e cobrança no automático",
        "desc": "Automação pra escolas e cursos: responde pai na hora, agenda visita, lembra documentos da matrícula e cobra mensalidade — sem sobrecarregar a secretaria.",
        "h1": "Automação para escolas: a secretaria que atende pai na hora",
        "read": 5,
        "body": """          <p>Secretaria de escola vive de pico: matrícula, reunião de pais, segunda via de boleto — tudo ao mesmo tempo, pelo WhatsApp. A automação segura o volume repetitivo e deixa a equipe pros casos que precisam de gente.</p>
          <h2>O que roda sozinho</h2>
          <ul>
            <li><b>Dúvidas de pais:</b> horário, calendário, uniforme, evento — resposta instantânea, 24h.</li>
            <li><b>Funil de matrícula:</b> interessado recebe valores, agenda visita e lembretes dos documentos.</li>
            <li><b>Régua de cobrança:</b> lembrete amigável, aviso de vencimento e segunda via — automáticos.</li>
            <li><b>Comunicados:</b> disparo pra turma/série via template oficial, com confirmação de leitura.</li>
          </ul>
          <h2>Matrícula não espera segunda-feira</h2>
          <p>Pai pesquisando escola sábado à noite não espera até segunda: quem responde na hora ganha a visita. A IA qualifica o interesse (série, turno, bairro), passa os valores e já agenda a visita — a secretaria chega segunda com a agenda pronta.</p>
          <div class="servico-cta">
            <p>Secretaria respondendo <b>até domingo à noite</b>.</p>
            <a href="../lp/whatsapp/educacao/" class="btn btn--primary btn--lg">Ver pra escolas</a>
          </div>""",
        "related": [
            ("../lp/whatsapp/educacao/", "LP Educação", "A página do segmento"),
            ("../ferramentas/gerador-de-mensagem-de-cobranca/", "Gerador de cobrança", "Monte a régua grátis"),
            ("../lp/whatsapp/", "Demonstração", "Veja a IA"),
        ],
    },
    {
        "slug": "automacao-para-imobiliarias",
        "tag": "Imobiliárias",
        "crumb": "Imobiliárias",
        "title": "Automação para imobiliárias: lead de portal atendido em segundos",
        "desc": "Automação pra imobiliárias: a IA responde o lead de OLX/Zap/Viva em segundos, qualifica o interesse e agenda visita — antes do concorrente.",
        "h1": "Automação para imobiliárias: o lead do portal respondido em segundos",
        "read": 5,
        "body": """          <p>O mercado imobiliário tem uma regra cruel: <strong>lead de portal esfria em minutos</strong>. Quem manda mensagem em 3 anúncios fecha com quem responde primeiro — e quase nunca é quem demorou 2 horas.</p>
          <h2>O que a IA faz com cada lead</h2>
          <ul>
            <li><b>Resposta instantânea:</b> o lead do Zap/OLX/Viva recebe resposta em segundos, a qualquer hora.</li>
            <li><b>Qualificação:</b> compra ou aluguel? faixa? bairro? financiamento? — a IA coleta antes do corretor entrar.</li>
            <li><b>Agenda a visita:</b> oferece horários e marca direto, com confirmação automática.</li>
            <li><b>Nutre quem ainda não decidiu:</b> lead frio entra em cadência — novos imóveis do perfil dele chegam por WhatsApp.</li>
          </ul>
          <h2>O corretor fica na rua</h2>
          <p>Em vez de corretor preso ao celular respondendo "ainda tá disponível?", a IA faz o primeiro atendimento e entrega o lead qualificado com resumo: perfil, orçamento, urgência. O corretor gasta tempo visitando e fechando — não digitando.</p>
          <div class="servico-cta">
            <p>Lead de portal <b>respondido em segundos</b>.</p>
            <a href="../lp/whatsapp/imobiliarias/" class="btn btn--primary btn--lg">Ver pra imobiliárias</a>
          </div>""",
        "related": [
            ("../lp/whatsapp/imobiliarias/", "LP Imobiliárias", "A página do segmento"),
            ("atender-leads-olx-revendas.html", "Leads de portal", "A mesma lógica na OLX"),
            ("../solucoes/crm-embarcado.html", "CRM embarcado", "Funil de imóveis"),
        ],
    },
    {
        "slug": "automacao-para-contabilidade",
        "tag": "Contabilidade",
        "crumb": "Contabilidade",
        "title": "Automação para contabilidade: cliente cobrado de documento sem ligação",
        "desc": "Automação pra contabilidade: lembrete de documentos, vencimento de guia, resposta pra dúvida repetida e onboarding de cliente novo — tudo no WhatsApp.",
        "h1": "Automação para contabilidade: fim da corrida atrás de documento",
        "read": 5,
        "body": """          <p>Todo contador conhece o ritual: dia 20 chega e metade dos clientes ainda não mandou a documentação. A equipe passa dias cobrando por ligação — trabalho que uma IA faz melhor e sem irritar o cliente.</p>
          <h2>O que automatiza</h2>
          <ul>
            <li><b>Cobrança de documentos:</b> lembrete automático no prazo, com checklist do que falta e resposta pra dúvida de como enviar.</li>
            <li><b>Vencimentos e guias:</b> aviso de guia disponível, lembrete de pagamento, confirmação de envio.</li>
            <li><b>Dúvidas repetidas:</b> "como emito nota?", "meu CNPJ está regular?" — respondidas na hora.</li>
            <li><b>Onboarding:</b> cliente novo recebe a lista de documentos e as próximas datas sem depender de reunião.</li>
          </ul>
          <h2>Menos cobrança, mais consultoria</h2>
          <p>A equipe para de ser "chata de cobrança" e volta a ser consultora: o contato humano fica pros temas que precisam de análise. E o cliente percebe profissionalismo — lembrete pontual parece serviço, não pressão.</p>
          <div class="servico-cta">
            <p>Documentos chegando <b>sem uma ligação</b>.</p>
            <a href="../lp/whatsapp/contabilidade/" class="btn btn--primary btn--lg">Ver pra contabilidade</a>
          </div>""",
        "related": [
            ("../lp/whatsapp/contabilidade/", "LP Contabilidade", "A página do segmento"),
            ("../ferramentas/mensagens-prontas-whatsapp/", "Mensagens prontas", "70 modelos pra copiar"),
            ("../ferramentas/calculadora-de-inadimplencia/", "Calculadora", "O custo do atraso"),
        ],
    },
    {
        "slug": "crm-embarcado-funil-vendas",
        "tag": "CRM",
        "crumb": "CRM e funil",
        "title": "CRM no WhatsApp: por que o funil precisa nascer dentro da conversa",
        "desc": "CRM embarcado no atendimento: cada conversa vira card no funil com origem e histórico — sem digitar nada, sem lead esquecido.",
        "h1": "CRM embarcado: o funil que nasce dentro da conversa",
        "read": 5,
        "body": """          <p>O problema clássico de CRM: o vendedor odeia preencher. Resultado — funil desatualizado, lead esquecido, "em que pé estava aquele contato?". A solução não é disciplina: é <strong>o CRM se preencher sozinho</strong>.</p>
          <h2>Conversa vira card, automaticamente</h2>
          <ul>
            <li><b>Origem registrada:</b> o lead entra no funil marcando de onde veio — anúncio, Instagram, indicação, site.</li>
            <li><b>Histórico completo:</b> toda a conversa anexada ao card — quem assume lê tudo antes de responder.</li>
            <li><b>Estágio que anda sozinho:</b> qualificou → visita → proposta → fechado, conforme a conversa evolui.</li>
            <li><b>Ninguém é esquecido:</b> lead parado sem resposta acende alerta — o funil cobra a equipe.</li>
          </ul>
          <h2>Funil visível = venda gerenciável</h2>
          <p>Com tudo registrado, o gestor finalmente responde as perguntas que importam: quantos leads chegaram, quantos viraram visita, onde o funil entope, qual canal vende mais. Sem CRM embarcado, tudo isso é chute.</p>
          <div class="servico-cta">
            <p>Funil que <b>se preenche sozinho</b>.</p>
            <a href="../solucoes/crm-embarcado.html" class="btn btn--primary btn--lg">Ver o CRM embarcado</a>
          </div>""",
        "related": [
            ("../solucoes/crm-embarcado.html", "CRM embarcado", "A solução"),
            ("mavix-como-funciona.html", "Como a Mavi funciona", "O fluxo completo"),
            ("../lp/whatsapp/", "Demonstração", "Veja o funil ao vivo"),
        ],
    },
    {
        "slug": "contratar-automacao-sem-cair-em-furada",
        "tag": "Guia",
        "crumb": "Sem furada",
        "title": "Contratar automação de WhatsApp sem cair em furada: o guia direto",
        "desc": "Como contratar automação de WhatsApp sem furada: sinais de alerta, o que exigir no contrato, teste antes de pagar e a pergunta que expõe fornecedor fraco.",
        "h1": "Contratar automação de WhatsApp sem cair em furada",
        "read": 6,
        "body": """          <p>O discurso de vendas de todo fornecedor é igual: "IA de ponta, implantação rápida, resultado garantido". Depois da assinatura é que aparece: IA burra, suporte sumido, número banido. Este guia é o filtro.</p>
          <h2>Sinais de alerta imediato</h2>
          <ul>
            <li><b>Não responde se é API oficial:</b> enrolação aqui = QR pirata = seu número em risco.</li>
            <li><b>Demo com vídeo gravado só:</b> peça pra testar ao vivo, com perguntas suas, fora do roteiro.</li>
            <li><b>Contrato com fidelidade longa:</b> quem confia no produto não precisa te prender por 12 meses.</li>
            <li><b>"Implantação em 60 dias":</b> hoje uma central de atendimento sobe em dias — meses é sinal de produto frágil.</li>
            <li><b>Sem cláusula de exportação:</b> seus dados e conversas têm que sair com você se der errado.</li>
          </ul>
          <h2>O que exigir antes de assinar</h2>
          <ul>
            <li>Teste ao vivo com perguntas reais do seu negócio — não do roteiro deles.</li>
            <li>Prova de API oficial (provedor Meta verificado / BSP).</li>
            <li>Preço fechado por escrito: setup + mensalidade + custo por conversa.</li>
            <li>SLA de suporte e canal de contato direto — não "abra um ticket".</li>
          </ul>
          <h2>A pergunta que expõe tudo</h2>
          <p><b>"Se a IA não souber responder, o que acontece?"</b> Fornecedor bom mostra a transferência com contexto funcionando. Fornecedor fraco desconversa — porque a IA dele não transfere, trava.</p>
          <div class="servico-cta">
            <p>Teste a gente <b>antes de acreditar</b>.</p>
            <a href="../lp/whatsapp/" class="btn btn--primary btn--lg">Conversar com a Mavi</a>
          </div>""",
        "related": [
            ("como-escolher-chatbot-whatsapp.html", "Como escolher", "As 7 perguntas"),
            ("chatbot-whatsapp-api-oficial.html", "API oficial", "O que exigir"),
            ("quanto-custa-automatizar-whatsapp.html", "Quanto custa", "O preço real"),
        ],
    },
]
POSTS += [
    {
        "slug": "reduzir-faltas-clinicas",
        "tag": "Clínicas",
        "crumb": "Reduzir faltas",
        "title": "Como reduzir faltas em consulta: o trio que corta o no-show pela metade",
        "desc": "No-show custa caro: sala vazia, profissional ocioso, receita perdida. O trio confirmação + lista de espera + lembrete corta as faltas pela metade.",
        "h1": "Como reduzir faltas em consulta — o trio que funciona",
        "read": 5,
        "body": """          <p>Cada falta não é só uma cadeira vazia: é sala parada, profissional ocioso e receita que não volta. A boa notícia — a maioria das faltas não é desistência, é <strong>esquecimento</strong>. E esquecimento se resolve com processo, não com bronca.</p>
          <h2>1. Confirmação ativa (D-2 e D-1)</h2>
          <p>Não é "lembramos da sua consulta". É pergunta com ação: <b>"responda 1 pra confirmar ou 2 pra remarcar"</b>. Quem responde 1 vem; quem responde 2 libera a vaga com antecedência; quem ignora já é suspeito — dá pra agir antes.</p>
          <h2>2. Lista de espera que preenche a vaga</h2>
          <p>Cancelamento às 18h de véspera não precisa virar buraco: a vaga é oferecida automaticamente pra quem estava esperando. Agenda cheia vira processo, não sorte.</p>
          <h2>3. Lembrete que remove obstáculo</h2>
          <p>Falta por "não achava a clínica" ou "esqueci do jejum" é evitável: a véspera leva endereço, referência, estacionamento e instruções de preparo.</p>
          <h2>O número que muda</h2>
          <p>Clínicas que trocam ligação manual por confirmação ativa + lista de espera relatam queda de ~50% no no-show — e a recepção para de passar o dia telefonando.</p>
          <div class="servico-cta">
            <p>Menos cadeira vazia, <b>mais agenda cheia</b>.</p>
            <a href="../lp/whatsapp/clinicas/" class="btn btn--primary btn--lg">Ver a automação pra clínicas</a>
          </div>""",
        "related": [
            ("../lp/whatsapp/clinicas/", "LP Clínicas", "A página do segmento"),
            ("../ferramentas/gerador-de-mensagem-de-confirmacao/", "Gerador de confirmação", "Textos prontos"),
            ("../solucoes/sistemas-clinicas.html", "Sistemas de clínicas", "Integrado à agenda"),
        ],
    },
    {
        "slug": "voicebot-vs-ura",
        "tag": "Voz",
        "crumb": "Voicebot vs URA",
        "title": "Voicebot vs URA: por que 'digite 1' está morrendo",
        "desc": "URA de menu frustra e perde ligação; voicebot com IA entende o pedido falado e resolve. Compare os dois e veja quando cada um faz sentido.",
        "h1": "Voicebot vs URA: o fim do 'digite 1 para vendas'",
        "read": 5,
        "body": """          <p>A URA tradicional foi feita pra rotear: "digite 1 para vendas, 2 para suporte". Funciona — mas todo mundo odeia. O voicebot troca o menu pela pergunta direta: <strong>"em que posso ajudar?"</strong> — e a ligação flui como conversa.</p>
          <h2>Na prática</h2>
          <ul>
            <li><b>URA:</b> cliente navega menu, erra opção, repete, desiste. 20-30% desligam antes de falar com alguém.</li>
            <li><b>Voicebot:</b> cliente fala o que quer em linguagem normal; a IA entende, resolve ou roteia certo de primeira.</li>
          </ul>
          <h2>Onde o voicebot ganha</h2>
          <ul>
            <li><b>Primeira resposta:</b> atende no primeiro toque, sem fila de menu.</li>
            <li><b>Resolução direta:</b> "quero segunda via", "confirmar consulta" — resolvido na ligação, sem transferência.</li>
            <li><b>Roteamento inteligente:</b> entende "minha internet caiu" → suporte técnico, sem o cliente adivinhar o menu.</li>
            <li><b>Métrica de intenção:</b> você sabe por que ligam — a URA só sabe que apertaram 2.</li>
          </ul>
          <h2>Onde a URA ainda serve</h2>
          <p>Fluxos triviais com poucas opções fixas, ou como camada simples antes do voicebot. Mas pra volume real de ligações, menu de dígito é atrito que custa cliente.</p>
          <div class="servico-cta">
            <p>Ligação atendida <b>como conversa, não como menu</b>.</p>
            <a href="../solucoes/voicebot.html" class="btn btn--primary btn--lg">Conhecer o voicebot</a>
          </div>""",
        "related": [
            ("../solucoes/voicebot.html", "Voicebot", "A solução"),
            ("../solucoes/telefonia-voip.html", "Telefonia VoIP", "A base das ligações"),
            ("agente-de-ia-atendimento.html", "Agente de IA", "A mesma IA, texto e voz"),
        ],
    },
    {
        "slug": "integracao-erp-sem-trocar-sistema",
        "tag": "Integração",
        "crumb": "Integração ERP",
        "title": "Integrar o WhatsApp ao ERP sem trocar de sistema: o caminho realista",
        "desc": "Não precisa trocar de ERP pra ter automação: a Mavi conecta no sistema que você já usa — pedido, boleto e agenda respondidos na conversa.",
        "h1": "Integrar WhatsApp ao ERP sem trocar de sistema",
        "read": 5,
        "body": """          <p>A desculpa clássica pra não automatizar: "meu sistema não conversa com nada". Na prática, quase todo ERP/gestão expõe alguma porta — API, webhook, banco de dados ou até relatório. E o trabalho de integração fica com a gente, não com seu time.</p>
          <h2>O que a integração responde sozinha</h2>
          <ul>
            <li>"Cadê meu pedido?" → status lido do ERP na hora.</li>
            <li>"Manda a segunda via" → boleto/PIX gerado do financeiro.</li>
            <li>"Tem horário?" → agenda real da clínica, não lista em planilha.</li>
            <li>"Meu cadastro tá certo?" → dado confirmado no sistema.</li>
          </ul>
          <h2>Os 3 caminhos de integração</h2>
          <ul>
            <li><b>API oficial do seu sistema:</b> o caminho limpo — leitura e escrita em tempo real.</li>
            <li><b>Webhook/automação intermediária:</b> eventos (pedido faturado, consulta marcada) disparam mensagem.</li>
            <li><b>Consulta assistida:</b> quando não há API, integramos via banco/exportação — cobre 90% do que importa.</li>
          </ul>
          <h2>Por onde começar</h2>
          <p>Escolha UMA pergunta que sua equipe responde 20× por dia — normalmente "status do pedido". Integra essa, mede o tempo economizado e expande. Integração boa começa pequena e cresce.</p>
          <div class="servico-cta">
            <p>Seu sistema atual <b>falando com o cliente</b>.</p>
            <a href="../solucoes/integracao-erp.html" class="btn btn--primary btn--lg">Quero integrar</a>
          </div>""",
        "related": [
            ("../solucoes/integracao-erp.html", "Integração ERP", "A solução"),
            ("../solucoes/sistemas-clinicas.html", "Sistemas de clínicas", "Agenda integrada"),
            ("agente-de-ia-atendimento.html", "Agente de IA", "IA com dado real"),
        ],
    },
    {
        "slug": "pdv-cardapio-digital",
        "tag": "Varejo",
        "crumb": "Cardápio digital",
        "title": "Cardápio digital e PDV pra loja de veículos e restaurante: o que muda",
        "desc": "Cardápio digital e PDV integrados ao atendimento: pedido e agendamento pelo WhatsApp sem app extra — pra restaurante, loja e revenda.",
        "h1": "Cardápio digital + PDV: pedido pelo WhatsApp sem app novo",
        "read": 5,
        "body": """          <p>Cliente odeia baixar app pra pedir um lanche ou ver um carro. O comportamento real: ele quer mandar WhatsApp. Quando cardápio/estoque e o ponto de venda conversam com o atendimento, <strong>a conversa vira pedido direto</strong> — sem app, sem fila, sem telefone tocando.</p>
          <h2>Restaurante e delivery</h2>
          <ul>
            <li>Cardápio no WhatsApp: cliente escolhe, a IA monta o pedido, confirma e já manda pro PDV.</li>
            <li>Status automático: "saiu pra entrega" chega sem ninguém mandar.</li>
            <li>Pico absorvido: 50 conversas simultâneas não viram 50 ligações perdidas.</li>
          </ul>
          <h2>Loja de veículos e revenda</h2>
          <ul>
            <li>Cliente pergunta do anúncio: a IA responde com os dados do veículo, fotos e condições.</li>
            <li>Qualifica e agenda test-drive — o vendedor recebe lead pronto.</li>
            <li>Pós-venda: revisão, documentação, segunda via — tudo lembrado no automático.</li>
          </ul>
          <h2>O elo que falta</h2>
          <p>O cardápio/PDV sozinho é ferramenta de balcão. O ganho real vem quando o pedido nasce na conversa — e a Mavi é quem faz essa ponte.</p>
          <div class="servico-cta">
            <p>Pedido nascendo <b>dentro da conversa</b>.</p>
            <a href="../lp/whatsapp/" class="btn btn--primary btn--lg">Ver a demonstração</a>
          </div>""",
        "related": [
            ("cardapio-digital-lojas-veiculos.html", "Cardápio pra veículos", "O caso das revendas"),
            ("../blog/ia-para-lanchonetes-pizzarias.html", "Delivery", "Pedido direto no blog"),
            ("../solucoes/whatsapp-chatbot.html", "WhatsApp + ChatBot", "O canal de pedido"),
        ],
    },
    {
        "slug": "cardapio-digital-lojas-veiculos",
        "tag": "Revendas",
        "crumb": "Cardápio de veículos",
        "title": "Cardápio digital pra loja de veículos: o estoque respondendo no WhatsApp",
        "desc": "Cardápio digital pra loja de veículos: cliente pergunta no WhatsApp e a IA responde com o veículo certo do estoque — fotos, preço e agendamento de visita.",
        "h1": "Cardápio digital pra revenda: o estoque respondendo sozinho",
        "read": 5,
        "body": """          <p>A pergunta número 1 de quem compra veículo no WhatsApp é sempre a mesma: "tem esse modelo? quanto tá?". Se a resposta demora, o lead vai perguntar na loja do lado — que provavelmente tem o mesmo carro. <strong>Velocidade de resposta é o diferencial da revenda.</strong></p>
          <h2>Como funciona com o estoque integrado</h2>
          <ul>
            <li><b>"Tem Corolla 2022?"</b> → a IA responde com os disponíveis do estoque: fotos, km, preço, condições.</li>
            <li><b>"Aceita meu carro na troca?"</b> → coleta modelo/ano/estado do veículo dele e passa pro avaliador.</li>
            <li><b>"Financia?"</b> → explica as condições e coleta dados pra simulação.</li>
            <li><b>Agenda a visita:</b> test-drive marcado na conversa, com confirmação automática.</li>
          </ul>
          <h2>Estoque sempre certo</h2>
          <p>A integração com o sistema da loja garante que a IA só oferece o que existe — vendeu, sai da resposta. Nada de "esse já foi" depois do cliente se animar.</p>
          <div class="servico-cta">
            <p>Cada lead de anúncio <b>atendido em segundos</b>.</p>
            <a href="../lp/whatsapp/revendas/" class="btn btn--primary btn--lg">Ver pra revendas</a>
          </div>""",
        "related": [
            ("../lp/whatsapp/revendas/", "LP Revendas", "A página do segmento"),
            ("pdv-cardapio-digital.html", "Cardápio + PDV", "O caso geral"),
            ("atender-leads-olx-revendas.html", "Leads da OLX", "Resposta em segundos"),
        ],
    },
]
# <<< DONE >>>

if __name__ == "__main__":
    for p in SOLUCOES:
        emit_sol(p)
    for p in POSTS:
        emit_blog(p)
    print("OK — {} solucoes + {} posts".format(len(SOLUCOES), len(POSTS)))
