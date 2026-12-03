/* Business Academy — landing page recueil 2027
 * WhatsApp, Meta Pixel (PageView / ViewContent / Contact), UTM, barre mobile, aperçu des pages.
 * Aucun événement Purchase n'est envoyé depuis cette page.
 */
(function () {
  'use strict';

  var C = window.BA_CONFIG || {};
  var PRODUCT = C.PRODUCT || { id: 'recueil-opportunites-2027', name: 'Recueil 2027', price: 4900, currency: 'XAF' };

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
    var msg = C.WHATSAPP_MESSAGE || 'Bonjour Business Academy ! Je souhaite commander le recueil – Édition 2027.';
    if (C.APPEND_REF_TO_MESSAGE && (attribution.utm_source || attribution.utm_campaign)) {
      var ref = [attribution.utm_source, attribution.utm_campaign, attribution.utm_content].filter(Boolean).join(' / ');
      msg += '\n\n(Réf. : ' + ref + ')';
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
  var pixelId = String(C.META_PIXEL_ID || '').trim();
  var pixelOn = /^\d{6,20}$/.test(pixelId);

  if (pixelOn) {
    /* Code de base Meta Pixel */
    !function (f, b, e, v, n, t, s) {
      if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = [];
      t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
    }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
    window.fbq('init', pixelId);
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
    var payload = Object.assign({}, data || {});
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

    var perView = function () { return window.matchMedia('(min-width: 900px)').matches ? 2 : 1; };
    var currentIndex = function () {
      var best = 0, bestDist = Infinity;
      var origin = track_.getBoundingClientRect().left;
      pages.forEach(function (p, i) {
        var d = Math.abs(p.getBoundingClientRect().left - origin - parseFloat(getComputedStyle(track_).paddingLeft) );
        if (d < bestDist) { bestDist = d; best = i; }
      });
      return best;
    };
    var update = function () {
      var i = currentIndex();
      var n = perView();
      if (n === 2) {
        var a = i - (i % 2);
        count.textContent = 'Pages ' + (a + 1) + '–' + Math.min(a + 2, total) + ' sur ' + total;
        prev.disabled = a <= 0;
        next.disabled = a + 2 >= total;
      } else {
        count.textContent = 'Page ' + (i + 1) + ' sur ' + total;
        prev.disabled = i <= 0;
        next.disabled = i >= total - 1;
      }
    };
    var go = function (dir) {
      var n = perView();
      var i = currentIndex();
      var target = n === 2 ? Math.max(0, Math.min(total - 2, i - (i % 2) + dir * 2)) : Math.max(0, Math.min(total - 1, i + dir));
      var page = pages[target];
      var delta = page.getBoundingClientRect().left - track_.getBoundingClientRect().left - parseFloat(getComputedStyle(track_).paddingLeft);
      if (n === 1) delta -= (track_.clientWidth - page.offsetWidth) / 2 - parseFloat(getComputedStyle(track_).paddingLeft);
      track_.scrollBy({ left: delta, behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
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
    if (intro) intro.textContent = 'Ce que disent nos lecteurs, avec leur accord. Et ce que tu peux vérifier par toi-même.';
  }

  /* ---------- Année ---------- */
  var y = document.querySelector('[data-year]');
  if (y) y.textContent = String(new Date().getFullYear());
})();
