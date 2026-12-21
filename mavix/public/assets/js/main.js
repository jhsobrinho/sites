/* Mavi — interações do site */

(function () {
  'use strict';

  // ----- Header com sombra ao rolar -----
  const header = document.getElementById('header');
  const onScroll = () => {
    header.classList.toggle('scrolled', window.scrollY > 10);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // ----- Menu mobile -----
  const burger = document.getElementById('burger');
  const nav = document.getElementById('nav');

  const closeMenu = () => {
    burger.classList.remove('active');
    nav.classList.remove('open');
    burger.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  };

  burger.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    burger.classList.toggle('active', open);
    burger.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  });

  // Fecha o menu ao clicar em um link
  if (nav) nav.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', closeMenu);
  });

  // ----- Dropdown "Soluções" (mobile por clique, desktop por hover) -----
  const dropBtns = document.querySelectorAll('.nav__dropbtn');
  dropBtns.forEach((btn) => {
    btn.addEventListener('click', (e) => {
      if (window.innerWidth <= 760) {
        e.preventDefault();
        const item = btn.closest('.has-dropdown');
        const willOpen = !item.classList.contains('open');
        // fecha os demais
        document.querySelectorAll('.has-dropdown.open').forEach((d) => d.classList.remove('open'));
        item.classList.toggle('open', willOpen);
        btn.setAttribute('aria-expanded', String(willOpen));
      }
    });
  });

  // ----- FAQ accordion -----
  const faqItems = document.querySelectorAll('.faq__item');
  faqItems.forEach((item) => {
    const q = item.querySelector('.faq__q');
    const a = item.querySelector('.faq__a');
    q.addEventListener('click', () => {
      const isOpen = item.classList.contains('open');
      // fecha todos
      faqItems.forEach((it) => {
        it.classList.remove('open');
        it.querySelector('.faq__q').setAttribute('aria-expanded', 'false');
        it.querySelector('.faq__a').style.maxHeight = null;
      });
      if (!isOpen) {
        item.classList.add('open');
        q.setAttribute('aria-expanded', 'true');
        a.style.maxHeight = a.scrollHeight + 'px';
      }
    });
  });

  // ----- Reveal on scroll -----
  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 }
    );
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
      site: 'mavix', page: location.pathname, referrer: ref,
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
        body: JSON.stringify(Object.assign({ site: 'mavix', page: location.pathname, lang: 'pt' }, getAttr(), payload)),
        keepalive: true
      });
    } catch (_) {}
  }

  // Cliques em links wa.me (CTAs, botão flutuante, calculadora)
  document.addEventListener('click', (e) => {
    const a = e.target.closest && e.target.closest('a[href*="wa.me/"]');
    if (!a) return;
    let msg = '';
    try { msg = new URL(a.href).searchParams.get('text') || ''; } catch (_) {}
    trackLead({ origem: 'whatsapp', mensagem: msg });
  });

  // ----- Formulário → API de leads -----
  const form = document.getElementById('contact-form');
  const note = document.getElementById('form-note');

  function showNote(msg, type) {
    if (!note) return;
    note.textContent = msg;
    note.hidden = false;
    note.style.color = type === 'error' ? '#c0392b' : '';
    note.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    setTimeout(() => { note.hidden = true; note.style.color = ''; }, 8000);
  }

  if (form) {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const hp = form.querySelector('[name="website"]');
      if (hp && hp.value.trim() !== '') return; // provável spam: ignora silenciosamente

      const btn = form.querySelector('button[type="submit"]');
      const btnOriginal = btn ? btn.textContent : '';
      if (btn) { btn.disabled = true; btn.textContent = 'Enviando…'; }

      try {
        const evt = 'lead_' + Date.now().toString(36) + Math.random().toString(36).slice(2, 10);
        const _a = getAttr();
        const res = await fetch('/api/leads', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(Object.assign({
            site: 'mavix', origem: 'formulario', page: location.pathname, lang: 'pt',
            nome: form.nome.value, email: form.email.value, empresa: form.empresa.value,
            segmento: form.segmento ? form.segmento.value : '', mensagem: form.mensagem.value,
            event_id: evt, oppref: _a.oppref || getCookie('__oppref'), obref: getCookie('__obref')
          }, _a))
        });
        if (res.ok) {
          window.dataLayer = window.dataLayer || [];
          window.dataLayer.push({ event: 'lead_capturado', categoria: 'conversao', origem: 'contato' });
          if (window.gtag) window.gtag('event', 'lead_capturado', { categoria: 'conversao' });
          oaiMeasure('lead_created', { type: 'customer_action' }, { event_id: evt });
          showNote('Mensagem enviada! Em breve retornamos o contato. ✅');
          form.reset();
        } else {
          showNote('Não foi possível enviar. Tente novamente ou chame no WhatsApp.', 'error');
        }
      } catch (err) {
        showNote('Erro de conexão. Tente novamente ou chame no WhatsApp.', 'error');
      } finally {
        if (btn) { btn.disabled = false; btn.textContent = btnOriginal; }
      }
    });
  }
})();
