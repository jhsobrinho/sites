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
          <li><a href="../#o-que-fazemos" class="nav__link">O que fazemos</a></li>
          <li><a href="../#mavix" class="nav__link">Mavix</a></li>
          <li><a href="/live/" class="nav__link nav__link--live">Mavix Live<span class="nav__new">Novo</span></a></li>
          <li><a href="../#solucoes" class="nav__link">Soluções</a></li>
          <li><a href="../#integracoes" class="nav__link">Integrações</a></li>
          <li><a href="/blog/" class="nav__link">Blog</a></li>
          <li><a href="../#faq" class="nav__link">Dúvidas</a></li>
          <li><a href="../#contato" class="nav__link">Contato</a></li>
        </ul>
        <a href="../#contato" class="btn btn--primary nav__cta">Fale com a gente</a>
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
    window.MAVI_TRACKING = {{ gtmId: '', ga4Id: 'G-3VN01CWXJ0' }};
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
    window.MAVI_TRACKING = {{ gtmId: '', ga4Id: 'G-R67S4S8V2M' }};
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
      <p>A {P} resolve exatamente isso: <strong>um número só, a equipe inteira atendendo, nenhum cliente repetindo história.</strong></p>

      <h2>O que a {P} faz com o seu número</h2>
      <p>Conectamos seu WhatsApp à <strong>API oficial da Meta</strong> — o número deixa de ser um aplicativo num celular e vira um canal da empresa. A partir daí:</p>
      <ul>
        <li><b>Toda mensagem cai numa fila única:</b> a {P} distribui pro atendente livre, sem "o WhatsApp tá com fulano".</li>
        <li><b>Transferência com contexto:</b> um atendente passa a conversa pro outro com histórico completo — o cliente nunca repete o pedido.</li>
        <li><b>O gestor enxerga tudo:</b> quem respondeu, em quanto tempo, quantas conversas ficaram pra trás.</li>
        <li><b>A conversa é da empresa:</b> vendedor saiu? O histórico e os clientes ficam na plataforma.</li>
      </ul>

      <h2>E antes da fila, a IA já resolveu metade</h2>
      <p>O diferencial da {P}: antes da mensagem chegar num atendente, a IA responde em segundos — horário, preço, disponibilidade, agendamento. Só passa pro humano o que precisa de gente de verdade: negociação, caso complexo, cliente pedindo pessoa.</p>
      <p>Na prática, uma equipe de 2 atende como uma de 6 — inclusive domingo à noite.</p>

      <h2>Por que não o app com vários dispositivos</h2>
      <p>O WhatsApp Business permite até 4 dispositivos no mesmo número — quebra o galho, mas sem fila, sem transferência e sem supervisão: toda mensagem aparece pra todo mundo e ninguém sabe quem pegou o quê. E ferramentas que conectam via QR code expõem seu número a banimento — explicamos o risco <a href="chatbot-whatsapp-api-oficial.html">neste post sobre a API oficial</a>.</p>
      <p>Seu número atual vira esse canal em dias, com implantação feita junto com você.</p>""",
    "body_mavix": """          <p>O cliente ligou de manhã, falou com um vendedor, pediu orçamento. À tarde mandou WhatsApp — e teve que explicar tudo de novo porque quem pegou o celular foi outra pessoa. Na terceira vez que isso acontece, ele para de mandar mensagem.</p>
          <p>Ter <strong>vários atendentes no mesmo número</strong> não é luxo de empresa grande — é o que separa atendimento profissional de celular na mão de cada um.</p>

          <h2>Uma caixa de entrada, a equipe inteira</h2>
          <p>Com a {P}, o número da empresa deixa de ser um aparelho e vira um canal: toda mensagem cai numa <b>fila única</b> — WhatsApp, Instagram e os outros canais juntos — e é distribuída pra quem está livre. Não existe mais "o WhatsApp tá com fulano".</p>
          <ul>
            <li><b>Ninguém atende duas vezes:</b> a conversa tem dono, e o dono vê o histórico completo.</li>
            <li><b>Transferência sem fazer o cliente repetir:</b> um clique passa a conversa com todo o contexto pro atendente certo.</li>
            <li><b>O gestor enxerga tudo:</b> quem respondeu, em quanto tempo, quantas ficaram sem resposta.</li>
          </ul>

          <h2>A IA segura a fila antes do humano</h2>
          <p>O detalhe que muda o jogo: antes de cair na fila dos atendentes, a mensagem passa pela <a href="{SOL_AGENTE}">IA da {P}</a>. Ela responde em segundos — horário, preço, disponibilidade, agendamento — e só passa pro humano o que realmente precisa de gente: negociação, caso complexo, cliente pedindo pessoa.</p>
          <p>Na prática, sua equipe de 2 atende como equipe de 6. E o cliente que chega às 23h de domingo recebe resposta na hora, não um "bom dia" na segunda.</p>

          <h2>E se o vendedor sair da empresa?</h2>
          <p>A conversa é da empresa, não do celular dele. Histórico, clientes e negociações ficam na plataforma — quando alguém sai, o próximo atendente continua de onde parou.</p>
          <p>Seu número atual vira esse canal em dias, na API oficial da Meta — sem risco de bloqueio e sem o cliente perceber mudança nenhuma.</p>""",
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
    "body": """      <p>Você tem 2.000 contatos que já compraram e quer avisar de uma promoção. Pelo aplicativo ou por ferramenta pirata, o resultado mais comum é <strong>número banido</strong> — e a base inteira inalcançável.</p>
      <p>A {P} faz disparo em massa do jeito permitido — e resolve a parte que ninguém conta.</p>

      <h2>Como a {P} dispara sem risco</h2>
      <p>Toda campanha sai pela <strong>API oficial da Meta</strong>, com duas travas embutidas:</p>
      <ul>
        <li><b>Templates pré-aprovados:</b> a mensagem passa pela Meta antes de ir pra base — se aprovou, não tem risco de banimento.</li>
        <li><b>Só pra quem te conhece:</b> envio pra contatos que já falaram com você ou aceitaram receber — nada de lista fria que derruba a reputação do número.</li>
      </ul>
      <p>Você escolhe o segmento — quem comprou remédio controlado, quem fez orçamento e sumiu, quem agendou e não voltou — e a {P} dispara.</p>

      <h2>A parte que a {P} resolve e mais ninguém fala</h2>
      <p>Disparar é o fácil. O problema real vem depois: manda pra 2.000, recebe 300 respostas na mesma hora — e sua equipe tem 2 atendentes. A campanha vira 300 clientes no vácuo.</p>
      <p>Na {P}, <b>quem responde à campanha é atendido pela IA em segundos</b>: tira a dúvida, confirma o interesse e entrega pro vendedor só quem está pronto pra comprar. A campanha em massa finalmente converte em massa também.</p>

      <h2>Campanha boa vs. spam</h2>
      <ul>
        <li><b>Segmentada:</b> promoção de farmácia pra quem comprou remédio, não pra base inteira.</li>
        <li><b>Útil:</b> "seu exame ficou pronto" converte; "PROMOÇÃO IMPERDÍVEL" gera bloqueio.</li>
        <li><b>Com saída fácil:</b> "responda SAIR pra parar" protege sua reputação junto à Meta.</li>
      </ul>
      <p>Listas de transmissão gigantes e ferramentas via QR code continuam sendo o caminho do banimento — a {P} não usa nenhum dos dois.</p>""",
    "body_mavix": """          <p>A ideia é irresistível: escrever uma mensagem e mandar pra base inteira de clientes de uma vez. O problema é que quem faz isso pelo aplicativo ou por ferramenta pirata descobre rápido que o WhatsApp pune — e o número da empresa, que é o canal de vendas inteiro, some.</p>
          <p>Dá pra fazer <strong>disparo em massa do jeito permitido</strong> — e é assim que a {P} trabalha.</p>

          <h2>Como a {P} dispara sem arriscar seu número</h2>
          <p>Toda campanha sai pela <b>API oficial da Meta</b>, com duas travas de segurança embutidas:</p>
          <ul>
            <li><b>Templates pré-aprovados:</b> a mensagem passa pela Meta antes de ir pra base — se aprovou, não tem risco de banimento.</li>
            <li><b>Só pra quem te conhece:</b> o envio vai pra contatos que já falaram com você ou aceitaram receber — nada de lista comprada que derruba sua reputação.</li>
          </ul>
          <p>Você define o segmento — quem comprou remédio controlado, quem fez orçamento e sumiu, quem agendou e não voltou — e a campanha sai.</p>

          <h2>O segredo não é disparar. É responder</h2>
          <p>Aqui está o que separa uma campanha de um fiasco: manda pra 2.000, recebe 300 respostas na mesma hora. Se a resposta demora, a campanha queimou a base à toa.</p>
          <p>Na {P}, <b>quem responde à campanha cai direto na IA</b>: tira a dúvida do produto, confirma o interesse e agenda ou passa pro vendedor já qualificado. A campanha de milhares de envios vira dezenas de oportunidades reais — não dezenas de clientes ignorados.</p>

          <h2>O que uma boa campanha parece</h2>
          <p>"Seu exame ficou pronto, quer agendar o retorno?" converte. "PROMOÇÃO IMPERDÍVEL SÓ HOJE!!!" gera bloqueio e denúncia. A diferença entre aviso útil e spam é a diferença entre cliente engajado e número banido — a {P} ajuda a montar a mensagem do jeito certo.</p>""",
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
    "body": """      <p>"Quero um chatbot no WhatsApp, mas não sei programar." A {P} resolve isso sem você tocar em código — e sem você desenhar fluxo também.</p>

      <h2>O que "sem código" costuma significar</h2>
      <p>Construtores no-code deixam você montar o bot em blocos: cliente aperta 1 → vê cardápio, aperta 2 → fala com atendente. Pra perguntas previsíveis funciona. Os limites aparecem rápido:</p>
      <ul>
        <li><b>Cliente não segue roteiro:</b> escreve errado, mistura assuntos — e o bot trava no "digite 1 ou 2".</li>
        <li><b>Você vira o programador:</b> cada preço novo, cada promoção é um bloco pra editar. Pra sempre.</li>
        <li><b>Cara de robô:</b> cliente percebe em duas mensagens e muitos desistem.</li>
      </ul>

      <h2>Como a {P} faz diferente</h2>
      <p>Não existe fluxo desenhado: a <a href="{SOL_AGENTE}">IA é treinada com o seu negócio</a> — serviços, preços, agenda, tom de voz. O cliente escreve do jeito que quiser (<i>"tem aquele remédio que começa com dez?"</i>), ela entende, consulta e responde como uma atendente boa faria.</p>
      <p>E quando o assunto sai do escopo, ela transfere pro humano com o resumo da conversa — sem o cliente repetir nada.</p>

      <h2>Sem código e sem trabalho braçal</h2>
      <p>O "sem programar" da {P} vai além: você também não configura. A implantação é feita junto com você — API oficial da Meta, treinamento da IA com seus serviços e preços, testes — e em dias o robô está atendendo. Sua parte é só explicar como sua empresa funciona.</p>

      <h2>O que a {P} garante na entrega</h2>
      <ul>
        <li><b>API oficial da Meta</b> — número protegido por contrato, zero risco de banimento.</li>
        <li><b>Bot + equipe na mesma fila</b> — a IA e seus atendentes dividem a mesma caixa.</li>
        <li><b>Handoff com contexto</b> — quando passa pro humano, a conversa vai junto.</li>
        <li><b>Integração de verdade</b> — consulta agenda, catálogo e ERP, não só FAQ.</li>
      </ul>
      <p>É o que entregamos no <a href="../solucoes/whatsapp-chatbot.html">chatbot para WhatsApp</a> — a demonstração no link mostra exatamente o que o cliente vê.</p>""",
    "body_mavix": """          <p>Pesquisar "como criar chatbot pra WhatsApp sem programar" devolve uma enxurrada de tutoriais: ferramenta de fluxo, plugin de WordPress, robô de botões. Você pode montar um sozinho num fim de semana — a pergunta honesta é se vale o tempo.</p>

          <h2>O que você consegue montar sozinho</h2>
          <p>Construtores no-code deixam você desenhar o bot em blocos: cliente aperta 1 → vê cardápio, aperta 2 → fala com atendente. Pra perguntas previsíveis funciona. Os limites aparecem rápido:</p>
          <ul>
            <li><b>Cliente não segue roteiro:</b> escreve errado, mistura assuntos, pergunta o que você não previu — e o bot trava no "digite 1 ou 2".</li>
            <li><b>Você vira o programador:</b> cada preço novo, cada serviço, cada promoção é um bloco pra editar. Pra sempre.</li>
            <li><b>Robô de botão tem cara de robô:</b> cliente percebe em duas mensagens e muitos desistem na hora.</li>
          </ul>

          <h2>A diferença quando é IA de verdade</h2>
          <p>Na {P} não existe fluxo desenhado: a <a href="{SOL_AGENTE}">IA é treinada com o seu negócio</a> — serviços, preços, agenda, o jeito que sua empresa fala. O cliente escreve do jeito que quiser; ela entende, responde e age: agenda, confirma, qualifica. Quando o assunto sai do escopo, ela passa pro humano com o resumo pronto.</p>
          <p>E a manutenção some da sua mão: mudou o preço, a gente atualiza o treinamento — não um labirinto de blocos.</p>

          <h2>Sem código e sem trabalho braçal</h2>
          <p>O "sem programar" da {P} vai um passo além: você também não configura. A implantação é feita junto com você — API oficial da Meta, treinamento da IA, testes — e em dias o robô está atendendo. Sua parte é só contar como sua empresa trabalha.</p>
          <p>Pra quem quer testar antes: a conversa de demonstração no <a href="../solucoes/whatsapp-chatbot.html">WhatsApp + ChatBot</a> mostra exatamente o que o cliente vê.</p>""",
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
    body_mv = p.get("body_mavix") or p["body"]
    ctx["body"] = body_mv.replace("{P}", "Mavi").replace("{SOL_AGENTE}", "../solucoes/agente-de-ia.html")
    html = MAVIX_HEAD.format(**ctx)
    write(os.path.join(ROOT, "mavix", "public", "blog", p["slug"] + ".html"), html)

    print("ok", p["slug"])
