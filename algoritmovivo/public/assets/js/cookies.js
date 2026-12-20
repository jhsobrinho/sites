/* Algoritmo Vivo — Consentimento de cookies (LGPD) */
(function () {
  'use strict';

  var KEY = 'av_consent';
  var banner = document.getElementById('cookie-banner');
  var acceptBtn = document.getElementById('cookie-accept');
  var rejectBtn = document.getElementById('cookie-reject');

  var stored = null;
  try { stored = localStorage.getItem(KEY); } catch (e) { stored = null; }

  function hide() { if (banner) banner.hidden = true; }
  function grant() {
    try { localStorage.setItem(KEY, 'accepted'); } catch (e) {}
    hide();
    if (window.__loadAnalytics) window.__loadAnalytics();
  }
  function deny() {
    try { localStorage.setItem(KEY, 'rejected'); } catch (e) {}
    hide();
  }

  if (stored === 'accepted') {
    if (window.__loadAnalytics) window.__loadAnalytics();
  } else if (stored === 'rejected') {
    // Não carrega analytics.
  } else if (banner) {
    banner.hidden = false;
  }

  if (acceptBtn) acceptBtn.addEventListener('click', grant);
  if (rejectBtn) rejectBtn.addEventListener('click', deny);
})();
