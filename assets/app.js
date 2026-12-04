/* Business Academy — landing page recueil 2027
 * WhatsApp, Meta Pixel (PageView / ViewContent / Contact), UTM, barre mobile, aperçu des pages.
 * Aucun événement Purchase n'est envoyé depuis cette page.
 */
(function () {
  'use strict';

  /* La page française redirige vers /en : on n'envoie rien depuis la page quittée. */
  if (window.__BA_REDIRECT) return;

  var C = window.BA_CONFIG || {};
  var LANG = String(document.documentElement.lang || 'fr').slice(0, 2).toLowerCase() === 'en' ? 'en' : 'fr';
  var EN = LANG === 'en';
  var BASE = C.PRODUCT || { id: 'recueil-opportunites-2027', name: 'Recueil 2027', price: 2900, currency: 'XAF' };
  var PRODUCT = { id: BASE.id, name: (EN && BASE.name_en) ? BASE.name_en : BASE.name, price: BASE.price, currency: BASE.currency };

  /* Sélecteur de langue : garde les UTM et mémorise le choix. */
  document.querySelectorAll('[data-lang-switch]').forEach(function (a) {
    var target = a.getAttribute('data-lang-switch');
    var params = new URLSearchParams(window.location.search);
    params.delete('lang');
    var qs = params.toString();
    a.setAttribute('href', a.getAttribute('href') + (qs ? '?' + qs : ''));
    a.addEventListener('click', function () { try { window.localStorage.setItem('ba_lang', target); } catch (e) { /* stockage indisponible */ } });
  });

  /* ---------- storage (peut être indisponible) ---------- */
  function store(key, value) {
    try {
      if (value === undefined) return JSON.parse(window.localStorage.getItem(key) || 'null');
      window.localStorage.setItem(key, JSON.stringify(value));
    } catch (e) { return null; }
  }

  /* ---------- UTM : conservation 30 jours (dernier contact) ---------- */
  var UTM_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'fbclid'];
  var THIRTY_DAYS = 30 * 24 * 3600 * 1000;
  var attribution = (function () {
    var params = new URLSearchParams(window.location.search);
    var fresh = {};
    var found = false;
    UTM_KEYS.forEach(function (k) {
      var v = params.get(k);
      if (v) { fresh[k] = v.slice(0, 200); found = true; }
    });
    if (found) {
      fresh.landing_at = Date.now();
      store('ba_attribution', fresh);
      return fresh;
    }
    var saved = store('ba_attribution');
    if (saved && saved.landing_at && Date.now() - saved.landing_at < THIRTY_DAYS) return saved;
    return {};
  })();

  /* ---------- WhatsApp ---------- */
  var number = String(C.WHATSAPP_NUMBER || '').replace(/\D/g, '');
  var configured = /^\d{8,15}$/.test(number) && !/X/i.test(String(C.WHATSAPP_NUMBER || ''));
  if (!configured) {
    console.warn('[Business Academy] WHATSAPP_NUMBER n’est pas renseigné dans config.js : les boutons ne mènent à aucun compte.');
  }

  function buildMessage() {
    var msg = (EN && C.WHATSAPP_MESSAGE_EN) ? C.WHATSAPP_MESSAGE_EN
      : (C.WHATSAPP_MESSAGE || 'Bonjour Business Academy ! Je souhaite commander le recueil – Édition 2027.');
    if (C.APPEND_REF_TO_MESSAGE && (attribution.utm_source || attribution.utm_campaign)) {
      var ref = [attribution.utm_source, attribution.utm_campaign, attribution.utm_content].filter(Boolean).join(' / ');
      msg += '\n\n(' + (EN ? 'Ref: ' : 'Réf. : ') + ref + ')';
    }
    return msg;
  }

  function whatsappUrl() {
    return 'https://wa.me/' + (configured ? number : '') + '?text=' + encodeURIComponent(buildMessage());
  }

  var waLinks = document.querySelectorAll('[data-wa]');
  var url = whatsappUrl();
  waLinks.forEach(function (a) {
    a.setAttribute('href', url);
    a.setAttribute('target', '_blank');
    a.setAttribute('rel', 'noopener');
    a.addEventListener('click', function () {
      track('Contact', {
        content_name: PRODUCT.name,
        content_ids: [PRODUCT.id],
        content_type: 'product',
        value: PRODUCT.price,
        currency: PRODUCT.currency,
        placement: a.getAttribute('data-wa')
      });
    });
  });

  /* ---------- Meta Pixel ---------- */
  /* Un ou plusieurs Pixels : "123", "123,456" ou ["123", "456"]. */
  var pixelIds = (Array.isArray(C.META_PIXEL_ID) ? C.META_PIXEL_ID : String(C.META_PIXEL_ID || '').split(/[\s,;]+/))
    .map(function (id) { return String(id).trim(); })
    .filter(function (id, i, all) { return /^\d{6,20}$/.test(id) && all.indexOf(id) === i; });
  var pixelOn = pixelIds.length > 0;

  if (pixelOn) {
    /* Code de base Meta Pixel */
    !function (f, b, e, v, n, t, s) {
      if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = [];
      t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
    }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
    pixelIds.forEach(function (id) { window.fbq('init', id); });
  }

  function eventId(name) {
    return name.toLowerCase() + '-' + Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 10);
  }

  function cookie(name) {
    var m = document.cookie.match(new RegExp('(?:^|; )' + name + '=([^;]*)'));
    return m ? decodeURIComponent(m[1]) : undefined;
  }

  function track(name, data) {
    var id = eventId(name);
    var payload = Object.assign({ lang: LANG }, data || {});
    UTM_KEYS.forEach(function (k) { if (attribution[k] && k !== 'fbclid') payload[k] = attribution[k]; });

    if (pixelOn && window.fbq) {
      window.fbq('track', name, payload, { eventID: id });
    }

    /* Copie pour une future Conversions API (déduplication par event_id). */
    if (C.CAPI_ENDPOINT) {
      var body = JSON.stringify({
        event_name: name,
        event_id: id,
        event_time: Math.floor(Date.now() / 1000),
        event_source_url: window.location.href,
        action_source: 'website',
        custom_data: payload,
        user_data: { fbp: cookie('_fbp'), fbc: cookie('_fbc') || (attribution.fbclid ? 'fb.1.' + attribution.landing_at + '.' + attribution.fbclid : undefined), client_user_agent: navigator.userAgent }
      });
      try {
        if (navigator.sendBeacon) navigator.sendBeacon(C.CAPI_ENDPOINT, new Blob([body], { type: 'application/json' }));
        else fetch(C.CAPI_ENDPOINT, { method: 'POST', body: body, headers: { 'Content-Type': 'application/json' }, keepalive: true });
      } catch (e) { /* silencieux */ }
    }
  }

  track('PageView');

  /* ViewContent : une seule fois, quand le visiteur consulte l'aperçu ou l'offre. */
  var viewContentSent = false;
  var vcTargets = ['apercu', 'offre'].map(function (id) { return document.getElementById(id); }).filter(Boolean);
  if ('IntersectionObserver' in window && vcTargets.length) {
    var vcObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting && !viewContentSent) {
          viewContentSent = true;
          track('ViewContent', {
            content_name: PRODUCT.name,
            content_ids: [PRODUCT.id],
            content_type: 'product',
            value: PRODUCT.price,
            currency: PRODUCT.currency,
            section: entry.target.id
          });
          vcObs.disconnect();
        }
      });
    }, { threshold: 0.35 });
    vcTargets.forEach(function (t) { vcObs.observe(t); });
  }

  /* ---------- Barre de commande mobile ---------- */
  var bar = document.querySelector('[data-orderbar]');
  var ctas = document.querySelectorAll('[data-primary-cta]');
  var mobile = window.matchMedia('(max-width: 959px)');
  if (bar && 'IntersectionObserver' in window) {
    var visibleCtas = new Set();
    var heroPassed = false;
    var setBar = function () {
      var show = mobile.matches && heroPassed && visibleCtas.size === 0;
      bar.classList.toggle('is-visible', show);
      bar.setAttribute('aria-hidden', show ? 'false' : 'true');
      var link = bar.querySelector('a');
      if (link) link.tabIndex = show ? 0 : -1;
      document.body.style.setProperty('--bar-h', mobile.matches ? bar.offsetHeight + 'px' : '0px');
    };
    var ctaObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) visibleCtas.add(e.target); else visibleCtas.delete(e.target); });
      setBar();
    }, { threshold: 0.2 });
    ctas.forEach(function (c) { ctaObs.observe(c); });
    var ticking = false;
    window.addEventListener('scroll', function () {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(function () {
        ticking = false;
        var passed = window.scrollY > 220;
        if (passed !== heroPassed) { heroPassed = passed; setBar(); }
      });
    }, { passive: true });
    heroPassed = window.scrollY > 220;
    setBar();
    if (mobile.addEventListener) mobile.addEventListener('change', setBar);
  }

  /* ---------- Aperçu des pages ---------- */
  var viewer = document.querySelector('[data-viewer]');
  if (viewer) {
    var track_ = viewer.querySelector('.viewer__track');
    var pages = viewer.querySelectorAll('.viewer__page');
    var prev = viewer.querySelector('[data-dir="-1"]');
    var next = viewer.querySelector('[data-dir="1"]');
    var count = viewer.querySelector('[data-count]');
    var total = pages.length;

    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
    var twoUp = function () { return window.matchMedia('(min-width: 900px)').matches; };
    var maxScroll = function () { return track_.scrollWidth - track_.clientWidth; };
    var visiblePages = function () {
      var cs = getComputedStyle(track_);
      var r = track_.getBoundingClientRect();
      var left = r.left + parseFloat(cs.paddingLeft) - 4;
      var right = r.right - parseFloat(cs.paddingRight) + 4;
      if (!twoUp()) { left = r.left; right = r.right; }
      var vis = [];
      pages.forEach(function (pg, i) {
        var pr = pg.getBoundingClientRect();
        var overlap = Math.min(pr.right, right) - Math.max(pr.left, left);
        if (overlap > pr.width * 0.6) vis.push(i);
      });
      return vis.length ? vis : [0];
    };
    var update = function () {
      var vis = visiblePages();
      var a = vis[0] + 1, b = vis[vis.length - 1] + 1;
      count.textContent = (a === b ? 'Page ' + a : 'Pages ' + a + '–' + b) + (EN ? ' of ' : ' sur ') + total;
      prev.disabled = track_.scrollLeft <= 2;
      next.disabled = track_.scrollLeft >= maxScroll() - 2;
    };
    var go = function (dir) {
      var step = pages[0].getBoundingClientRect().width + parseFloat(getComputedStyle(track_).columnGap || 0);
      track_.scrollBy({ left: dir * step * (twoUp() ? 2 : 1), behavior: reduce.matches ? 'auto' : 'smooth' });
    };
    prev.addEventListener('click', function () { go(-1); });
    next.addEventListener('click', function () { go(1); });
    track_.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    });
    var t;
    track_.addEventListener('scroll', function () { clearTimeout(t); t = setTimeout(update, 80); }, { passive: true });
    window.addEventListener('resize', update);
    update();
  }

  /* ---------- Compte à rebours : vraies dates limites des programmes ---------- */
  var dlBox = document.querySelector('[data-deadline]');
  var deadlines = Array.isArray(C.DEADLINES) ? C.DEADLINES : [];
  if (dlBox && deadlines.length) {
    var units = EN ? ['days', 'hrs', 'min', 'sec'] : ['jours', 'heures', 'min', 's'];
    var timerEl = dlBox.querySelector('[data-deadline-timer]');
    var nameEl = dlBox.querySelector('[data-deadline-name]');
    var dateEl = dlBox.querySelector('[data-deadline-date]');
    timerEl.innerHTML = units.map(function (u) { return '<span class="u"><b>00</b><i>' + u + '</i></span>'; }).join('');
    var cells = timerEl.querySelectorAll('b');
    var current = null;
    var interval = null;
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var pick = function (now) {
      for (var i = 0; i < deadlines.length; i++) {
        var t = Date.parse(deadlines[i].end);
        if (!isNaN(t) && t > now) return { d: deadlines[i], t: t };
      }
      return null;
    };
    var tick = function () {
      var now = Date.now();
      if (!current || current.t <= now) {
        current = pick(now);
        if (!current) { dlBox.hidden = true; if (interval) clearInterval(interval); return; }
        nameEl.textContent = EN ? (current.d.en || current.d.fr) : current.d.fr;
        dateEl.textContent = EN ? (current.d.date_en || current.d.date_fr || '') : (current.d.date_fr || '');
        dlBox.hidden = false;
      }
      var s = Math.max(0, Math.floor((current.t - now) / 1000));
      var vals = [Math.floor(s / 86400), Math.floor((s % 86400) / 3600), Math.floor((s % 3600) / 60), s % 60];
      for (var k = 0; k < 4; k++) cells[k].textContent = k === 0 ? String(vals[k]) : pad(vals[k]);
    };
    tick();
    interval = setInterval(tick, 1000);
  }

  /* ---------- Témoignages authentiques (config) ---------- */
  var list = Array.isArray(C.TESTIMONIALS) ? C.TESTIMONIALS.filter(function (t) { return t && t.texte && t.prenom; }) : [];
  var box = document.querySelector('[data-testimonials]');
  if (box && list.length) {
    list.forEach(function (t) {
      var fig = document.createElement('figure');
      fig.className = 'testimonial';
      if (t.photo) {
        var img = document.createElement('img');
        img.src = t.photo; img.alt = t.prenom; img.loading = 'lazy'; img.width = 56; img.height = 56;
        fig.appendChild(img);
      } else {
        fig.style.gridTemplateColumns = '1fr';
      }
      var wrap = document.createElement('div');
      var q = document.createElement('blockquote');
      q.textContent = '« ' + t.texte + ' »';
      var cite = document.createElement('cite');
      cite.textContent = t.prenom + (t.ville ? ', ' + t.ville : '');
      wrap.appendChild(q); wrap.appendChild(cite); fig.appendChild(wrap);
      box.appendChild(fig);
    });
    box.hidden = false;
    var intro = document.querySelector('[data-testimonials-intro]');
    if (intro) intro.textContent = EN ? 'What our readers say, with their consent. And what you can check for yourself.'
      : 'Ce que disent nos lecteurs, avec leur accord. Et ce que tu peux vérifier par toi-même.';
  }

  /* ---------- Année ---------- */
  var y = document.querySelector('[data-year]');
  if (y) y.textContent = String(new Date().getFullYear());
})();
