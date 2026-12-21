# -*- coding: utf-8 -*-
# Gera posts de blog nos dois sites (algo + mavix) a partir de corpo compartilhado.
# Tokens no corpo: {P} = Mavix|Mavi, {SOL_AGENTE}, {SOL_OMNI}, {NOS} = "a Algoritmo Vivo"|"a Mavi"
import os, io, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))

ALGO_HEAD = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — Blog Algoritmo Vivo</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="https://algoritmovivo.com.br/blog/{slug}.html" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#0ea9de" />
  <link rel="icon" type="image/png" sizes="48x48" href="../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Algoritmo Vivo" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="https://algoritmovivo.com.br/blog/{slug}.html" />
  <meta property="og:image" content="https://algoritmovivo.com.br/assets/img/og-image.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preload" href="../assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="../assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link href="../assets/css/fonts.css" rel="stylesheet" />
  <link rel="stylesheet" href="../assets/css/style.min.css?v=20261220" />
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "BlogPosting",
        "@id": "https://algoritmovivo.com.br/blog/{slug}.html#article",
        "headline": "{title}",
        "description": "{desc}",
        "datePublished": "{date_iso}",
        "dateModified": "{date_iso}",
        "inLanguage": "pt-BR",
        "author": {{ "@id": "https://algoritmovivo.com.br/#organization" }},
        "publisher": {{ "@id": "https://algoritmovivo.com.br/#organization" }},
        "mainEntityOfPage": "https://algoritmovivo.com.br/blog/{slug}.html",
        "image": "https://algoritmovivo.com.br/assets/img/og-image.png"
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Início", "item": "https://algoritmovivo.com.br/" }},
          {{ "@type": "ListItem", "position": 2, "name": "Blog", "item": "https://algoritmovivo.com.br/blog/" }},
          {{ "@type": "ListItem", "position": 3, "name": "{title}", "item": "https://algoritmovivo.com.br/blog/{slug}.html" }}
        ]
      }}
    ]
  }}
  </script>
  <script>!function(w,d,s,u){{if(w.oaiq)return;var q=function(){{q.q.push(arguments)}};q.q=[];w.oaiq=q;var j=d.createElement(s);j.async=1;j.src=u;var f=d.getElementsByTagName(s)[0];f.parentNode.insertBefore(j,f);}}(window,document,"script","https://bzrcdn.openai.com/sdk/oaiq.min.js");oaiq("init",{{pixelId:"4EchFnQuSPkStQP58Qtx2H",debug:false}});</script>
  <link rel="alternate" type="application/rss+xml" title="Blog Algoritmo Vivo" href="https://algoritmovivo.com.br/blog/feed.xml" />
</head>
<body>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="../index.html" class="brand" aria-label="Algoritmo Vivo — início">
        <img src="../assets/img/logo.png" alt="Logo da Algoritmo Vivo" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="../index.html#solucoes" class="nav__link">Soluções</a></li>
          <li><a href="../blog/" class="nav__link">Blog</a></li>
          <li><a href="../index.html#faq" class="nav__link">Dúvidas</a></li>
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
        <h1>{title}</h1>
        <div class="article-meta">
          <span>{date_pt}</span>
          <span>{read_time} min de leitura</span>
        </div>
      </div>
    </section>

    <article class="container article-body">
{body}
      <div style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </div>
    </article>

    <section class="section" style="padding-top:0;">
      <div class="container">
        <div class="servico-cta">
          <p>{cta_txt}</p>
          <a href="{cta_href}" class="btn btn--primary btn--lg">Falar com um especialista</a>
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
        <a href="../index.html#o-que-fazemos">O que fazemos</a>
        <a href="../index.html#contato">Contato</a>
        <a href="../privacidade.html">Privacidade</a>
        <a href="../calculadora.html">Calculadora</a>
        <a href="../live/">Mavix Live</a>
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
        <span>Feito com 💚 em São Luís - MA</span>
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
    window.MAVI_TRACKING = {{ gtmId: '', ga4Id: 'G-P1NFM3PBS8' }};
  </script>
  <script src="../assets/js/tracking.min.js?v=20261220" defer></script>
  <script src="../assets/js/cookies.min.js?v=20261220" defer></script>
  <script src="../assets/js/main.min.js?v=20261221" defer></script>
</body>
</html>
"""

MAVIX_HEAD = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — Blog Mavi</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="https://mavix-ai.com.br/blog/{slug}.html" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#101418" />
  <link rel="icon" type="image/png" sizes="48x48" href="../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png" />
  <meta name="google-site-verification" content="google3a3bd6ad4b521e66" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Mavi" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="https://mavix-ai.com.br/blog/{slug}.html" />
  <meta property="og:image" content="https://mavix-ai.com.br/assets/img/og-image.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preconnect" href="https://www.googletagmanager.com" />
  <link rel="preload" href="../assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="../assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link href="../assets/css/fonts.css" rel="stylesheet" />
  <link rel="alternate" type="application/rss+xml" title="Blog Mavi" href="https://mavix-ai.com.br/blog/feed.xml" />
  <link rel="stylesheet" href="../assets/css/style.min.css" />
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "BlogPosting",
        "@id": "https://mavix-ai.com.br/blog/{slug}.html#article",
        "headline": "{title}",
        "description": "{desc}",
        "datePublished": "{date_iso}",
        "dateModified": "{date_iso}",
        "inLanguage": "pt-BR",
        "author": {{ "@id": "https://mavix-ai.com.br/#organization" }},
        "publisher": {{ "@id": "https://mavix-ai.com.br/#organization" }},
        "mainEntityOfPage": "https://mavix-ai.com.br/blog/{slug}.html",
        "image": "https://mavix-ai.com.br/assets/img/og-image.png"
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Início", "item": "https://mavix-ai.com.br/" }},
          {{ "@type": "ListItem", "position": 2, "name": "Blog", "item": "https://mavix-ai.com.br/blog/" }},
          {{ "@type": "ListItem", "position": 3, "name": "{crumb}", "item": "https://mavix-ai.com.br/blog/{slug}.html" }}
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
      <div class="topbar__social">
        <a href="#" aria-label="Facebook"><svg viewBox="0 0 24 24" width="16" height="16"><path fill="currentColor" d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.4h-1.2c-1.2 0-1.6.8-1.6 1.6V12h2.7l-.4 2.9h-2.3v7A10 10 0 0 0 22 12z"/></svg></a>
        <a href="https://www.instagram.com/mavixtecnologia/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" width="16" height="16"><path fill="currentColor" d="M12 2.2c3.2 0 3.6 0 4.9.1 1.2.1 1.8.2 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.2.4.4 1 .4 2.2.1 1.3.1 1.7.1 4.9s0 3.6-.1 4.9c-.1 1.2-.2 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.2-1 .4-2.2.4-1.3.1-1.7.1-4.9.1s-3.6 0-4.9-.1c-1.2-.1-1.8-.2-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.2-.4-.4-1-.4-2.2-.1-1.3-.1-1.7-.1-4.9s0-3.6.1-4.9c.1-1.2.2-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.2 1-.4 2.2-.4 1.3-.1 1.7-.1 4.9.1zm0 2c-3.1 0-3.5 0-4.7.1-1.1.1-1.7.2-2.1.4-.5.2-.9.4-1.3.8-.4.4-.6.8-.8 1.3-.2.4-.3 1-.4 2.1-.1 1.2-.1 1.6-.1 4.7s0 3.5.1 4.7c.1 1.1.2 1.7.4 2.1.2.5.4.9.8 1.3.4.4.8.6 1.3.8.4.2 1 .3 2.1.4 1.2.1 1.6.1 4.7.1s3.5 0 4.7-.1c1.1-.1 1.7-.2 2.1-.4.5-.2.9-.4 1.3-.8.4-.4.6-.8.8-1.3.2-.4.3-1 .4-2.1.1-1.2.1-1.6.1-4.7s0-3.5.1-4.7c.1-1.1.2-1.7.4-2.1.2-.5.4-.9.8-1.3.4-.4.8-.6 1.3-.8.4-.2 1-.4 2.2-.4 1.2-.1 1.7-.1 4.9.1s3.5 0 4.7-.1c1.1-.1 1.7-.2 2.1-.4.5-.2.9-.4 1.3-.8.4-.4.6-.8.8-1.3.2-.4.3-1 .4-2.1.1-1.2.1-1.6.1-4.7s0-3.5.1-4.7c.1-1.1.2-1.7.4-2.1.2-.5.4-.9.8-1.3.4-.4.8-.6 1.3-.8.4-.2 1-.4 2.2-.4 1.2-.1 1.7-.1 4.9.1zm0 3.4a6.4 6.4 0 1 1 0 12.8 6.4 6.4 0 0 1 0-12.8zm0 2.2a4.2 4.2 0 1 0 0 8.4 4.2 4.2 0 0 0 0-8.4zm6.7-3a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0z"/></svg></a>
        <a href="#" aria-label="LinkedIn"><svg viewBox="0 0 24 24" width="16" height="16"><path fill="currentColor" d="M20.4 20.4h-3.5v-5.6c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9v5.7H9.4V9h3.4v1.6h.1c.5-.9 1.6-1.8 3.4-1.8 3.6 0 4.1 2.4 4.1 5.4v6.2zM5.3 7.4a2 2 0 1 1 0-4 2 2 0 0 1 0 4zm1.8 13H3.6V9h3.5v11.4z"/></svg></a>
      </div>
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
        <h1>{title}</h1>
        <div class="article-meta">
          <span>{date_pt}</span>
          <span>{read_time} min de leitura</span>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="servico-prose">
{body}
          <div class="servico-cta">
            <p>{cta_txt}</p>
            <a href="{cta_href}" class="btn btn--primary btn--lg">Ver demonstração gratuita</a>
          </div>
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
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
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
    window.MAVI_TRACKING = {{ gtmId: '', ga4Id: 'G-BTSP20087X' }};
  </script>
  <script src="../assets/js/tracking.min.js" defer></script>
  <script src="../assets/js/cookies.min.js" defer></script>
  <script src="../assets/js/main.min.js?v=20261221" defer></script>
</body>
</html>
"""

# ---------------------------------------------------------------- posts
POSTS = [
  {
    "slug": "varios-atendentes-whatsapp",
    "title": "Vários atendentes no mesmo WhatsApp: como ter um número só",
    "desc": "Um número de WhatsApp atendido por toda a equipe: o que o app permite, onde ele falha e como ter fila, histórico e supervisão de verdade.",
    "crumb": "Vários atendentes no WhatsApp",
    "date_iso": "2026-12-21",
    "date_pt": "21 de dezembro de 2026",
    "read_time": 6,
    "cta_txt": "Sua equipe inteira no <b>mesmo número</b>, com fila e histórico centralizados.",
    "cta_href": "../lp/whatsapp/",
    "related_algo": """          <a class="related__link" href="../solucoes/whatsapp-chatbot.html"><b>Chatbot WhatsApp</b><small>Atendimento na API oficial</small></a>
          <a class="related__link" href="chatbot-whatsapp-api-oficial.html"><b>Por que API oficial</b><small>O risco das soluções piratas</small></a>
          <a class="related__link" href="../solucoes/agentes-de-ia.html"><b>Agentes de IA</b><small>IA que atende junto com a equipe</small></a>""",
    "related_mavix": """            <a class="related__link" href="../solucoes/whatsapp-chatbot.html"><b>WhatsApp + ChatBot</b><small>Na API oficial da Meta</small></a>
            <a class="related__link" href="chatbot-whatsapp-api-oficial.html"><b>Por que API oficial</b><small>O risco das soluções piratas</small></a>
            <a class="related__link" href="../solucoes/agente-de-ia.html"><b>Agente de IA</b><small>IA que atende junto com a equipe</small></a>""",
    "body": """      <p>Cenário comum: o WhatsApp da empresa está num celular na mesa da recepção. Quando dois clientes chegam juntos, um espera. Quando o dono do celular sai pra almoçar, ninguém atende. E quando um vendedor usa o próprio número, a conversa — e o cliente — vão embora com ele.</p>
      <p>A busca por "<strong>vários atendentes no mesmo WhatsApp</strong>" é uma das mais comuns de quem quer profissionalizar o atendimento. Existem três caminhos — e só um deles resolve de verdade.</p>

      <h2>O que o WhatsApp permite nativamente</h2>
      <p>O aplicativo <strong>WhatsApp Business</strong> permite conectar o mesmo número em até 4 dispositivos (celulares ou WhatsApp Web). Pra uma equipe pequena, quebra o galho — mas com limites claros:</p>
      <ul>
        <li><b>Sem fila:</b> toda mensagem aparece pra todo mundo. Ninguém sabe quem pegou o quê.</li>
        <li><b>Sem transferência:</b> não dá pra passar uma conversa de um atendente pra outro.</li>
        <li><b>Sem supervisão:</b> o gestor não vê quem atendeu bem ou mal.</li>
        <li><b>Limite de dispositivos:</b> acima de 4 pessoas, não funciona.</li>
      </ul>

      <h2>O caminho perigoso: plataformas via QR code</h2>
      <p>Muitas ferramentas prometem "multi-atendente" conectando via QR code no WhatsApp Web. Funciona — até a Meta derrubar. Essas soluções violam os termos de uso e expõem seu número a <b>banimento</b>. Número banido = canal de vendas apagado da noite pro dia. Já explicamos o risco em detalhe <a href="chatbot-whatsapp-api-oficial.html">neste post sobre a API oficial</a>.</p>

      <h2>O jeito certo: API oficial + plataforma de atendimento</h2>
      <p>Na <strong>WhatsApp Business Platform</strong> (API oficial da Meta), o número vira um canal da empresa — não um app num celular. Com uma plataforma conectada a ela, você tem:</p>
      <ul>
        <li><b>Fila única:</b> toda mensagem cai numa caixa central e é distribuída pro atendente livre.</li>
        <li><b>Transferência com contexto:</b> um atendente passa a conversa pra outro com todo o histórico — o cliente não repete nada.</li>
        <li><b>Visão de gestor:</b> tempo de resposta, conversas por atendente, satisfação.</li>
        <li><b>Histórico centralizado:</b> a conversa é da empresa. Vendedor saiu? O cliente fica.</li>
        <li><b>IA como primeira linha:</b> um <a href="{SOL_AGENTE}">agente de IA</a> responde na hora, tira dúvidas e qualifica — e transfere pro humano só quando precisa.</li>
      </ul>

      <h2>Como funciona na prática com a {P}</h2>
      <p>A {P} conecta seu número à API oficial e transforma o atendimento: a IA segura a primeira resposta em segundos, qualifica o cliente e entrega pro atendente certo já com contexto. Se ninguém puder atender, ela segue a conversa. Resultado: <b>um número só, equipe inteira, nenhum cliente no vácuo.</b></p>
      <p>E tudo isso sem trocar seu número atual — a migração pra API oficial é feita junto com você, em dias.</p>""",
  },
  {
    "slug": "disparo-em-massa-whatsapp",
    "title": "Disparo em massa no WhatsApp sem risco de banimento",
    "desc": "Como fazer envio em massa pelo WhatsApp do jeito oficial: templates aprovados, opt-in e API da Meta — e o que fazer quando a base responder.",
    "crumb": "Disparo em massa",
    "date_iso": "2026-12-21",
    "date_pt": "21 de dezembro de 2026",
    "read_time": 6,
    "cta_txt": "Campanhas em massa <b>sem risco de banimento</b> — e com IA respondendo quem engajar.",
    "cta_href": "../lp/whatsapp/",
    "related_algo": """          <a class="related__link" href="chatbot-whatsapp-api-oficial.html"><b>API oficial do WhatsApp</b><small>Por que ela faz diferença</small></a>
          <a class="related__link" href="../solucoes/whatsapp-chatbot.html"><b>Chatbot WhatsApp</b><small>Resposta automática pra quem engajar</small></a>
          <a class="related__link" href="crm-embarcado-funil-vendas.html"><b>CRM embarcado</b><small>Cada resposta vira lead no funil</small></a>""",
    "related_mavix": """            <a class="related__link" href="chatbot-whatsapp-api-oficial.html"><b>API oficial do WhatsApp</b><small>Por que ela faz diferença</small></a>
            <a class="related__link" href="../solucoes/whatsapp-chatbot.html"><b>WhatsApp + ChatBot</b><small>Resposta automática pra quem engajar</small></a>
            <a class="related__link" href="../solucoes/crm-embarcado.html"><b>CRM embarcado</b><small>Cada resposta vira lead no funil</small></a>""",
    "body": """      <p>Você tem 2.000 contatos que já compraram e quer avisar de uma promoção. A tentação: criar uma lista de transmissão ou contratar uma "ferramenta de disparo" barata. O resultado mais comum: <strong>número banido</strong> — e sua base de clientes inalcançável.</p>
      <p>Disparo em massa no WhatsApp existe, funciona e é permitido — mas só por um caminho.</p>

      <h2>O que dá banimento</h2>
      <ul>
        <li><b>Listas de transmissão gigantes:</b> o app limita a 256 contatos e só entrega pra quem tem seu número salvo.</li>
        <li><b>Ferramentas via QR code:</b> emulam o WhatsApp Web pra mandar mensagem em loop. A Meta detecta o padrão em dias.</li>
        <li><b>Mensagem pra quem nunca falou com você:</b> denúncia de spam derruba a qualidade do número até o bloqueio.</li>
      </ul>

      <h2>O caminho oficial: templates na API da Meta</h2>
      <p>Na <strong>WhatsApp Business Platform</strong> (API oficial), o envio em massa é um recurso legítimo:</p>
      <ul>
        <li><b>Templates aprovados:</b> você escreve a mensagem, a Meta aprova, e ela pode ser enviada pra milhares de contatos.</li>
        <li><b>Opt-in:</b> o destinatário precisa ter aceitado receber mensagens suas — quem compra, se cadastra ou fala com você primeiro já conta.</li>
        <li><b>Qualidade monitorada:</b> a Meta pontua seu número. Campanhas relevantes mantêm a nota alta e o alcance garantido.</li>
        <li><b>Categoria certa:</b> aviso de pedido e lembrete são "utility" (mais baratas); promoção é "marketing". Cada uma tem custo por conversa — geralmente centavos.</li>
      </ul>

      <h2>Boas práticas que separam campanha de spam</h2>
      <ul>
        <li><b>Segmente:</b> promoção de farmácia pra quem comprou remédio controlado, não pra base inteira.</li>
        <li><b>Seja útil:</b> "seu exame ficou pronto" converte mais que "promoção imperdível".</li>
        <li><b>Horário e frequência:</b> uma campanha boa por semana rende mais que três genéricas.</li>
        <li><b>Facilite o opt-out:</b> "responda SAIR pra parar" protege sua reputação.</li>
      </ul>

      <h2>O ponto que ninguém conta: e quando respondem?</h2>
      <p>Aqui mora o problema real. Você dispara pra 2.000 pessoas, 300 respondem na mesma hora — e sua equipe tem 2 atendentes. <b>A campanha vira 300 clientes no vácuo.</b></p>
      <p>É exatamente pra isso que a {P} existe: o disparo sai em massa, e <b>quem responde é atendido pela IA em segundos</b> — tira dúvida, qualifica e passa pro humano só quem está pronto pra comprar. A campanha em massa finalmente converte em massa também.</p>""",
  },
  {
    "slug": "chatbot-whatsapp-sem-codigo",
    "title": "Chatbot para WhatsApp sem programar: o que dá pra fazer hoje",
    "desc": "Criar chatbot no WhatsApp sem código: o que os construtores no-code entregam, onde eles param e como ter um robô que conversa de verdade.",
    "crumb": "Chatbot sem código",
    "date_iso": "2026-12-21",
    "date_pt": "21 de dezembro de 2026",
    "read_time": 6,
    "cta_txt": "Chatbot no WhatsApp <b>sem programar uma linha</b> — a gente implanta pra você.",
    "cta_href": "../lp/whatsapp/",
    "related_algo": """          <a class="related__link" href="../solucoes/whatsapp-chatbot.html"><b>Chatbot WhatsApp</b><small>Implantado sem código pra você</small></a>
          <a class="related__link" href="agente-de-ia-atendimento.html"><b>Agente de IA</b><small>Além do botão: IA que conversa</small></a>
          <a class="related__link" href="varios-atendentes-whatsapp.html"><b>Vários atendentes</b><small>Um número só pra equipe inteira</small></a>""",
    "related_mavix": """            <a class="related__link" href="../solucoes/whatsapp-chatbot.html"><b>WhatsApp + ChatBot</b><small>Implantado sem código pra você</small></a>
            <a class="related__link" href="../solucoes/agente-de-ia.html"><b>Agente de IA</b><small>Além do botão: IA que conversa</small></a>
            <a class="related__link" href="varios-atendentes-whatsapp.html"><b>Vários atendentes</b><small>Um número só pra equipe inteira</small></a>""",
    "body": """      <p>"Quero um chatbot no WhatsApp, mas não sei programar." Se essa frase te trouxe aqui, boa notícia: em 2026 ninguém mais precisa de código pra ter um robô atendendo. Má notícia: as opções no-code variam muito — e a maioria para exatamente onde começa o que importa.</p>

      <h2>Os três níveis de "chatbot sem código"</h2>
      <ul>
        <li><b>Respostas automáticas do app:</b> o WhatsApp Business gratuito já faz saudação e mensagem de ausência. Grátis, mas limitado a isso.</li>
        <li><b>Construtores de fluxo (arrasta e solta):</b> ferramentas onde você monta o bot desenhando caixinhas — "se o cliente digitar 1, mostre o cardápio". Não exigem código, mas exigem dias do seu tempo pra desenhar, testar e manter cada caminho.</li>
        <li><b>Agente de IA treinado:</b> em vez de desenhar fluxos, você descreve o negócio — serviços, preços, agenda, tom de voz — e a IA conversa livremente. O cliente nem percebe que não é pessoa.</li>
      </ul>

      <h2>Onde os construtores de fluxo param</h2>
      <p>Bot de botão funciona pra respostas óbvias. Mas cliente de verdade escreve errado, mistura assuntos, pergunta fora do roteiro: <i>"oi tem aquele remédio que começa com dez?"</i>. O fluxo travado responde "não entendi, digite 1 ou 2" — e o cliente vai pro concorrente.</p>
      <p>Fluxos também envelhecem: cada preço novo, cada serviço novo é uma caixinha pra editar. Na prática, o "sem código" vira "manutenção eterna".</p>

      <h2>O salto: IA que entende, não só segue roteiro</h2>
      <p>Um <a href="{SOL_AGENTE}">agente de IA</a> treinado com o contexto do seu negócio lida com o inesperado: entende "remédio que começa com dez", consulta o catálogo, pergunta a quantidade e já passa o preço. E quando o assunto foge do escopo, transfere pro humano com o resumo da conversa.</p>
      <p>A diferença prática: <b>o fluxo responde o que você previu; a IA responde o que o cliente perguntou.</b></p>

      <h2>O que exigir de qualquer solução</h2>
      <ul>
        <li><b>API oficial da Meta</b> — qualquer coisa via QR code coloca seu número em risco.</li>
        <li><b>Multi-atendente</b> — o bot e a equipe precisam dividir a mesma fila.</li>
        <li><b>Handoff com contexto</b> — quando passa pro humano, a conversa vai junto.</li>
        <li><b>Integração real</b> — consultar agenda, ERP ou catálogo, não só responder FAQ.</li>
      </ul>

      <h2>O caminho mais curto</h2>
      <p>Sem código não precisa significar "sozinho". A {P} é implantada junto com você: nós configuramos a API oficial, treinamos a IA com os seus serviços e preços, e em dias o robô está atendendo — <b>sem você escrever uma linha de código ou desenhar um fluxo</b>. É o que entregamos com o <a href="../solucoes/whatsapp-chatbot.html">chatbot para WhatsApp</a>.</p>""",
  },
]

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

for p in POSTS:
    # ---- algo
    ctx = {
        "title": p["title"], "desc": p["desc"], "slug": p["slug"], "crumb": p["crumb"],
        "date_iso": p["date_iso"], "date_pt": p["date_pt"], "read_time": p["read_time"],
        "cta_txt": p["cta_txt"], "cta_href": p["cta_href"],
        "related": p["related_algo"],
        "body": p["body"].replace("{P}", "Mavix").replace("{SOL_AGENTE}", "../solucoes/agentes-de-ia.html"),
    }
    html = ALGO_HEAD.format(**ctx)
    write(os.path.join(ROOT, "algoritmovivo", "public", "blog", p["slug"] + ".html"), html)

    # ---- mavix
    ctx = dict(ctx)
    ctx["related"] = p["related_mavix"]
    ctx["body"] = p["body"].replace("{P}", "Mavi").replace("{SOL_AGENTE}", "../solucoes/agente-de-ia.html")
    html = MAVIX_HEAD.format(**ctx)
    write(os.path.join(ROOT, "mavix", "public", "blog", p["slug"] + ".html"), html)

    print("ok", p["slug"])
