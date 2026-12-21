# -*- coding: utf-8 -*-
# Gera blogs IT (/it/blog/) e PT-PT (/pt/blog/).
# IT: sem home/LP local — CTA direto pro wa.me, links de soluções -> /en/.
# PT: CTA -> /lp/whatsapp/ (LP PT-BR serve pt-PT), links -> home raiz.
import os, io

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

SHELL = """<!DOCTYPE html>
<html lang="{lang_attr}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — {t_blog_title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="https://algoritmovivo.com.br/{locale}/blog/{slug}.html" />
  <link rel="alternate" hreflang="{lang_attr}" href="https://algoritmovivo.com.br/{locale}/blog/{slug}.html" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#0ea9de" />
  <link rel="icon" type="image/png" sizes="48x48" href="../../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../../assets/img/apple-touch-icon.png" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Algoritmo Vivo" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="https://algoritmovivo.com.br/{locale}/blog/{slug}.html" />
  <meta property="og:image" content="https://algoritmovivo.com.br/assets/img/og-image.png" />
  <meta property="og:locale" content="{og_locale}" />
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
        "@id": "https://algoritmovivo.com.br/{locale}/blog/{slug}.html#article",
        "headline": "{title}",
        "description": "{desc}",
        "datePublished": "{date_iso}",
        "dateModified": "{date_iso}",
        "inLanguage": "{lang_attr}",
        "author": {{ "@id": "https://algoritmovivo.com.br/#organization" }},
        "publisher": {{ "@id": "https://algoritmovivo.com.br/#organization" }},
        "mainEntityOfPage": "https://algoritmovivo.com.br/{locale}/blog/{slug}.html",
        "image": "https://algoritmovivo.com.br/assets/img/og-image.png"
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "{t_home}", "item": "{home_url}" }},
          {{ "@type": "ListItem", "position": 2, "name": "Blog", "item": "https://algoritmovivo.com.br/{locale}/blog/" }},
          {{ "@type": "ListItem", "position": 3, "name": "{crumb}", "item": "https://algoritmovivo.com.br/{locale}/blog/{slug}.html" }}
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
      <a href="{home_href}" class="brand" aria-label="{t_brand_aria}">
        <img src="../../assets/img/logo.png" alt="{t_logo_alt}" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="{solutions_href}" class="nav__link">{t_solutions}</a></li>
          <li><a href="./" class="nav__link">Blog</a></li>
          <li><a href="{contact_href}" class="nav__link">{t_contact}</a></li>
        </ul>
        <a href="{cta_nav_href}" class="btn btn--primary nav__cta">{t_nav_cta}</a>
      </nav>
      <button class="burger" id="burger" aria-label="{t_menu}" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>

  <main>
    <section class="page-head">
      <div class="container page-head__inner">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="{home_href}">{t_home}</a>
          <span class="sep">/</span>
          <a href="./">Blog</a>
          <span class="sep">/</span>
          <span class="current">{crumb}</span>
        </nav>
        <h1>{title}</h1>
        <div class="article-meta">
          <span>{date_local}</span>
          <span>{read_time} {t_read}</span>
        </div>
      </div>
    </section>

    <article class="container article-body">
{body}
      <div style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">{t_about_title}</b> — {t_about}</p>
      </div>
    </article>

    <section class="section" style="padding-top:0;">
      <div class="container">
        <div class="servico-cta">
          <p>{cta_txt}</p>
          <a href="{cta_href}" class="btn btn--primary btn--lg">{t_cta_btn}</a>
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
        <img src="../../assets/img/logo.png" alt="{t_logo_alt}" class="footer__logo" width="44" height="44" loading="lazy" decoding="async" />
        <p>{t_footer_brand}</p>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">{t_company}</strong>
        <a href="{solutions_href}">{t_solutions}</a>
        <a href="./">Blog</a>
        <a href="{contact_href}">{t_contact}</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">{t_tools}</strong>
        <a href="../../ferramentas/gerador-de-link-whatsapp/">Gerador de link WhatsApp</a>
        <a href="../../ferramentas/gerador-de-qr-code-whatsapp/">Gerador de QR code</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-cobranca/">Mensagem de cobrança</a>
        <a href="../../ferramentas/mensagens-prontas-whatsapp/">Mensagens prontas</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-confirmacao/">Confirmação de consulta</a>
        <a href="../../ferramentas/calculadora-de-inadimplencia/">Calculadora de inadimplência</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">{t_contact}</strong>
        <a href="mailto:contato@algoritmovivo.com.br">contato@algoritmovivo.com.br</a>
        <a href="https://wa.me/5598996157203" target="_blank" rel="noopener">+55 (98) 99615-7203</a>
        <a href="https://www.instagram.com/mavixtecnologia/" target="_blank" rel="noopener">Instagram</a>
      </div>
    </div>
    <div class="footer__bar">
      <div class="container footer__bar-inner">
        <span>© 2026 Algoritmo Vivo Ltda · CNPJ 58.647.562/0001-01</span>
        <span>{t_made}</span>
      </div>
    </div>
  </footer>

  <a href="{wame_href}" target="_blank" rel="noopener" class="whatsapp-float" aria-label="{t_wame_aria}">
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.4.4-.5.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
  </a>

  <div class="cookie-banner" id="cookie-banner" hidden>
    <div class="cookie-banner__inner">
      <p>🍪 {t_cookie} <a href="../../privacidade.html">{t_cookie_link}</a>.</p>
      <div class="cookie-banner__actions">
        <button class="btn btn--ghost" id="cookie-reject">{t_reject}</button>
        <button class="btn btn--primary" id="cookie-accept">{t_accept}</button>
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
<html lang="{lang_attr}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{idx_title}</title>
  <meta name="description" content="{idx_desc}" />
  <link rel="canonical" href="https://algoritmovivo.com.br/{locale}/blog/" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#0ea9de" />
  <link rel="icon" type="image/png" sizes="48x48" href="../../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../../assets/img/apple-touch-icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Algoritmo Vivo" />
  <meta property="og:title" content="{idx_title}" />
  <meta property="og:description" content="{idx_desc}" />
  <meta property="og:url" content="https://algoritmovivo.com.br/{locale}/blog/" />
  <meta property="og:image" content="https://algoritmovivo.com.br/assets/img/og-image.png" />
  <meta property="og:locale" content="{og_locale}" />
  <link rel="preload" href="../../assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="../../assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link href="../../assets/css/fonts.css" rel="stylesheet" />
  <link rel="stylesheet" href="../../assets/css/style.min.css?v=20261220" />
  <script>!function(w,d,s,u){{if(w.oaiq)return;var q=function(){{q.q.push(arguments)}};q.q=[];w.oaiq=q;var j=d.createElement(s);j.async=1;j.src=u;var f=d.getElementsByTagName(s)[0];f.parentNode.insertBefore(j,f);}}(window,document,"script","https://bzrcdn.openai.com/sdk/oaiq.min.js");oaiq("init",{{pixelId:"4EchFnQuSPkStQP58Qtx2H",debug:false}});</script>
</head>
<body>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="{home_href}" class="brand" aria-label="{t_brand_aria}">
        <img src="../../assets/img/logo.png" alt="{t_logo_alt}" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="{solutions_href}" class="nav__link">{t_solutions}</a></li>
          <li><a href="./" class="nav__link">Blog</a></li>
          <li><a href="{contact_href}" class="nav__link">{t_contact}</a></li>
        </ul>
        <a href="{cta_nav_href}" class="btn btn--primary nav__cta">{t_nav_cta}</a>
      </nav>
      <button class="burger" id="burger" aria-label="{t_menu}" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>

  <main>
    <section class="page-head">
      <div class="container page-head__inner">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="{home_href}">{t_home}</a>
          <span class="sep">/</span>
          <span class="current">Blog</span>
        </nav>
        <h1>Blog</h1>
        <div class="article-meta"><span>{idx_tagline}</span></div>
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
        <img src="../../assets/img/logo.png" alt="{t_logo_alt}" class="footer__logo" width="44" height="44" loading="lazy" decoding="async" />
        <p>{t_footer_brand}</p>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">{t_company}</strong>
        <a href="{solutions_href}">{t_solutions}</a>
        <a href="./">Blog</a>
        <a href="{contact_href}">{t_contact}</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">{t_tools}</strong>
        <a href="../../ferramentas/gerador-de-link-whatsapp/">Gerador de link WhatsApp</a>
        <a href="../../ferramentas/gerador-de-qr-code-whatsapp/">Gerador de QR code</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-cobranca/">Mensagem de cobrança</a>
        <a href="../../ferramentas/mensagens-prontas-whatsapp/">Mensagens prontas</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-confirmacao/">Confirmação de consulta</a>
        <a href="../../ferramentas/calculadora-de-inadimplencia/">Calculadora de inadimplência</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">{t_contact}</strong>
        <a href="mailto:contato@algoritmovivo.com.br">contato@algoritmovivo.com.br</a>
        <a href="https://wa.me/5598996157203" target="_blank" rel="noopener">+55 (98) 99615-7203</a>
        <a href="https://www.instagram.com/mavixtecnologia/" target="_blank" rel="noopener">Instagram</a>
      </div>
    </div>
    <div class="footer__bar">
      <div class="container footer__bar-inner">
        <span>© 2026 Algoritmo Vivo Ltda · CNPJ 58.647.562/0001-01</span>
        <span>{t_made}</span>
      </div>
    </div>
  </footer>

  <a href="{wame_href}" target="_blank" rel="noopener" class="whatsapp-float" aria-label="{t_wame_aria}">
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.4.4-.5.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
  </a>

  <div class="cookie-banner" id="cookie-banner" hidden>
    <div class="cookie-banner__inner">
      <p>🍪 {t_cookie} <a href="../../privacidade.html">{t_cookie_link}</a>.</p>
      <div class="cookie-banner__actions">
        <button class="btn btn--ghost" id="cookie-reject">{t_reject}</button>
        <button class="btn btn--primary" id="cookie-accept">{t_accept}</button>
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

# ---------- copys por locale ----------

IT_POSTS = [
  {
    "slug": "piu-operatori-whatsapp",
    "title": "Più operatori sullo stesso numero WhatsApp: un solo numero per tutto il team",
    "desc": "Un numero di WhatsApp gestito da tutto il team: cosa permette l'app, dove cade e come Mavix porta coda, cronologia e supervisione reali.",
    "crumb": "Più operatori su WhatsApp",
    "date_iso": "2026-12-21", "date_local": "21 dicembre 2026", "read_time": 6,
    "cta_txt": "Tutto il team su <b>un solo numero</b>, con coda e cronologia centralizzate.",
    "cta_href": "{WAME}",
    "tag": "WhatsApp", "card_desc": "Un solo numero gestito da tutto il team — coda, cronologia e supervisione reali sull'API ufficiale.",
    "related": """          <a class="related__link" href="chatbot-whatsapp-senza-codice.html"><b>Chatbot senza codice</b><small>Niente programmazione né flussi da disegnare</small></a>
          <a class="related__link" href="invii-di-massa-whatsapp.html"><b>Invii di massa</b><small>Campagne senza rischio di ban</small></a>""",
    "body": """      <p>Scena familiare: il WhatsApp aziendale vive su un telefono appoggiato al bancone. Quando scrivono due clienti insieme, uno aspetta. Quando il proprietario del telefono va in pausa, nessuno risponde. E quando un venditore usa il proprio numero, la conversazione — e il cliente — se ne va con lui.</p>
      <p>Mavix risolve esattamente questo: <strong>un solo numero, tutto il team che risponde, nessun cliente che ripete la sua storia.</strong></p>

      <h2>Cosa fa Mavix con il suo numero</h2>
      <p>Colleghiamo il suo WhatsApp all'<strong>API ufficiale di Meta</strong>: il numero smette di essere un'app su un telefono e diventa un canale dell'azienda. Da lì:</p>
      <ul>
        <li><b>Ogni messaggio entra in un'unica coda:</b> Mavix lo assegna all'operatore libero — niente più "il WhatsApp ce l'ha Marco".</li>
        <li><b>Trasferimenti con contesto:</b> un operatore passa la chat a un collega con tutta la cronologia — il cliente non ripete nulla.</li>
        <li><b>Il responsabile vede tutto:</b> chi ha risposto, in quanto tempo, quante conversazioni sono rimaste indietro.</li>
        <li><b>La conversazione resta all'azienda:</b> il venditore se ne va? Storico e clienti restano sulla piattaforma.</li>
      </ul>

      <h2>E prima della coda, l'IA ha già risolto metà del lavoro</h2>
      <p>Il vantaggio di Mavix: prima ancora che il messaggio arrivi a un operatore, l'IA risponde in pochi secondi — orari, prezzi, disponibilità, prenotazioni. Agli umani passa solo ciò che richiede davvero una persona: trattative, casi complessi, clienti che chiedono di parlare con qualcuno.</p>
      <p>In pratica, un team di 2 gestisce il volume di un team di 6 — anche la domenica sera.</p>

      <h2>Perché non basta l'app su più dispositivi</h2>
      <p>WhatsApp Business permette fino a 4 dispositivi collegati allo stesso numero — va bene per iniziare, ma senza coda, senza trasferimenti e senza supervisione: ogni messaggio compare a tutti e nessuno sa chi ha preso cosa. E gli strumenti che si collegano tramite codice QR espongono il numero al ban: Meta rileva il pattern e il canale vendite sparisce da un giorno all'altro.</p>
      <p>Il suo numero attuale diventa quel canale in pochi giorni, con l'implementazione fatta insieme a lei.</p>""",
  },
  {
    "slug": "invii-di-massa-whatsapp",
    "title": "Invii di massa su WhatsApp senza rischio di ban",
    "desc": "Come fare invii multipli su WhatsApp in modo ufficiale: modelli approvati, opt-in e API di Meta — e cosa succede quando la base risponde.",
    "crumb": "Invii di massa",
    "date_iso": "2026-12-21", "date_local": "21 dicembre 2026", "read_time": 6,
    "cta_txt": "Campagne massive <b>senza rischio di ban</b> — con l'IA che risponde a chi replica.",
    "cta_href": "{WAME}",
    "tag": "WhatsApp", "card_desc": "Modelli approvati, opt-in e API ufficiale — e cosa fare quando la base risponde tutta insieme.",
    "related": """          <a class="related__link" href="piu-operatori-whatsapp.html"><b>Più operatori</b><small>Un numero per tutto il team</small></a>
          <a class="related__link" href="chatbot-whatsapp-senza-codice.html"><b>Chatbot senza codice</b><small>Niente programmazione né flussi</small></a>""",
    "body": """      <p>Ha 2.000 contatti che hanno già comprato e vuole avvisarli di una promozione. Tramite l'app o uno strumento non autorizzato, l'esito più comune è il <strong>numero bannato</strong> — e l'intera base fuori portata.</p>
      <p>Mavix esegue gli invii di massa nel modo consentito — e risolve la parte di cui nessuno parla.</p>

      <h2>Come Mavix invia senza rischi</h2>
      <p>Ogni campagna passa dall'<strong>API ufficiale di Meta</strong>, con due protezioni integrate:</p>
      <ul>
        <li><b>Modelli pre-approvati:</b> il messaggio viene validato da Meta prima di raggiungere la base — se è approvato, il ban non è un rischio.</li>
        <li><b>Solo a chi la conosce:</b> gli invii vanno a contatti che hanno già parlato con lei o hanno accettato di ricevere — niente liste fredde che affondano la reputazione del numero.</li>
      </ul>
      <p>Sceglie il segmento — chi ha comprato, chi ha chiesto un preventivo ed è sparito, chi ha prenotato e non è più tornato — e Mavix invia.</p>

      <h2>La parte che Mavix risolve e nessuno racconta</h2>
      <p>Inviare è la parte facile. Il vero problema arriva dopo: scrive a 2.000, riceve 300 risposte nella stessa ora — e il team ha 2 operatori. La campagna diventa 300 clienti senza risposta.</p>
      <p>Con Mavix, <b>chi risponde alla campagna viene servito dall'IA in pochi secondi</b>: risolve il dubbio, conferma l'interesse e passa al venditore solo chi è pronto a comprare. La campagna di massa finalmente converte in massa anche lei.</p>

      <h2>Campagna buona vs. spam</h2>
      <ul>
        <li><b>Segmentata:</b> un'offerta a chi ha comprato quel prodotto, non a tutta la base.</li>
        <li><b>Utile:</b> "il suo esame è pronto" converte; "PROMOZIONE IMPERDIBILE" raccoglie blocchi.</li>
        <li><b>Uscita facile:</b> "risponda STOP per non ricevere più" protegge la sua reputazione con Meta.</li>
      </ul>
      <p>Le liste broadcast giganti e gli strumenti via QR restano la strada verso il ban — Mavix non usa nessuna delle due.</p>""",
  },
  {
    "slug": "chatbot-whatsapp-senza-codice",
    "title": "Chatbot WhatsApp senza programmare: cosa funziona davvero",
    "desc": "Creare un chatbot WhatsApp senza codice: cosa offrono i builder no-code, dove si fermano e come avere un bot che conversa davvero.",
    "crumb": "Chatbot senza codice",
    "date_iso": "2026-12-21", "date_local": "21 dicembre 2026", "read_time": 6,
    "cta_txt": "Un chatbot su WhatsApp <b>senza scrivere una riga di codice</b> — lo implementiamo noi.",
    "cta_href": "{WAME}",
    "tag": "Chatbot", "card_desc": "Builder no-code, dove si fermano e il salto verso un'IA che conversa davvero.",
    "related": """          <a class="related__link" href="piu-operatori-whatsapp.html"><b>Più operatori</b><small>Un numero per tutto il team</small></a>
          <a class="related__link" href="invii-di-massa-whatsapp.html"><b>Invii di massa</b><small>Campagne senza rischio di ban</small></a>""",
    "body": """      <p>"Voglio un chatbot su WhatsApp, ma non so programmare." Mavix lo risolve senza che lei tocchi una riga di codice — e senza disegnare flussi.</p>

      <h2>Cosa significa di solito "senza codice"</h2>
      <p>I builder no-code le fanno assemblare il bot a blocchi: il cliente preme 1 → vede il menu, preme 2 → parla con un operatore. Per domande prevedibili funziona. I limiti arrivano in fretta:</p>
      <ul>
        <li><b>Il cliente non segue il copione:</b> scrive libero, mischia argomenti — e il bot si blocca sul "premere 1 o 2".</li>
        <li><b>Il programmatore diventa lei:</b> ogni prezzo nuovo, ogni promo è un blocco da modificare. Per sempre.</li>
        <li><b>Si vede che è un robot:</b> il cliente lo capisce in due messaggi e molti abbandonano.</li>
      </ul>

      <h2>Come lo fa Mavix</h2>
      <p>Non esiste un flusso disegnato: l'<b>IA viene addestrata sul suo business</b> — servizi, prezzi, agenda, tono di voce. Il cliente scrive come vuole ("avete quel farmaco che inizia per des?"), l'IA capisce, consulta e risponde come farebbe un buon operatore.</p>
      <p>E quando l'argomento esce dal suo perimetro, passa la conversazione a un umano con il riepilogo — il cliente non ripete nulla.</p>

      <h2>Senza codice e senza lavoro pesante</h2>
      <p>Il "senza programmare" di Mavix va oltre: non configura nemmeno lei. L'implementazione si fa insieme — API ufficiale di Meta, addestramento dell'IA su servizi e prezzi, test — e in pochi giorni il bot è attivo. La sua parte è solo spiegare come funziona la sua azienda.</p>

      <h2>Cosa Mavix garantisce alla consegna</h2>
      <ul>
        <li><b>API ufficiale di Meta</b> — numero protetto da contratto, zero rischio di ban.</li>
        <li><b>Bot e team sulla stessa coda</b> — l'IA e i suoi operatori condividono la stessa inbox.</li>
        <li><b>Trasferimenti con contesto</b> — quando passa all'umano, la conversazione viaggia con lei.</li>
        <li><b>Integrazione vera</b> — consulta agenda, catalogo ed ERP, non solo le FAQ.</li>
      </ul>
      <p>Parli con noi per vedere esattamente cosa proverebbero i suoi clienti.</p>""",
  },
]

PT_POSTS = [
  {
    "slug": "varios-agentes-whatsapp",
    "title": "Vários agentes no mesmo número de WhatsApp: um só número para toda a equipa",
    "desc": "Um número de WhatsApp atendido por toda a equipa: o que a app permite, onde falha e como o Mavix traz fila, histórico e supervisão a sério.",
    "crumb": "Vários agentes no WhatsApp",
    "date_iso": "2026-12-21", "date_local": "21 de dezembro de 2026", "read_time": 6,
    "cta_txt": "Toda a equipa no <b>mesmo número</b>, com fila e histórico centralizados.",
    "cta_href": "../../lp/whatsapp/",
    "tag": "WhatsApp", "card_desc": "Um só número atendido por toda a equipa — fila, histórico e supervisão a sério na API oficial.",
    "related": """          <a class="related__link" href="chatbot-whatsapp-sem-codigo.html"><b>Chatbot sem código</b><small>Sem programar nem desenhar fluxos</small></a>
          <a class="related__link" href="envios-em-massa-whatsapp.html"><b>Envios em massa</b><small>Campanhas sem risco de banimento</small></a>
          <a class="related__link" href="../../lp/whatsapp/"><b>Ver a demonstração</b><small>A IA a responder ao vivo</small></a>""",
    "body": """      <p>Cena comum: o WhatsApp da empresa vive num telemóvel pousado no balcão. Quando chegam dois clientes ao mesmo tempo, um fica à espera. Quando o dono do telemóvel sai para almoçar, ninguém atende. E quando um vendedor usa o próprio número, a conversa — e o cliente — vai com ele.</p>
      <p>O Mavix resolve exactamente isso: <strong>um só número, a equipa inteira a atender, nenhum cliente a repetir a sua história.</strong></p>

      <h2>O que o Mavix faz com o seu número</h2>
      <p>Ligamos o seu WhatsApp à <strong>API oficial da Meta</strong> — o número deixa de ser uma app num telemóvel e passa a ser um canal da empresa. A partir daí:</p>
      <ul>
        <li><b>Todas as mensagens caem numa fila única:</b> o Mavix distribui ao agente livre — acabou o "o WhatsApp está com o fulano".</li>
        <li><b>Transferência com contexto:</b> um agente passa a conversa a outro com o histórico completo — o cliente nunca repete o pedido.</li>
        <li><b>O gestor vê tudo:</b> quem respondeu, em quanto tempo, quantas conversas ficaram para trás.</li>
        <li><b>A conversa é da empresa:</b> o vendedor saiu? O histórico e os clientes ficam na plataforma.</li>
      </ul>

      <h2>E antes da fila, a IA já resolveu metade</h2>
      <p>O diferencial do Mavix: antes de a mensagem chegar a um agente, a IA responde em segundos — horários, preços, disponibilidade, marcações. Só passa para o humano o que realmente precisa de pessoa: negociação, caso complexo, cliente a pedir para falar com alguém.</p>
      <p>Na prática, uma equipa de 2 atende como uma de 6 — mesmo ao domingo à noite.</p>

      <h2>Porque não a app em vários dispositivos</h2>
      <p>O WhatsApp Business permite até 4 dispositivos no mesmo número — serve para começar, mas sem fila, sem transferências e sem supervisão: todas as mensagens aparecem a todos e ninguém sabe quem pegou o quê. E as ferramentas que se ligam por código QR expõem o seu número ao banimento: a Meta detecta o padrão e o canal de vendas desaparece de um dia para o outro.</p>
      <p>O seu número actual transforma-se nesse canal em dias, com a implementação feita consigo.</p>""",
  },
  {
    "slug": "envios-em-massa-whatsapp",
    "title": "Envios em massa no WhatsApp sem risco de banimento",
    "desc": "Como fazer envios em massa no WhatsApp de forma oficial: modelos aprovados, opt-in e API da Meta — e o que acontece quando a base responde.",
    "crumb": "Envios em massa",
    "date_iso": "2026-12-21", "date_local": "21 de dezembro de 2026", "read_time": 6,
    "cta_txt": "Campanhas em massa <b>sem risco de banimento</b> — e com IA a responder a quem responde.",
    "cta_href": "../../lp/whatsapp/",
    "tag": "WhatsApp", "card_desc": "Modelos aprovados, opt-in e API oficial — e o que fazer quando a base responde toda de uma vez.",
    "related": """          <a class="related__link" href="varios-agentes-whatsapp.html"><b>Vários agentes</b><small>Um número para toda a equipa</small></a>
          <a class="related__link" href="chatbot-whatsapp-sem-codigo.html"><b>Chatbot sem código</b><small>Sem programar nem desenhar fluxos</small></a>
          <a class="related__link" href="../../lp/whatsapp/"><b>Ver a demonstração</b><small>A IA a responder ao vivo</small></a>""",
    "body": """      <p>Tem 2.000 contactos que já compraram e quer avisá-los de uma promoção. Pela app ou por uma ferramenta duvidosa, o resultado mais comum é <strong>número banido</strong> — e a base inteira fora de alcance.</p>
      <p>O Mavix faz envios em massa da forma permitida — e resolve a parte que ninguém conta.</p>

      <h2>Como o Mavix dispara sem risco</h2>
      <p>Toda a campanha sai pela <strong>API oficial da Meta</strong>, com duas travas de segurança incorporadas:</p>
      <ul>
        <li><b>Modelos pré-aprovados:</b> a mensagem passa pela Meta antes de chegar à base — se foi aprovada, não há risco de banimento.</li>
        <li><b>Só a quem o conhece:</b> o envio vai para contactos que já falaram consigo ou aceitaram receber — nada de listas frias que afundam a reputação do número.</li>
      </ul>
      <p>Escolhe o segmento — quem comprou, quem pediu orçamento e desapareceu, quem marcou e não voltou — e o Mavix dispara.</p>

      <h2>A parte que o Mavix resolve e ninguém menciona</h2>
      <p>Disparar é a parte fácil. O verdadeiro problema vem depois: envia a 2.000, recebe 300 respostas na mesma hora — e a equipa tem 2 agentes. A campanha transforma-se em 300 clientes sem resposta.</p>
      <p>No Mavix, <b>quem responde à campanha é atendido pela IA em segundos</b>: esclarece a dúvida, confirma o interesse e entrega ao vendedor apenas quem está pronto para comprar. A campanha em massa finalmente converte em massa também.</p>

      <h2>Campanha boa vs. spam</h2>
      <ul>
        <li><b>Segmentada:</b> promoção para quem comprou esse produto, não para a base inteira.</li>
        <li><b>Útil:</b> "o seu exame está pronto" converte; "PROMOÇÃO IMPERDÍVEL" coleciona bloqueios.</li>
        <li><b>Saída fácil:</b> "responda SAIR para deixar de receber" protege a sua reputação junto da Meta.</li>
      </ul>
      <p>As listas de difusão gigantes e as ferramentas via QR continuam a ser o caminho para o banimento — o Mavix não usa nenhuma das duas.</p>""",
  },
  {
    "slug": "chatbot-whatsapp-sem-codigo",
    "title": "Chatbot WhatsApp sem programação: o que realmente funciona",
    "desc": "Criar chatbot no WhatsApp sem código: o que os construtores no-code entregam, onde ficam curtos e como ter um robô que conversa a sério.",
    "crumb": "Chatbot sem código",
    "date_iso": "2026-12-21", "date_local": "21 de dezembro de 2026", "read_time": 6,
    "cta_txt": "Chatbot no WhatsApp <b>sem programar uma linha</b> — nós implementamos por si.",
    "cta_href": "../../lp/whatsapp/",
    "tag": "Chatbot", "card_desc": "Construtores no-code, onde ficam curtos e o salto para a IA que conversa a sério.",
    "related": """          <a class="related__link" href="varios-agentes-whatsapp.html"><b>Vários agentes</b><small>Um número para toda a equipa</small></a>
          <a class="related__link" href="envios-em-massa-whatsapp.html"><b>Envios em massa</b><small>Campanhas sem risco de banimento</small></a>
          <a class="related__link" href="../../lp/whatsapp/"><b>Ver a demonstração</b><small>A IA a responder ao vivo</small></a>""",
    "body": """      <p>"Quero um chatbot no WhatsApp, mas não sei programar." O Mavix resolve isso sem que toque numa linha de código — e sem desenhar fluxos também.</p>

      <h2>O que "sem código" costuma significar</h2>
      <p>Os construtores no-code deixam-no montar o bot em blocos: o cliente carrega 1 → vê o menu, carrega 2 → fala com um agente. Para perguntas previsíveis funciona. Os limites aparecem depressa:</p>
      <ul>
        <li><b>O cliente não segue o guião:</b> escreve mal, mistura assuntos — e o bot fica preso no "carregue 1 ou 2".</li>
        <li><b>Você torna-se o programador:</b> cada preço novo, cada promoção é um bloco para editar. Para sempre.</li>
        <li><b>Cara de robô:</b> o cliente nota em duas mensagens e muitos desistem.</li>
      </ul>

      <h2>Como o Mavix faz diferente</h2>
      <p>Não existe fluxo desenhado: a <b>IA é treinada com o seu negócio</b> — serviços, preços, agenda, tom de voz. O cliente escreve como quiser ("tem aquele remédio que começa com des?"), ela percebe, consulta e responde como um bom agente faria.</p>
      <p>E quando o tema sai do seu alcance, transfere para o humano com o resumo da conversa — sem que o cliente repita nada.</p>

      <h2>Sem código e sem trabalho pesado</h2>
      <p>O "sem programar" do Mavix vai mais longe: também não configura nada. A implementação é feita consigo — API oficial da Meta, treino da IA com os seus serviços e preços, testes — e em dias o robô está a atender. A sua parte é só explicar como funciona a sua empresa.</p>

      <h2>O que o Mavix garante na entrega</h2>
      <ul>
        <li><b>API oficial da Meta</b> — número protegido por contrato, zero risco de banimento.</li>
        <li><b>Bot + equipa na mesma fila</b> — a IA e os seus agentes partilham a mesma caixa de entrada.</li>
        <li><b>Transferência com contexto</b> — quando passa para o humano, a conversa vai junto.</li>
        <li><b>Integração a sério</b> — consulta agenda, catálogo e ERP, não apenas FAQs.</li>
      </ul>
      <p>A <a href="../../lp/whatsapp/">demonstração ao vivo</a> mostra exactamente o que o seu cliente veria.</p>""",
  },
]

LOCALES = {
  "it": {
    "lang_attr": "it", "og_locale": "it_IT",
    "home_url": "https://algoritmovivo.com.br/it/", "home_href": "../index.html",
    "t_home": "Home", "t_blog_title": "Blog Algoritmo Vivo",
    "t_brand_aria": "Algoritmo Vivo — home", "t_logo_alt": "Logo Algoritmo Vivo",
    "solutions_href": "../index.html#solucoes", "t_solutions": "Soluzioni",
    "contact_href": "../index.html#contato", "t_contact": "Contatti", "t_tools": "Strumenti",
    "cta_nav_href": "https://wa.me/5598996157203?text=Vorrei%20vedere%20l%27automazione%20di%20WhatsApp%20funzionare%20nella%20mia%20azienda",
    "t_nav_cta": "Parli con noi", "t_menu": "Apri il menu",
    "t_read": "min di lettura",
    "t_about_title": "Su Algoritmo Vivo",
    "t_about": "azienda specializzata in automazioni con IA e sistemi omnichannel, creatrice della piattaforma Mavix. Da São Luís, Brasile, per il mondo. Smetta di perdere clienti.",
    "t_cta_btn": "Parla con uno specialista",
    "t_footer_brand": "Azienda specializzata in automazioni con IA e sistemi omnichannel. Creatrice della piattaforma Mavix.",
    "t_company": "Azienda",
    "t_made": "Fatto con 💚 a São Luís - MA, Brasile",
    "wame_href": "https://wa.me/5598996157203?text=Vorrei%20vedere%20l%27automazione%20di%20WhatsApp%20funzionare%20nella%20mia%20azienda",
    "t_wame_aria": "Parla su WhatsApp",
    "t_cookie": "Usiamo cookie per misurare gli accessi e migliorare il sito. Vedi la nostra",
    "t_cookie_link": "Privacy Policy",
    "t_reject": "Rifiuta", "t_accept": "Accetta",
    "idx_title": "Blog — Automazione con IA, WhatsApp e Omnicanale | Algoritmo Vivo",
    "idx_desc": "Guide pratiche su IA nel servizio clienti, WhatsApp Business API, omnicanalità e automazione per aziende.",
    "idx_tagline": "Automazione, IA e servizio clienti",
    "card_read": "min di lettura",
    "posts": IT_POSTS,
  },
  "pt": {
    "lang_attr": "pt-PT", "og_locale": "pt_PT",
    "home_url": "https://algoritmovivo.com.br/pt/", "home_href": "../index.html",
    "t_home": "Início", "t_blog_title": "Blog Algoritmo Vivo",
    "t_brand_aria": "Algoritmo Vivo — início", "t_logo_alt": "Logótipo da Algoritmo Vivo",
    "solutions_href": "../index.html#solucoes", "t_solutions": "Soluções",
    "contact_href": "../index.html#contato", "t_contact": "Contacto", "t_tools": "Ferramentas",
    "cta_nav_href": "https://wa.me/5598996157203?text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20de%20WhatsApp%20a%20funcionar%20na%20minha%20empresa",
    "t_nav_cta": "Fale connosco", "t_menu": "Abrir menu",
    "t_read": "min de leitura",
    "t_about_title": "Sobre a Algoritmo Vivo",
    "t_about": "empresa especializada em automatizações com IA e sistemas omnicanal, criadora da plataforma Mavix. De São Luís - MA, Brasil, para o mundo. Pare de perder clientes.",
    "t_cta_btn": "Falar com um especialista",
    "t_footer_brand": "Empresa especializada em automatizações com IA e sistemas omnicanal. Criadora da plataforma Mavix.",
    "t_company": "Empresa",
    "t_made": "Feito com 💚 em São Luís - MA, Brasil",
    "wame_href": "https://wa.me/5598996157203?text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20a%20funcionar",
    "t_wame_aria": "Falar no WhatsApp",
    "t_cookie": "Usamos cookies para medir acessos e melhorar o site. Ver a nossa",
    "t_cookie_link": "Política de Privacidade",
    "t_reject": "Recusar", "t_accept": "Aceitar",
    "idx_title": "Blog — Automatização com IA, WhatsApp e Omnicanal | Algoritmo Vivo",
    "idx_desc": "Guias práticos sobre IA no atendimento, WhatsApp Business API, omnicanalidade e automatização para empresas.",
    "idx_tagline": "Automatização, IA e atendimento ao cliente",
    "card_read": "min de leitura",
    "posts": PT_POSTS,
  },
}

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

for locale, L in LOCALES.items():
    out = os.path.join(ROOT, "public", locale, "blog")
    cards = []
    for p in L["posts"]:
        cards.append(
            '          <a class="post-card" href="{0}.html">\n'
            '            <span class="post-card__tag">{1}</span>\n'
            '            <h2>{2}</h2>\n'
            '            <p>{3}</p>\n'
            '            <span class="post-card__meta">{4} · {5} {6}</span>\n'
            '          </a>'.format(p["slug"], p["tag"], p["title"], p["card_desc"], p["date_local"], p["read_time"], L["card_read"])
        )
    idx = INDEX.format(cards="\n".join(cards), locale=locale, **{k: v for k, v in L.items() if k != "posts"})
    write(os.path.join(out, "index.html"), idx)

    for p in L["posts"]:
        cta_href = p["cta_href"].replace("{WAME}", L["wame_href"])
        html = SHELL.format(
            title=p["title"], desc=p["desc"], slug=p["slug"], crumb=p["crumb"],
            date_iso=p["date_iso"], date_local=p["date_local"], read_time=p["read_time"],
            cta_txt=p["cta_txt"], cta_href=cta_href, related=p["related"], body=p["body"],
            locale=locale, **{k: v for k, v in L.items() if k != "posts"},
        )
        write(os.path.join(out, p["slug"] + ".html"), html)
        print("ok", locale, p["slug"])
    print("ok", locale, "index")
