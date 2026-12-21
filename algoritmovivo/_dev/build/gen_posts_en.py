# -*- coding: utf-8 -*-
# Gera o blog EN (/en/blog/) — index + posts em ingles.
import os, io

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "public", "en", "blog")

EN_HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — Algoritmo Vivo Blog</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="https://algoritmovivo.com.br/en/blog/{slug}.html" />
  <link rel="alternate" hreflang="en" href="https://algoritmovivo.com.br/en/blog/{slug}.html" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#0ea9de" />
  <link rel="icon" type="image/png" sizes="48x48" href="../../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../../assets/img/apple-touch-icon.png" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Algoritmo Vivo" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="https://algoritmovivo.com.br/en/blog/{slug}.html" />
  <meta property="og:image" content="https://algoritmovivo.com.br/assets/img/og-image.png" />
  <meta property="og:locale" content="en_US" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preload" href="../../assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="../../assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link href="../../assets/css/fonts.css" rel="stylesheet" />
  <link rel="stylesheet" href="../../assets/css/style.min.css?v=20261220" />
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": "BlogPosting",
        "@id": "https://algoritmovivo.com.br/en/blog/{slug}.html#article",
        "headline": "{title}",
        "description": "{desc}",
        "datePublished": "{date_iso}",
        "dateModified": "{date_iso}",
        "inLanguage": "en",
        "author": {{ "@id": "https://algoritmovivo.com.br/#organization" }},
        "publisher": {{ "@id": "https://algoritmovivo.com.br/#organization" }},
        "mainEntityOfPage": "https://algoritmovivo.com.br/en/blog/{slug}.html",
        "image": "https://algoritmovivo.com.br/assets/img/og-image.png"
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://algoritmovivo.com.br/en/" }},
          {{ "@type": "ListItem", "position": 2, "name": "Blog", "item": "https://algoritmovivo.com.br/en/blog/" }},
          {{ "@type": "ListItem", "position": 3, "name": "{crumb}", "item": "https://algoritmovivo.com.br/en/blog/{slug}.html" }}
        ]
      }}
    ]
  }}
  </script>
  <script>!function(w,d,s,u){{if(w.oaiq)return;var q=function(){{q.q.push(arguments)}};q.q=[];w.oaiq=q;var j=d.createElement(s);j.async=1;j.src=u;var f=d.getElementsByTagName(s)[0];f.parentNode.insertBefore(j,f);}}(window,document,"script","https://bzrcdn.openai.com/sdk/oaiq.min.js");oaiq("init",{{pixelId:"4EchFnQuSPkStQP58Qtx2H",debug:false}});</script>
</head>
<body>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="../index.html" class="brand" aria-label="Algoritmo Vivo — home">
        <img src="../../assets/img/logo.png" alt="Algoritmo Vivo logo" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="../index.html#solucoes" class="nav__link">Solutions</a></li>
          <li><a href="./" class="nav__link">Blog</a></li>
          <li><a href="../index.html#faq" class="nav__link">FAQ</a></li>
          <li><a href="../index.html#contato" class="nav__link">Contact</a></li>
        </ul>
        <a href="../index.html#contato" class="btn btn--primary nav__cta">Talk to us</a>
      </nav>
      <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>

  <main>
    <section class="page-head">
      <div class="container page-head__inner">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">Home</a>
          <span class="sep">/</span>
          <a href="./">Blog</a>
          <span class="sep">/</span>
          <span class="current">{crumb}</span>
        </nav>
        <h1>{title}</h1>
        <div class="article-meta">
          <span>{date_en}</span>
          <span>{read_time} min read</span>
        </div>
      </div>
    </section>

    <article class="container article-body">
{body}
      <div style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">About Algoritmo Vivo</b> — AI automation and omnichannel systems company, creator of the Mavix platform. From São Luís, Brazil, to the world. Stop losing customers.</p>
      </div>
    </article>

    <section class="section" style="padding-top:0;">
      <div class="container">
        <div class="servico-cta">
          <p>{cta_txt}</p>
          <a href="{cta_href}" class="btn btn--primary btn--lg">Talk to a specialist</a>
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
        <img src="../../assets/img/logo.png" alt="Algoritmo Vivo logo" class="footer__logo" width="44" height="44" loading="lazy" decoding="async" />
        <p>Company specialized in AI automation and omnichannel systems. Creator of the Mavix platform.</p>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Company</strong>
        <a href="../index.html#o-que-fazemos">What we do</a>
        <a href="../index.html#solucoes">Solutions</a>
        <a href="./">Blog</a>
        <a href="../index.html#contato">Contact</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Solutions</strong>
        <a href="../index.html#solucoes">WhatsApp Chatbot</a>
        <a href="../index.html#solucoes">AI Agents</a>
        <a href="../index.html#solucoes">Voicebot</a>
        <a href="../index.html#solucoes">ERP Integration</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Tools</strong>
        <a href="../../ferramentas/gerador-de-link-whatsapp/">Gerador de link WhatsApp</a>
        <a href="../../ferramentas/gerador-de-qr-code-whatsapp/">Gerador de QR code</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-cobranca/">Mensagem de cobrança</a>
        <a href="../../ferramentas/mensagens-prontas-whatsapp/">Mensagens prontas</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-confirmacao/">Confirmação de consulta</a>
        <a href="../../ferramentas/calculadora-de-inadimplencia/">Calculadora de inadimplência</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Contact</strong>
        <a href="mailto:contato@algoritmovivo.com.br">contato@algoritmovivo.com.br</a>
        <a href="https://wa.me/5598996157203" target="_blank" rel="noopener">+55 (98) 99615-7203</a>
        <a href="https://www.instagram.com/mavixtecnologia/" target="_blank" rel="noopener">Instagram</a>
      </div>
    </div>
    <div class="footer__bar">
      <div class="container footer__bar-inner">
        <span>© 2026 Algoritmo Vivo Ltda · CNPJ 58.647.562/0001-01</span>
        <span>Made with 💚 in São Luís - MA, Brazil</span>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/5598996157203?text=I%20want%20to%20see%20WhatsApp%20automation%20working%20in%20my%20company" target="_blank" rel="noopener" class="whatsapp-float" aria-label="Chat on WhatsApp">
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.4.4-.5.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
  </a>

  <div class="cookie-banner" id="cookie-banner" hidden>
    <div class="cookie-banner__inner">
      <p>🍪 We use cookies to measure traffic and improve the site. See our <a href="../../privacidade.html">Privacy Policy</a>.</p>
      <div class="cookie-banner__actions">
        <button class="btn btn--ghost" id="cookie-reject">Decline</button>
        <button class="btn btn--primary" id="cookie-accept">Accept</button>
      </div>
    </div>
  </div>

  <script>
    window.MAVI_TRACKING = {{ gtmId: '', ga4Id: 'G-3VN01CWXJ0' }};
  </script>
  <script src="../../assets/js/tracking.min.js?v=20261220" defer></script>
  <script src="../../assets/js/cookies.min.js?v=20261220" defer></script>
  <script src="../../assets/js/main.min.js?v=20261221" defer></script>
</body>
</html>
"""

INDEX = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Blog — AI Automation, WhatsApp & Omnichannel | Algoritmo Vivo</title>
  <meta name="description" content="Practical guides on AI in customer service, WhatsApp Business API, omnichannel support and automation for companies." />
  <link rel="canonical" href="https://algoritmovivo.com.br/en/blog/" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#0ea9de" />
  <link rel="icon" type="image/png" sizes="48x48" href="../../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../../assets/img/apple-touch-icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Algoritmo Vivo" />
  <meta property="og:title" content="Algoritmo Vivo Blog — AI Automation" />
  <meta property="og:description" content="Practical guides on AI in customer service, WhatsApp and omnichannel support." />
  <meta property="og:url" content="https://algoritmovivo.com.br/en/blog/" />
  <meta property="og:image" content="https://algoritmovivo.com.br/assets/img/og-image.png" />
  <meta property="og:locale" content="en_US" />
  <link rel="preload" href="../../assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="../../assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link href="../../assets/css/fonts.css" rel="stylesheet" />
  <link rel="stylesheet" href="../../assets/css/style.min.css?v=20261220" />
  <script>!function(w,d,s,u){if(w.oaiq)return;var q=function(){q.q.push(arguments)};q.q=[];w.oaiq=q;var j=d.createElement(s);j.async=1;j.src=u;var f=d.getElementsByTagName(s)[0];f.parentNode.insertBefore(j,f);}(window,document,"script","https://bzrcdn.openai.com/sdk/oaiq.min.js");oaiq("init",{pixelId:"4EchFnQuSPkStQP58Qtx2H",debug:false});</script>
</head>
<body>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="../index.html" class="brand" aria-label="Algoritmo Vivo — home">
        <img src="../../assets/img/logo.png" alt="Algoritmo Vivo logo" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="../index.html#solucoes" class="nav__link">Solutions</a></li>
          <li><a href="./" class="nav__link">Blog</a></li>
          <li><a href="../index.html#faq" class="nav__link">FAQ</a></li>
          <li><a href="../index.html#contato" class="nav__link">Contact</a></li>
        </ul>
        <a href="../index.html#contato" class="btn btn--primary nav__cta">Talk to us</a>
      </nav>
      <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>

  <main>
    <section class="page-head">
      <div class="container page-head__inner">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="../index.html">Home</a>
          <span class="sep">/</span>
          <span class="current">Blog</span>
        </nav>
        <h1>Blog</h1>
        <div class="article-meta"><span>Automation, AI and customer service</span></div>
      </div>
    </section>

    <section class="section" style="padding-top:0;">
      <div class="container">
        <div class="blog-grid">
{cards}
        </div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="container footer__inner">
      <div class="footer__brand">
        <img src="../../assets/img/logo.png" alt="Algoritmo Vivo logo" class="footer__logo" width="44" height="44" loading="lazy" decoding="async" />
        <p>Company specialized in AI automation and omnichannel systems. Creator of the Mavix platform.</p>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Company</strong>
        <a href="../index.html#o-que-fazemos">What we do</a>
        <a href="../index.html#solucoes">Solutions</a>
        <a href="./">Blog</a>
        <a href="../index.html#contato">Contact</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Solutions</strong>
        <a href="../index.html#solucoes">WhatsApp Chatbot</a>
        <a href="../index.html#solucoes">AI Agents</a>
        <a href="../index.html#solucoes">Voicebot</a>
        <a href="../index.html#solucoes">ERP Integration</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Tools</strong>
        <a href="../../ferramentas/gerador-de-link-whatsapp/">Gerador de link WhatsApp</a>
        <a href="../../ferramentas/gerador-de-qr-code-whatsapp/">Gerador de QR code</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-cobranca/">Mensagem de cobrança</a>
        <a href="../../ferramentas/mensagens-prontas-whatsapp/">Mensagens prontas</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-confirmacao/">Confirmação de consulta</a>
        <a href="../../ferramentas/calculadora-de-inadimplencia/">Calculadora de inadimplência</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Contact</strong>
        <a href="mailto:contato@algoritmovivo.com.br">contato@algoritmovivo.com.br</a>
        <a href="https://wa.me/5598996157203" target="_blank" rel="noopener">+55 (98) 99615-7203</a>
        <a href="https://www.instagram.com/mavixtecnologia/" target="_blank" rel="noopener">Instagram</a>
      </div>
    </div>
    <div class="footer__bar">
      <div class="container footer__bar-inner">
        <span>© 2026 Algoritmo Vivo Ltda · CNPJ 58.647.562/0001-01</span>
        <span>Made with 💚 in São Luís - MA, Brazil</span>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/5598996157203?text=I%20want%20to%20see%20automation%20working" target="_blank" rel="noopener" class="whatsapp-float" aria-label="Chat on WhatsApp">
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.4.4-.5.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
  </a>

  <div class="cookie-banner" id="cookie-banner" hidden>
    <div class="cookie-banner__inner">
      <p>🍪 We use cookies to measure traffic and improve the site. See our <a href="../../privacidade.html">Privacy Policy</a>.</p>
      <div class="cookie-banner__actions">
        <button class="btn btn--ghost" id="cookie-reject">Decline</button>
        <button class="btn btn--primary" id="cookie-accept">Accept</button>
      </div>
    </div>
  </div>

  <script>
    window.MAVI_TRACKING = { gtmId: '', ga4Id: 'G-3VN01CWXJ0' };
  </script>
  <script src="../../assets/js/tracking.min.js?v=20261220" defer></script>
  <script src="../../assets/js/cookies.min.js?v=20261220" defer></script>
  <script src="../../assets/js/main.min.js?v=20261221" defer></script>
</body>
</html>
"""

POSTS = [
  {
    "slug": "multiple-agents-whatsapp",
    "title": "Multiple agents on one WhatsApp number: a single number for your whole team",
    "desc": "One WhatsApp number answered by the entire team: what the app allows, where it falls short, and how Mavix adds a real queue, history and supervision.",
    "crumb": "Multiple agents on WhatsApp",
    "date_iso": "2026-12-21", "date_en": "December 21, 2026", "read_time": 6,
    "cta_txt": "Your whole team on <b>one number</b>, with a queue and centralized history.",
    "cta_href": "../index.html#contato",
    "tag": "WhatsApp", "card_desc": "A single number answered by the entire team — queue, history and real supervision on the official API.",
    "related": """          <a class="related__link" href="whatsapp-chatbot-no-code.html"><b>No-code chatbot</b><small>No programming, no flow drawing</small></a>
          <a class="related__link" href="whatsapp-bulk-messaging.html"><b>Bulk messaging</b><small>Campaigns without ban risk</small></a>
          <a class="related__link" href="../index.html#contato"><b>See a live demo</b><small>The AI answering in real time</small></a>""",
    "body": """      <p>Familiar scene: the company's WhatsApp lives on a phone sitting on the counter. When two customers message at once, one waits. When the phone's owner goes to lunch, nobody answers. And when a salesperson uses their own number, the conversation — and the customer — leaves with them.</p>
      <p>Mavix solves exactly that: <strong>one number, the whole team answering, no customer ever repeating their story.</strong></p>

      <h2>What Mavix does with your number</h2>
      <p>We connect your WhatsApp to the <strong>official Meta API</strong> — the number stops being an app on a phone and becomes a company channel. From there:</p>
      <ul>
        <li><b>Every message lands in one queue:</b> Mavix routes it to an available agent — no more "WhatsApp is with so-and-so."</li>
        <li><b>Transfers with context:</b> one agent hands the conversation to another with the full history — the customer never repeats themselves.</li>
        <li><b>Managers see everything:</b> who answered, how fast, how many conversations fell behind.</li>
        <li><b>The conversation belongs to the company:</b> salesperson leaves? The history and customers stay on the platform.</li>
      </ul>

      <h2>And before the queue, AI already solved half of it</h2>
      <p>Mavix's edge: before a message even reaches an agent, the AI replies in seconds — business hours, pricing, availability, scheduling. Only what truly needs a person goes through: negotiation, complex cases, a customer asking to talk to someone.</p>
      <p>In practice, a team of 2 handles volume like a team of 6 — even on a Sunday night.</p>

      <h2>Why not just use the app on multiple devices</h2>
      <p>WhatsApp Business allows up to 4 linked devices on the same number — fine to start, but no queue, no transfers and no supervision: every message appears for everyone and nobody knows who took what. And tools that connect via QR code put your number at risk of a ban — Meta detects the pattern and your sales channel vanishes overnight.</p>
      <p>Your current number becomes that channel in days, with implementation done together with you.</p>""",
  },
  {
    "slug": "whatsapp-bulk-messaging",
    "title": "Bulk messaging on WhatsApp without getting banned",
    "desc": "How to run WhatsApp bulk campaigns the official way: approved templates, opt-in and the Meta API — and what happens when your base replies.",
    "crumb": "Bulk messaging",
    "date_iso": "2026-12-21", "date_en": "December 21, 2026", "read_time": 6,
    "cta_txt": "Bulk campaigns <b>without ban risk</b> — with AI answering whoever replies.",
    "cta_href": "../index.html#contato",
    "tag": "WhatsApp", "card_desc": "Approved templates, opt-in and the official API — plus what to do when your base replies all at once.",
    "related": """          <a class="related__link" href="multiple-agents-whatsapp.html"><b>Multiple agents</b><small>One number for the whole team</small></a>
          <a class="related__link" href="whatsapp-chatbot-no-code.html"><b>No-code chatbot</b><small>No programming, no flow drawing</small></a>
          <a class="related__link" href="../index.html#contato"><b>See a live demo</b><small>The AI answering in real time</small></a>""",
    "body": """      <p>You have 2,000 contacts who already bought from you and want to announce a promotion. Through the app or a shady tool, the most common outcome is a <strong>banned number</strong> — and your entire base out of reach.</p>
      <p>Mavix runs bulk sends the permitted way — and solves the part nobody talks about.</p>

      <h2>How Mavix sends without risk</h2>
      <p>Every campaign goes through the <strong>official Meta API</strong>, with two built-in safety guards:</p>
      <ul>
        <li><b>Pre-approved templates:</b> the message is reviewed by Meta before it reaches your base — if it was approved, there is no ban risk.</li>
        <li><b>Only to people who know you:</b> sends go to contacts who already talked to you or opted in — no cold lists that sink your number's reputation.</li>
      </ul>
      <p>You pick the segment — past buyers, quote requests that went cold, no-shows — and Mavix fires.</p>

      <h2>The part Mavix solves that nobody mentions</h2>
      <p>Sending is the easy part. The real problem comes after: you send to 2,000, get 300 replies in the same hour — and your team has 2 agents. The campaign turns into 300 unanswered customers.</p>
      <p>With Mavix, <b>whoever replies to the campaign gets answered by AI in seconds</b>: it handles the question, confirms interest and hands the salesperson only people ready to buy. Your mass campaign finally converts at scale too.</p>

      <h2>Good campaign vs. spam</h2>
      <ul>
        <li><b>Segmented:</b> an offer to people who bought that product, not the whole base.</li>
        <li><b>Useful:</b> "your test results are ready" converts; "UNMISSABLE PROMO" earns blocks.</li>
        <li><b>Easy opt-out:</b> "reply STOP to unsubscribe" protects your reputation with Meta.</li>
      </ul>
      <p>Giant broadcast lists and QR-code tools remain the road to a ban — Mavix uses neither.</p>""",
  },
  {
    "slug": "whatsapp-chatbot-no-code",
    "title": "WhatsApp chatbot without coding: what actually works",
    "desc": "Build a WhatsApp chatbot with no code: what no-code builders deliver, where they fall short, and how to get a bot that truly talks.",
    "crumb": "No-code chatbot",
    "date_iso": "2026-12-21", "date_en": "December 21, 2026", "read_time": 6,
    "cta_txt": "A WhatsApp chatbot with <b>zero lines of code</b> — we implement it for you.",
    "cta_href": "../index.html#contato",
    "tag": "Chatbot", "card_desc": "No-code builders, where they fall short, and the leap to AI that truly converses.",
    "related": """          <a class="related__link" href="multiple-agents-whatsapp.html"><b>Multiple agents</b><small>One number for the whole team</small></a>
          <a class="related__link" href="whatsapp-bulk-messaging.html"><b>Bulk messaging</b><small>Campaigns without ban risk</small></a>
          <a class="related__link" href="../index.html#contato"><b>See a live demo</b><small>The AI answering in real time</small></a>""",
    "body": """      <p>"I want a chatbot on WhatsApp, but I can't code." Mavix solves that without you touching a line of code — and without drawing flows either.</p>

      <h2>What "no-code" usually means</h2>
      <p>No-code builders let you assemble the bot in blocks: the customer presses 1 → sees a menu, presses 2 → talks to an agent. For predictable questions it works. The limits show up fast:</p>
      <ul>
        <li><b>Customers don't follow the script:</b> they type freely, mix topics — and the bot gets stuck at "press 1 or 2."</li>
        <li><b>You become the programmer:</b> every new price, every promo means editing blocks. Forever.</li>
        <li><b>It feels robotic:</b> customers notice in two messages and many drop off.</li>
      </ul>

      <h2>How Mavix does it differently</h2>
      <p>There is no drawn flow: the <b>AI is trained on your business</b> — services, pricing, schedule, tone of voice. Customers write however they want, the AI understands, checks and answers like a good agent would.</p>
      <p>And when the topic goes beyond it, the AI hands off to a human with a summary of the conversation — the customer repeats nothing.</p>

      <h2>No code and no heavy lifting</h2>
      <p>Mavix's "no code" goes further: you don't configure anything either. Implementation is done together with you — official Meta API, AI training on your services and prices, testing — and within days the bot is live. Your only job is explaining how your company works.</p>

      <h2>What Mavix guarantees on delivery</h2>
      <ul>
        <li><b>Official Meta API</b> — your number protected by contract, zero ban risk.</li>
        <li><b>Bot + team on the same queue</b> — the AI and your agents share one inbox.</li>
        <li><b>Transfers with context</b> — when it hands off, the conversation goes along.</li>
        <li><b>Real integration</b> — checks your schedule, catalog and ERP, not just FAQs.</li>
      </ul>
      <p>Talk to us to see exactly what your customers would experience.</p>""",
  },
]

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

cards = []
for p in POSTS:
    cards.append(
        '          <a class="post-card" href="{0}.html">\n'
        '            <span class="post-card__tag">{1}</span>\n'
        '            <h2>{2}</h2>\n'
        '            <p>{3}</p>\n'
        '            <span class="post-card__meta">{4} · {5} min read</span>\n'
        '          </a>'.format(p["slug"], p["tag"], p["title"], p["card_desc"], p["date_en"], p["read_time"])
    )

write(os.path.join(OUT, "index.html"), INDEX.replace("{cards}", "\n".join(cards)))

for p in POSTS:
    html = EN_HEAD.format(
        title=p["title"], desc=p["desc"], slug=p["slug"], crumb=p["crumb"],
        date_iso=p["date_iso"], date_en=p["date_en"], read_time=p["read_time"],
        cta_txt=p["cta_txt"], cta_href=p["cta_href"], related=p["related"], body=p["body"],
    )
    write(os.path.join(OUT, p["slug"] + ".html"), html)
    print("ok", p["slug"])
print("ok index")
