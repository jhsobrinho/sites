# -*- coding: utf-8 -*-
# Gera o blog ES (/es/blog/) — index + posts em espanhol.
import os, io

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "public", "es", "blog")

ES_HEAD = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — Blog Algoritmo Vivo</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="https://algoritmovivo.com.br/es/blog/{slug}.html" />
  <link rel="alternate" hreflang="es" href="https://algoritmovivo.com.br/es/blog/{slug}.html" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#0ea9de" />
  <link rel="icon" type="image/png" sizes="48x48" href="../../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../../assets/img/apple-touch-icon.png" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Algoritmo Vivo" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="https://algoritmovivo.com.br/es/blog/{slug}.html" />
  <meta property="og:image" content="https://algoritmovivo.com.br/assets/img/og-image.png" />
  <meta property="og:locale" content="es_ES" />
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
        "@id": "https://algoritmovivo.com.br/es/blog/{slug}.html#article",
        "headline": "{title}",
        "description": "{desc}",
        "datePublished": "{date_iso}",
        "dateModified": "{date_iso}",
        "inLanguage": "es",
        "author": {{ "@id": "https://algoritmovivo.com.br/#organization" }},
        "publisher": {{ "@id": "https://algoritmovivo.com.br/#organization" }},
        "mainEntityOfPage": "https://algoritmovivo.com.br/es/blog/{slug}.html",
        "image": "https://algoritmovivo.com.br/assets/img/og-image.png"
      }},
      {{
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{ "@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://algoritmovivo.com.br/es/" }},
          {{ "@type": "ListItem", "position": 2, "name": "Blog", "item": "https://algoritmovivo.com.br/es/blog/" }},
          {{ "@type": "ListItem", "position": 3, "name": "{crumb}", "item": "https://algoritmovivo.com.br/es/blog/{slug}.html" }}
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
      <a href="../index.html" class="brand" aria-label="Algoritmo Vivo — inicio">
        <img src="../../assets/img/logo.png" alt="Logo de Algoritmo Vivo" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="../index.html#solucoes" class="nav__link">Soluciones</a></li>
          <li><a href="./" class="nav__link">Blog</a></li>
          <li><a href="../index.html#faq" class="nav__link">Dudas</a></li>
          <li><a href="../index.html#contato" class="nav__link">Contacto</a></li>
        </ul>
        <a href="../index.html#contato" class="btn btn--primary nav__cta">Hable con nosotros</a>
      </nav>
      <button class="burger" id="burger" aria-label="Abrir menú" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>

  <main>
    <section class="page-head">
      <div class="container page-head__inner">
        <nav class="breadcrumb" aria-label="Ruta de navegación">
          <a href="../index.html">Inicio</a>
          <span class="sep">/</span>
          <a href="./">Blog</a>
          <span class="sep">/</span>
          <span class="current">{crumb}</span>
        </nav>
        <h1>{title}</h1>
        <div class="article-meta">
          <span>{date_es}</span>
          <span>{read_time} min de lectura</span>
        </div>
      </div>
    </section>

    <article class="container article-body">
{body}
      <div style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre Algoritmo Vivo</b> — empresa especializada en automatizaciones con IA y sistemas omnicanal, creadora de la plataforma Mavix. De São Luís - MA, Brasil, para el mundo. Deje de perder clientes.</p>
      </div>
    </article>

    <section class="section" style="padding-top:0;">
      <div class="container">
        <div class="servico-cta">
          <p>{cta_txt}</p>
          <a href="{cta_href}" class="btn btn--primary btn--lg">Hablar con un especialista</a>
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
        <img src="../../assets/img/logo.png" alt="Logo de Algoritmo Vivo" class="footer__logo" width="44" height="44" loading="lazy" decoding="async" />
        <p>Empresa especializada en automatizaciones con IA y sistemas omnicanal. Creadora de la plataforma Mavix.</p>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Empresa</strong>
        <a href="../index.html#o-que-fazemos">Qué hacemos</a>
        <a href="../index.html#solucoes">Soluciones</a>
        <a href="./">Blog</a>
        <a href="../index.html#contato">Contacto</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Soluciones</strong>
        <a href="../index.html#solucoes">Chatbot WhatsApp</a>
        <a href="../index.html#solucoes">Agentes de IA</a>
        <a href="../index.html#solucoes">Voicebot</a>
        <a href="../index.html#solucoes">Integración ERP</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Herramientas</strong>
        <a href="../../ferramentas/gerador-de-link-whatsapp/">Gerador de link WhatsApp</a>
        <a href="../../ferramentas/gerador-de-qr-code-whatsapp/">Gerador de QR code</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-cobranca/">Mensagem de cobrança</a>
        <a href="../../ferramentas/mensagens-prontas-whatsapp/">Mensagens prontas</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-confirmacao/">Confirmação de consulta</a>
        <a href="../../ferramentas/calculadora-de-inadimplencia/">Calculadora de inadimplência</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Contacto</strong>
        <a href="mailto:contato@algoritmovivo.com.br">contato@algoritmovivo.com.br</a>
        <a href="https://wa.me/5598996157203" target="_blank" rel="noopener">+55 (98) 99615-7203</a>
        <a href="https://www.instagram.com/mavixtecnologia/" target="_blank" rel="noopener">Instagram</a>
      </div>
    </div>
    <div class="footer__bar">
      <div class="container footer__bar-inner">
        <span>© 2026 Algoritmo Vivo Ltda · CNPJ 58.647.562/0001-01</span>
        <span>Hecho con 💚 en São Luís - MA, Brasil</span>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/5598996157203?text=Quiero%20ver%20la%20automatizaci%C3%B3n%20de%20WhatsApp%20funcionando%20en%20mi%20empresa" target="_blank" rel="noopener" class="whatsapp-float" aria-label="Hablar por WhatsApp">
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.4.4-.5.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
  </a>

  <div class="cookie-banner" id="cookie-banner" hidden>
    <div class="cookie-banner__inner">
      <p>🍪 Usamos cookies para medir accesos y mejorar el sitio. Ver nuestra <a href="../../privacidade.html">Política de Privacidad</a>.</p>
      <div class="cookie-banner__actions">
        <button class="btn btn--ghost" id="cookie-reject">Rechazar</button>
        <button class="btn btn--primary" id="cookie-accept">Aceptar</button>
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
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Blog — Automatización con IA, WhatsApp y Omnicanal | Algoritmo Vivo</title>
  <meta name="description" content="Guías prácticas sobre IA en la atención, WhatsApp Business API, omnicanalidad y automatización para empresas." />
  <link rel="canonical" href="https://algoritmovivo.com.br/es/blog/" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#0ea9de" />
  <link rel="icon" type="image/png" sizes="48x48" href="../../assets/img/favicon-48.png" /><link rel="apple-touch-icon" href="../../assets/img/apple-touch-icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Algoritmo Vivo" />
  <meta property="og:title" content="Blog Algoritmo Vivo — Automatización con IA" />
  <meta property="og:description" content="Guías prácticas sobre IA en la atención, WhatsApp y omnicanalidad." />
  <meta property="og:url" content="https://algoritmovivo.com.br/es/blog/" />
  <meta property="og:image" content="https://algoritmovivo.com.br/assets/img/og-image.png" />
  <meta property="og:locale" content="es_ES" />
  <link rel="preload" href="../../assets/fonts/sora-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="../../assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link href="../../assets/css/fonts.css" rel="stylesheet" />
  <link rel="stylesheet" href="../../assets/css/style.min.css?v=20261220" />
  <script>!function(w,d,s,u){if(w.oaiq)return;var q=function(){q.q.push(arguments)};q.q=[];w.oaiq=q;var j=d.createElement(s);j.async=1;j.src=u;var f=d.getElementsByTagName(s)[0];f.parentNode.insertBefore(j,f);}(window,document,"script","https://bzrcdn.openai.com/sdk/oaiq.min.js");oaiq("init",{pixelId:"4EchFnQuSPkStQP58Qtx2H",debug:false});</script>
</head>
<body>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="../index.html" class="brand" aria-label="Algoritmo Vivo — inicio">
        <img src="../../assets/img/logo.png" alt="Logo de Algoritmo Vivo" class="brand__logo" width="44" height="44" />
      </a>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="../index.html#solucoes" class="nav__link">Soluciones</a></li>
          <li><a href="./" class="nav__link">Blog</a></li>
          <li><a href="../index.html#faq" class="nav__link">Dudas</a></li>
          <li><a href="../index.html#contato" class="nav__link">Contacto</a></li>
        </ul>
        <a href="../index.html#contato" class="btn btn--primary nav__cta">Hable con nosotros</a>
      </nav>
      <button class="burger" id="burger" aria-label="Abrir menú" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>

  <main>
    <section class="page-head">
      <div class="container page-head__inner">
        <nav class="breadcrumb" aria-label="Ruta de navegación">
          <a href="../index.html">Inicio</a>
          <span class="sep">/</span>
          <span class="current">Blog</span>
        </nav>
        <h1>Blog</h1>
        <div class="article-meta"><span>Automatización, IA y atención al cliente</span></div>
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
        <img src="../../assets/img/logo.png" alt="Logo de Algoritmo Vivo" class="footer__logo" width="44" height="44" loading="lazy" decoding="async" />
        <p>Empresa especializada en automatizaciones con IA y sistemas omnicanal. Creadora de la plataforma Mavix.</p>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Empresa</strong>
        <a href="../index.html#o-que-fazemos">Qué hacemos</a>
        <a href="../index.html#solucoes">Soluciones</a>
        <a href="./">Blog</a>
        <a href="../index.html#contato">Contacto</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Soluciones</strong>
        <a href="../index.html#solucoes">Chatbot WhatsApp</a>
        <a href="../index.html#solucoes">Agentes de IA</a>
        <a href="../index.html#solucoes">Voicebot</a>
        <a href="../index.html#solucoes">Integración ERP</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Herramientas</strong>
        <a href="../../ferramentas/gerador-de-link-whatsapp/">Gerador de link WhatsApp</a>
        <a href="../../ferramentas/gerador-de-qr-code-whatsapp/">Gerador de QR code</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-cobranca/">Mensagem de cobrança</a>
        <a href="../../ferramentas/mensagens-prontas-whatsapp/">Mensagens prontas</a>
        <a href="../../ferramentas/gerador-de-mensagem-de-confirmacao/">Confirmação de consulta</a>
        <a href="../../ferramentas/calculadora-de-inadimplencia/">Calculadora de inadimplência</a>
      </div>
      <div class="footer__col">
        <strong class="footer__col-title">Contacto</strong>
        <a href="mailto:contato@algoritmovivo.com.br">contato@algoritmovivo.com.br</a>
        <a href="https://wa.me/5598996157203" target="_blank" rel="noopener">+55 (98) 99615-7203</a>
        <a href="https://www.instagram.com/mavixtecnologia/" target="_blank" rel="noopener">Instagram</a>
      </div>
    </div>
    <div class="footer__bar">
      <div class="container footer__bar-inner">
        <span>© 2026 Algoritmo Vivo Ltda · CNPJ 58.647.562/0001-01</span>
        <span>Hecho con 💚 en São Luís - MA, Brasil</span>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/5598996157203?text=Quiero%20ver%20la%20automatizaci%C3%B3n%20funcionando" target="_blank" rel="noopener" class="whatsapp-float" aria-label="Hablar por WhatsApp">
    <svg viewBox="0 0 24 24" width="26" height="26"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5.1-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.4.7-.4h.5c.2 0 .4 0 .6.5s.8 1.9.8 2c.1.1.1.3 0 .5-.1.2-.1.3-.3.5-.2.2-.4.4-.5.5-.2.2-.3.4-.1.7.2.3.9 1.5 2 2.4 1.4 1.2 2.5 1.6 2.9 1.8.4.2.6.1.8-.1.2-.2.9-1 1.1-1.4.2-.3.4-.3.7-.2.3.1 1.7.8 2 1 .3.2.5.3.6.4.1.2.1.8-.1 1.4z"/></svg>
  </a>

  <div class="cookie-banner" id="cookie-banner" hidden>
    <div class="cookie-banner__inner">
      <p>🍪 Usamos cookies para medir accesos y mejorar el sitio. Ver nuestra <a href="../../privacidade.html">Política de Privacidad</a>.</p>
      <div class="cookie-banner__actions">
        <button class="btn btn--ghost" id="cookie-reject">Rechazar</button>
        <button class="btn btn--primary" id="cookie-accept">Aceptar</button>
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
    "slug": "varios-agentes-whatsapp",
    "title": "Varios agentes en el mismo WhatsApp: un solo número para todo el equipo",
    "desc": "Un número de WhatsApp atendido por todo el equipo: qué permite la app, dónde falla y cómo Mavix pone fila, historial y supervisión de verdad.",
    "crumb": "Varios agentes en WhatsApp",
    "date_iso": "2026-12-21", "date_es": "21 de diciembre de 2026", "read_time": 6,
    "cta_txt": "Todo su equipo en el <b>mismo número</b>, con fila e historial centralizados.",
    "cta_href": "../lp/whatsapp/",
    "tag": "WhatsApp", "card_desc": "Un solo número atendido por todo el equipo — fila, historial y supervisión de verdad en la API oficial.",
    "related": """          <a class="related__link" href="chatbot-whatsapp-sin-codigo.html"><b>Chatbot sin código</b><small>Sin programar ni dibujar flujos</small></a>
          <a class="related__link" href="envios-masivos-whatsapp.html"><b>Envíos masivos</b><small>Campañas sin riesgo de baneo</small></a>
          <a class="related__link" href="../lp/whatsapp/"><b>Ver la demostración</b><small>La IA respondiendo en vivo</small></a>""",
    "body": """      <p>Escena común: el WhatsApp de la empresa vive en un celular sobre el mostrador. Cuando llegan dos clientes juntos, uno espera. Cuando el dueño del celular sale a almorzar, nadie atiende. Y cuando un vendedor usa su propio número, la conversación — y el cliente — se van con él.</p>
      <p>Mavix resuelve exactamente eso: <strong>un solo número, todo el equipo atendiendo, ningún cliente repitiendo su historia.</strong></p>

      <h2>Lo que Mavix hace con su número</h2>
      <p>Conectamos su WhatsApp a la <strong>API oficial de Meta</strong> — el número deja de ser una app en un teléfono y se convierte en un canal de la empresa. A partir de ahí:</p>
      <ul>
        <li><b>Todo mensaje cae en una fila única:</b> Mavix lo distribuye al agente libre — nada de "el WhatsApp está con fulano".</li>
        <li><b>Transferencia con contexto:</b> un agente pasa la conversación a otro con el historial completo — el cliente nunca repite el pedido.</li>
        <li><b>El gerente lo ve todo:</b> quién respondió, en cuánto tiempo, cuántas conversaciones quedaron atrás.</li>
        <li><b>La conversación es de la empresa:</b> ¿se fue el vendedor? El historial y los clientes quedan en la plataforma.</li>
      </ul>

      <h2>Y antes de la fila, la IA ya resolvió la mitad</h2>
      <p>El diferencial de Mavix: antes de que el mensaje llegue a un agente, la IA responde en segundos — horarios, precios, disponibilidad, agendamiento. Solo pasa al humano lo que de verdad necesita a una persona: negociación, caso complejo, cliente pidiendo hablar con alguien.</p>
      <p>En la práctica, un equipo de 2 atiende como uno de 6 — incluso domingo por la noche.</p>

      <h2>Por qué no la app con varios dispositivos</h2>
      <p>WhatsApp Business permite hasta 4 dispositivos en el mismo número — sirve para empezar, pero sin fila, sin transferencia y sin supervisión: todo mensaje aparece para todos y nadie sabe quién tomó qué. Y las herramientas que conectan vía código QR exponen su número al baneo: la Meta detecta el patrón y el canal de ventas desaparece de la noche a la mañana.</p>
      <p>Su número actual se convierte en ese canal en días, con implementación hecha junto con usted.</p>""",
  },
  {
    "slug": "envios-masivos-whatsapp",
    "title": "Envíos masivos en WhatsApp sin riesgo de baneo",
    "desc": "Cómo hacer envíos masivos por WhatsApp de forma oficial: plantillas aprobadas, opt-in y API de Meta — y qué pasa cuando la base responde.",
    "crumb": "Envíos masivos",
    "date_iso": "2026-12-21", "date_es": "21 de diciembre de 2026", "read_time": 6,
    "cta_txt": "Campañas masivas <b>sin riesgo de baneo</b> — y con IA respondiendo a quien conteste.",
    "cta_href": "../lp/whatsapp/",
    "tag": "WhatsApp", "card_desc": "Plantillas aprobadas, opt-in y API oficial — y qué hacer cuando la base responde de una vez.",
    "related": """          <a class="related__link" href="varios-agentes-whatsapp.html"><b>Varios agentes</b><small>Un número para todo el equipo</small></a>
          <a class="related__link" href="chatbot-whatsapp-sin-codigo.html"><b>Chatbot sin código</b><small>Sin programar ni dibujar flujos</small></a>
          <a class="related__link" href="../lp/whatsapp/"><b>Ver la demostración</b><small>La IA respondiendo en vivo</small></a>""",
    "body": """      <p>Tiene 2.000 contactos que ya compraron y quiere avisarles de una promoción. Por la app o por una herramienta pirata, el resultado más común es <strong>número baneado</strong> — y la base entera fuera de alcance.</p>
      <p>Mavix hace envíos masivos de la forma permitida — y resuelve la parte que nadie cuenta.</p>

      <h2>Cómo Mavix dispara sin riesgo</h2>
      <p>Toda campaña sale por la <strong>API oficial de Meta</strong>, con dos trabas de seguridad incorporadas:</p>
      <ul>
        <li><b>Plantillas pre-aprobadas:</b> el mensaje pasa por la Meta antes de ir a la base — si fue aprobado, no hay riesgo de baneo.</li>
        <li><b>Solo a quien lo conoce:</b> el envío va a contactos que ya hablaron con usted o aceptaron recibir — nada de listas frías que hunden la reputación del número.</li>
      </ul>
      <p>Usted elige el segmento — quien compró, quien pidió presupuesto y desapareció, quien agendó y no volvió — y Mavix dispara.</p>

      <h2>La parte que Mavix resuelve y nadie menciona</h2>
      <p>Disparar es lo fácil. El problema real viene después: envía a 2.000, recibe 300 respuestas a la misma hora — y su equipo tiene 2 agentes. La campaña se convierte en 300 clientes sin respuesta.</p>
      <p>En Mavix, <b>quien responde a la campaña es atendido por la IA en segundos</b>: resuelve la duda, confirma el interés y entrega al vendedor solo a quien está listo para comprar. La campaña masiva por fin convierte en masa también.</p>

      <h2>Campaña buena vs. spam</h2>
      <ul>
        <li><b>Segmentada:</b> promoción para quien compró ese producto, no para la base entera.</li>
        <li><b>Útil:</b> "su examen está listo" convierte; "PROMOCIÓN IMPERDIBLE" genera bloqueos.</li>
        <li><b>Con salida fácil:</b> "responda SALIR para dejar de recibir" protege su reputación ante Meta.</li>
      </ul>
      <p>Las listas de difusión gigantes y las herramientas vía QR siguen siendo el camino al baneo — Mavix no usa ninguna de las dos.</p>""",
  },
  {
    "slug": "chatbot-whatsapp-sin-codigo",
    "title": "Chatbot para WhatsApp sin programar: lo que sí funciona",
    "desc": "Crear chatbot en WhatsApp sin código: qué entregan los constructores no-code, dónde se quedan cortos y cómo tener un robot que conversa de verdad.",
    "crumb": "Chatbot sin código",
    "date_iso": "2026-12-21", "date_es": "21 de diciembre de 2026", "read_time": 6,
    "cta_txt": "Chatbot en WhatsApp <b>sin programar una línea</b> — lo implementamos por usted.",
    "cta_href": "../lp/whatsapp/",
    "tag": "Chatbot", "card_desc": "Constructores no-code, dónde se quedan cortos y el salto de la IA que conversa de verdad.",
    "related": """          <a class="related__link" href="varios-agentes-whatsapp.html"><b>Varios agentes</b><small>Un número para todo el equipo</small></a>
          <a class="related__link" href="envios-masivos-whatsapp.html"><b>Envíos masivos</b><small>Campañas sin riesgo de baneo</small></a>
          <a class="related__link" href="../lp/whatsapp/"><b>Ver la demostración</b><small>La IA respondiendo en vivo</small></a>""",
    "body": """      <p>"Quiero un chatbot en WhatsApp, pero no sé programar." Mavix lo resuelve sin que toque una línea de código — y sin que dibuje flujos tampoco.</p>

      <h2>Lo que "sin código" suele significar</h2>
      <p>Los constructores no-code le dejan armar el bot en bloques: el cliente presiona 1 → ve el menú, presiona 2 → habla con un agente. Para preguntas previsibles funciona. Los límites aparecen rápido:</p>
      <ul>
        <li><b>El cliente no sigue el guion:</b> escribe mal, mezcla temas — y el bot se traba en el "presione 1 o 2".</li>
        <li><b>Usted se vuelve el programador:</b> cada precio nuevo, cada promoción es un bloque para editar. Para siempre.</li>
        <li><b>Cara de robot:</b> el cliente lo nota en dos mensajes y muchos abandonan.</li>
      </ul>

      <h2>Cómo Mavix lo hace diferente</h2>
      <p>No existe flujo dibujado: la <b>IA se entrena con su negocio</b> — servicios, precios, agenda, tono de voz. El cliente escribe como quiera ("¿tiene ese remedio que empieza con des?"), ella entiende, consulta y responde como lo haría un buen agente.</p>
      <p>Y cuando el tema sale del alcance, transfiere al humano con el resumen de la conversación — sin que el cliente repita nada.</p>

      <h2>Sin código y sin trabajo pesado</h2>
      <p>El "sin programar" de Mavix va más allá: usted tampoco configura. La implementación se hace junto con usted — API oficial de Meta, entrenamiento de la IA con sus servicios y precios, pruebas — y en días el robot está atendiendo. Su parte es solo explicar cómo funciona su empresa.</p>

      <h2>Lo que Mavix garantiza en la entrega</h2>
      <ul>
        <li><b>API oficial de Meta</b> — número protegido por contrato, cero riesgo de baneo.</li>
        <li><b>Bot + equipo en la misma fila</b> — la IA y sus agentes comparten la misma bandeja.</li>
        <li><b>Transferencia con contexto</b> — cuando pasa al humano, la conversación va junto.</li>
        <li><b>Integración de verdad</b> — consulta agenda, catálogo y ERP, no solo FAQ.</li>
      </ul>
      <p>La <a href="../lp/whatsapp/">demostración en vivo</a> muestra exactamente lo que su cliente vería.</p>""",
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
        '            <span class="post-card__meta">{4} · {5} min de lectura</span>\n'
        '          </a>'.format(p["slug"], p["tag"], p["title"], p["card_desc"], p["date_es"], p["read_time"])
    )

write(os.path.join(OUT, "index.html"), INDEX.replace("{cards}", "\n".join(cards)))

for p in POSTS:
    html = ES_HEAD.format(
        title=p["title"], desc=p["desc"], slug=p["slug"], crumb=p["crumb"],
        date_iso=p["date_iso"], date_es=p["date_es"], read_time=p["read_time"],
        cta_txt=p["cta_txt"], cta_href=p["cta_href"], related=p["related"], body=p["body"],
    )
    write(os.path.join(OUT, p["slug"] + ".html"), html)
    print("ok", p["slug"])
print("ok index")
