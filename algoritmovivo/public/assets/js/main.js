/* Algoritmo Vivo — interações */
(function () {
  'use strict';

  const header = document.getElementById('header');
  const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 10);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const burger = document.getElementById('burger');
  const nav = document.getElementById('nav');

  const closeMenu = () => {
    burger.classList.remove('active');
    nav.classList.remove('open');
    burger.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  };

  if (burger) {
    burger.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      burger.classList.toggle('active', open);
      burger.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
    });
  }

  if (nav) nav.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeMenu));

  // Reveal on scroll
  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) { entry.target.classList.add('visible'); io.unobserve(entry.target); }
      });
    }, { threshold: 0.12 });
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('visible'));
  }

  // ----- Atribuição: de onde veio o visitante (UTM + referrer) -----
  const ATTR_KEY = 'av_attr';
  try {
    if (!sessionStorage.getItem(ATTR_KEY)) {
      const qp = new URLSearchParams(location.search);
      let refHost = '';
      try { refHost = document.referrer ? new URL(document.referrer).hostname : ''; } catch (_) {}
      sessionStorage.setItem(ATTR_KEY, JSON.stringify({
        utm_source: qp.get('utm_source') || '',
        utm_medium: qp.get('utm_medium') || '',
        utm_campaign: qp.get('utm_campaign') || '',
        oppref: qp.get('oppref') || '',
        referrer: refHost,
        landing: location.pathname
      }));
    }
  } catch (_) {}
  function getAttr() {
    try { return JSON.parse(sessionStorage.getItem(ATTR_KEY)) || {}; } catch (_) { return {}; }
  }

  // ----- Analytics próprio: pageview anônimo (sem cookie) -----
  try {
    const a = getAttr();
    let ref = a.referrer || '';
    if (!ref && document.referrer) { try { ref = new URL(document.referrer).hostname; } catch (_) {} }
    navigator.sendBeacon('/api/pv', new Blob([JSON.stringify({
      site: 'algo', page: location.pathname, referrer: ref,
      utm_source: a.utm_source || '', utm_medium: a.utm_medium || '', utm_campaign: a.utm_campaign || ''
    })], { type: 'application/json' }));
  } catch (_) {}

  // ----- Conversões (OpenAI Pixel + CAPI + CRM de leads) -----
  function getCookie(n) {
    const m = document.cookie.match('(?:^|; )' + n + '=([^;]*)');
    return m ? decodeURIComponent(m[1]) : '';
  }
  function oaiMeasure(evt, data, opts) {
    if (typeof window.oaiq === 'function') window.oaiq('measure', evt, data, opts);
  }
  function trackLead(payload) {
    const evt = 'lead_' + Date.now().toString(36) + Math.random().toString(36).slice(2, 10);
    oaiMeasure('lead_created', { type: 'customer_action' }, { event_id: evt });
    const a = getAttr();
    saveLead(Object.assign({
      event_id: evt,
      oppref: a.oppref || getCookie('__oppref'),
      obref: getCookie('__obref')
    }, payload));
  }
  function saveLead(payload) {
    try {
      fetch('/api/leads', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(Object.assign({
          site: 'algo', page: location.pathname,
          lang: (document.documentElement.lang || 'pt').slice(0, 2)
        }, getAttr(), payload)),
        keepalive: true
      });
    } catch (_) {}
  }
  document.addEventListener('click', (e) => {
    const a = e.target.closest && e.target.closest('a[href*="wa.me/"]');
    if (!a) return;
    let msg = '';
    try { msg = new URL(a.href).searchParams.get('text') || ''; } catch (_) {}
    trackLead({ origem: 'whatsapp', mensagem: msg });
  });

  // ----- Formulário → WhatsApp -----
  const form = document.getElementById('contact-form');
  const note = document.getElementById('form-note');
  const WA_NUMBER = '5598996157203';

  function showNote(msg, type) {
    if (!note) return;
    note.textContent = msg;
    note.hidden = false;
    note.style.color = type === 'error' ? '#c0392b' : '';
    note.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    setTimeout(() => { note.hidden = true; note.style.color = ''; }, 8000);
  }

  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const hp = form.querySelector('[name="website"]');
      if (hp && hp.value.trim() !== '') return; // provável spam
      const nome = (form.nome.value || '').trim();
      const email = (form.email.value || '').trim();
      const empresa = (form.empresa.value || '').trim();
      const mensagem = (form.mensagem.value || '').trim();
      const lang = (document.documentElement.lang || 'pt').slice(0, 2);
      const L = {
        pt: { hello: 'Olá! Vim pelo site da Algoritmo Vivo.', name: 'Nome', company: 'Empresa', note: 'Abrindo o WhatsApp — é só confirmar o envio da mensagem. ✅' },
        en: { hello: 'Hi! I came from the Algoritmo Vivo website.', name: 'Name', company: 'Company', note: 'Opening WhatsApp — just confirm sending the message. ✅' },
        es: { hello: '¡Hola! Vengo del sitio de Algoritmo Vivo.', name: 'Nombre', company: 'Empresa', note: 'Abriendo WhatsApp — solo confirma el envío del mensaje. ✅' }
      }[lang] || { hello: 'Olá! Vim pelo site da Algoritmo Vivo.', name: 'Nome', company: 'Empresa', note: 'Abrindo o WhatsApp — é só confirmar o envio da mensagem. ✅' };
      const texto =
        `${L.hello}\n` +
        `${L.name}: ${nome}\n` +
        (empresa ? `${L.company}: ${empresa}\n` : '') +
        `E-mail: ${email}\n` +
        (mensagem ? `\n${mensagem}` : '');
      window.open(`https://wa.me/${WA_NUMBER}?text=${encodeURIComponent(texto)}`, '_blank', 'noopener');
      showNote(L.note);
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({ event: 'lead_capturado', categoria: 'conversao', origem: 'contato' });
      if (window.gtag) window.gtag('event', 'lead_capturado', { categoria: 'conversao' });
      trackLead({ origem: 'formulario', nome, email, empresa, mensagem });
      form.reset();
    });
  }
})();
