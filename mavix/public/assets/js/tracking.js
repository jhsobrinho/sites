/* Mavi — Rastreamento (Google Tag Manager / Google Analytics 4)
   ------------------------------------------------------------------
   CONFIGURAÇÃO:
   1. Crie uma propriedade no Google Analytics 4 e/ou um contêiner no GTM.
   2. Troque os IDs abaixo (ou defina em cada página via window.MAVI_TRACKING).
   3. O carregamento é condicionado ao consentimento de cookies (cookies.js).
   ------------------------------------------------------------------ */
(function () {
  'use strict';

  var CFG = window.MAVI_TRACKING || {
    gtmId: '',   // ex.: 'GTM-XXXXXXX'
    ga4Id: ''    // ex.: 'G-XXXXXXXXXX'
  };

  function push(eventName, params) {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push(Object.assign({ event: eventName }, params || {}));
    if (window.gtag) window.gtag('event', eventName, params || {});
  }

  // Chamado pelo cookies.js somente após o consentimento do usuário (LGPD).
  window.__maviLoadAnalytics = function () {
    if (window.__maviAnalyticsLoaded) return;
    window.__maviAnalyticsLoaded = true;

    if (CFG.gtmId) {
      (function (w, d, s, l, i) {
        w[l] = w[l] || [];
        w[l].push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
        var f = d.getElementsByTagName(s)[0];
        var j = d.createElement(s);
        var dl = l !== 'dataLayer' ? '&l=' + l : '';
        j.async = true;
        j.src = 'https://www.googletagmanager.com/gtm.js?id=' + i + dl;
        f.parentNode.insertBefore(j, f);
      })(window, document, 'script', 'dataLayer', CFG.gtmId);
    } else if (CFG.ga4Id) {
      var s = document.createElement('script');
      s.async = true;
      s.src = 'https://www.googletagmanager.com/gtag/js?id=' + CFG.ga4Id;
      document.head.appendChild(s);
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag('js', new Date());
      window.gtag('config', CFG.ga4Id);
    }
  };

  // ---- Eventos de conversão ----
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    if (href.indexOf('wa.me') > -1 || /whatsapp/i.test(href)) {
      push('whatsapp_click', { categoria: 'contato', url: href });
    } else if (href.indexOf('tel:') === 0) {
      push('telefone_click', { categoria: 'contato', url: href });
    }
  });

  document.addEventListener('submit', function (e) {
    var form = e.target && e.target.closest ? e.target.closest('#contact-form') : null;
    if (form) push('formulario_enviado', { categoria: 'conversao', origem: 'contato' });
  });
})();
