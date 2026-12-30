/* Hudson Valley Drywall site script.
   Handles the menus, project list and filters, project pop-up, contact form,
   and fills phone, email and markets from data/site.json. No libraries needed. */
(function () {
  'use strict';

  var SITE = {};
  var PROJECTS = [];

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function slugify(s) {
    return String(s || '').toLowerCase().replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
  }
  function imgSrc(p) { return encodeURI(String(p || '').replace(/^\/+/, '')); }
  function fileName(p) { return String(p || '').split('/').pop(); }
  function getJSON(url) {
    return fetch(url, { cache: 'no-cache' }).then(function (r) {
      if (!r.ok) { throw new Error(url + ' ' + r.status); }
      return r.json();
    });
  }
  var ICON = {
    right: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 3l7 7-7 7"/></svg>',
    left: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M13 3L6 10l7 7"/></svg>',
    close: '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 4l12 12M16 4L4 16"/></svg>'
  };

  /* Photos: show a labelled placeholder when a file is missing */
  function markMissing(img) {
    var ph = img.closest ? img.closest('.ph') : null;
    if (ph) { ph.classList.add('is-missing'); }
  }
  document.addEventListener('error', function (e) {
    if (e.target && e.target.tagName === 'IMG') { markMissing(e.target); }
  }, true);
  function sweep(root) {
    $$('.ph img', root).forEach(function (img) {
      if (img.complete && img.naturalWidth === 0) { markMissing(img); }
    });
  }
  function photo(path, alt, eager) {
    return '<span class="ph" data-file="' + esc(fileName(path)) + '"><img src="' + esc(imgSrc(path)) +
      '" alt="' + esc(alt) + '"' + (eager ? '' : ' loading="lazy"') + ' decoding="async"></span>';
  }

  /* Header and menus */
  function initNav() {
    var header = $('[data-header]');
    if (!header) { return; }
    var toggle = $('[data-menu-toggle]', header);
    var nav = $('[data-nav]', header);
    var triggers = $$('[data-menu-trigger]', header);
    var hoverOK = window.matchMedia('(min-width: 900px) and (hover: hover)');

    function closeMenus(except) {
      triggers.forEach(function (t) { if (t !== except) { t.setAttribute('aria-expanded', 'false'); } });
    }
    function setMenu(open) {
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      header.classList.toggle('menu-open', open);
      document.body.classList.toggle('no-scroll', open);
    }
    triggers.forEach(function (t) {
      t.addEventListener('click', function (e) {
        var open = t.getAttribute('aria-expanded') === 'true';
        closeMenus(t);
        t.setAttribute('aria-expanded', open ? 'false' : 'true');
        e.stopPropagation();
      });
    });
    $$('.has-menu', header).forEach(function (li) {
      var t = $('[data-menu-trigger]', li);
      var timer;
      li.addEventListener('mouseenter', function () {
        if (!hoverOK.matches) { return; }
        clearTimeout(timer); closeMenus(t); t.setAttribute('aria-expanded', 'true');
      });
      li.addEventListener('mouseleave', function () {
        if (!hoverOK.matches) { return; }
        timer = setTimeout(function () { t.setAttribute('aria-expanded', 'false'); }, 160);
      });
    });
    document.addEventListener('click', function (e) { if (!header.contains(e.target)) { closeMenus(); } });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { closeMenus(); if (toggle) { setMenu(false); } }
    });
    if (toggle) {
      toggle.addEventListener('click', function () { setMenu(toggle.getAttribute('aria-expanded') !== 'true'); });
    }
    if (nav) {
      $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { closeMenus(); if (toggle) { setMenu(false); } }); });
    }
    function onScroll() { header.classList.toggle('scrolled', window.scrollY > 8); }
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* Contact details and markets from data/site.json */
  function applySite(d) {
    SITE = d || {};
    $$('[data-site]').forEach(function (el) {
      var v = SITE[el.getAttribute('data-site')];
      if (v) { el.textContent = v; }
    });
    $$('[data-site-href]').forEach(function (el) {
      var k = el.getAttribute('data-site-href');
      if (k === 'phone' && SITE.phone) { el.setAttribute('href', 'tel:+1' + SITE.phone.replace(/\D/g, '')); }
      if (k === 'email' && SITE.email) { el.setAttribute('href', 'mailto:' + SITE.email); }
    });
    if (SITE.markets && SITE.markets.length) {
      $$('[data-markets]').forEach(function (ul) {
        ul.innerHTML = SITE.markets.map(function (m) { return '<li>' + esc(m) + '</li>'; }).join('');
      });
    }
  }

  /* Projects */
  function normalize(list) {
    var arr = Array.isArray(list) ? list : ((list && list.projects) || []);
    return arr.filter(function (p) { return p && p.title; }).map(function (p) {
      p.slug = slugify(p.title);
      p.scopes = Array.isArray(p.scopes) ? p.scopes : (p.scopes ? [p.scopes] : []);
      p.images = Array.isArray(p.images) ? p.images : (p.images ? [p.images] : []);
      return p;
    });
  }
  function cardHTML(p) {
    var cover = p.images[0] || ('Images/' + p.slug + '.jpg');
    var meta = [p.sector, p.location].filter(Boolean).join(', ');
    return '<a class="card" href="Projects.html#' + esc(p.slug) + '" data-slug="' + esc(p.slug) + '">' +
      photo(cover, p.title) +
      '<span class="card-body"><span class="card-title">' + esc(p.title) + '</span>' +
      (meta ? '<span class="card-meta">' + esc(meta) + '</span>' : '') +
      (p.scopes.length ? '<span class="chips">' + p.scopes.map(function (s) { return '<span class="chip">' + esc(s) + '</span>'; }).join('') + '</span>' : '') +
      '</span></a>';
  }
  function projectsError(box, err) {
    box.innerHTML = '<p class="empty">The project list could not load. If you opened this file straight from a folder, view the site through GitHub Pages or a local web server instead. (' + esc(err && err.message) + ')</p>';
  }

  function initHome() {
    var box = $('#featured');
    if (!box) { return; }
    getJSON('data/projects.json').then(function (data) {
      var all = normalize(data);
      var pick = all.filter(function (p) { return p.featured; });
      if (!pick.length) { pick = all; }
      pick = pick.slice(0, 3);
      box.innerHTML = pick.map(cardHTML).join('');
      sweep(box);
    }).catch(function (err) { projectsError(box, err); });
  }

  function initProjects() {
    var grid = $('#grid');
    if (!grid) { return; }
    var state = { sector: '', scope: '' };
    var sectors = [], scopes = [];
    var modal = $('#modal');
    var current = null, idx = 0, lastFocus = null;

    function uniq(key) {
      var out = [];
      PROJECTS.forEach(function (p) {
        var vals = key === 'sector' ? [p.sector] : p.scopes;
        vals.forEach(function (v) { if (v && out.indexOf(v) === -1) { out.push(v); } });
      });
      return out;
    }
    function pillsHTML(kind, values) {
      var cur = state[kind];
      return '<button type="button" class="pill" data-kind="' + kind + '" data-value="" aria-pressed="' + (cur === '' ? 'true' : 'false') + '">All</button>' +
        values.map(function (v) {
          return '<button type="button" class="pill" data-kind="' + kind + '" data-value="' + esc(v) + '" aria-pressed="' + (cur === v ? 'true' : 'false') + '">' + esc(v) + '</button>';
        }).join('');
    }
    function renderPills() {
      $('#pills-sector').innerHTML = pillsHTML('sector', sectors);
      $('#pills-scope').innerHTML = pillsHTML('scope', scopes);
    }
    function visible() {
      return PROJECTS.filter(function (p) {
        return (!state.sector || p.sector === state.sector) && (!state.scope || p.scopes.indexOf(state.scope) !== -1);
      });
    }
    function renderGrid(animate) {
      var list = visible();
      grid.classList.toggle('filtered', !!animate);
      grid.innerHTML = list.length ? list.map(cardHTML).join('') :
        '<p class="empty">No projects match these filters yet. <button type="button" class="link" data-clear style="background:none;border:0;cursor:pointer;padding:0;font:inherit">Clear filters</button></p>';
      $('#count').textContent = 'Showing ' + list.length + ' of ' + PROJECTS.length + ' projects';
      sweep(grid);
    }
    function setFilter(kind, value) {
      state[kind] = value || '';
      renderPills();
      renderGrid(true);
    }
    function findBySlug(list, s) {
      for (var i = 0; i < list.length; i++) { if (slugify(list[i]) === s) { return list[i]; } }
      return '';
    }

    /* Pop-up */
    function renderModal() {
      var p = current;
      var imgs = p.images.length ? p.images : ['Images/' + p.slug + '.jpg'];
      var facts = [['Location', p.location], ['General contractor', p.gc], ['Year', p.year], ['Size', p.size]].filter(function (f) { return f[1]; });
      var multi = imgs.length > 1;
      $('#m-media').innerHTML = photo(imgs[idx], p.title, true) +
        (multi ? '<button type="button" class="icon-btn m-prev" data-dir="-1" aria-label="Previous photo">' + ICON.left + '</button>' +
          '<button type="button" class="icon-btn m-next" data-dir="1" aria-label="Next photo">' + ICON.right + '</button>' +
          '<span class="m-count">' + (idx + 1) + ' of ' + imgs.length + '</span>' : '');
      sweep($('#m-media'));
      $('#m-title').textContent = p.title;
      $('#m-sector').textContent = p.sector || '';
      $('#m-facts').innerHTML = facts.map(function (f) { return '<dt>' + esc(f[0]) + '</dt><dd>' + esc(f[1]) + '</dd>'; }).join('');
      $('#m-facts').hidden = !facts.length;
      $('#m-summary').textContent = p.summary || '';
      $('#m-summary').hidden = !p.summary;
      $('#m-chips').innerHTML = p.scopes.map(function (s) { return '<li class="chip">' + esc(s) + '</li>'; }).join('');
    }
    function openModal(p, i) {
      if (current && current.slug === p.slug && !modal.hidden) { idx = i || 0; renderModal(); return; }
      current = p; idx = i || 0;
      lastFocus = document.activeElement;
      renderModal();
      modal.hidden = false;
      document.body.classList.add('no-scroll');
      var c = $('.modal-close', modal);
      if (c) { c.focus(); }
    }
    function closeModal(fromRoute) {
      if (modal.hidden) { return; }
      modal.hidden = true;
      document.body.classList.remove('no-scroll');
      current = null;
      if (!fromRoute && location.hash) { location.hash = ''; }
      if (lastFocus && lastFocus.focus) { try { lastFocus.focus(); } catch (e) { /* ignore */ } }
    }
    function step(dir) {
      if (!current) { return; }
      var n = (current.images.length || 1);
      idx = (idx + dir + n) % n;
      renderModal();
    }

    function route() {
      var h = '';
      try { h = decodeURIComponent((location.hash || '').replace(/^#/, '')); } catch (e) { h = ''; }
      if (!h) { closeModal(true); return; }
      if (h.indexOf('market-') === 0) { setFilter('sector', findBySlug(sectors, h.slice(7))); closeModal(true); return; }
      if (h.indexOf('scope-') === 0) { setFilter('scope', findBySlug(scopes, h.slice(6))); closeModal(true); return; }
      var found = PROJECTS.filter(function (p) { return p.slug === h; })[0];
      if (found) { openModal(found, 0); } else { closeModal(true); }
    }

    document.addEventListener('click', function (e) {
      var pill = e.target.closest ? e.target.closest('.pill') : null;
      if (pill) { setFilter(pill.getAttribute('data-kind'), pill.getAttribute('data-value')); return; }
      if (e.target.closest && e.target.closest('[data-clear]')) { state.sector = ''; state.scope = ''; renderPills(); renderGrid(true); return; }
      var card = e.target.closest ? e.target.closest('.card[data-slug]') : null;
      if (card && modal) {
        e.preventDefault();
        if (location.hash === '#' + card.getAttribute('data-slug')) { route(); } else { location.hash = card.getAttribute('data-slug'); }
        return;
      }
      if (modal && !modal.hidden) {
        if (e.target.closest('[data-close]')) { closeModal(false); return; }
        var dirBtn = e.target.closest('[data-dir]');
        if (dirBtn) { step(parseInt(dirBtn.getAttribute('data-dir'), 10)); }
      }
    });
    document.addEventListener('keydown', function (e) {
      if (!modal || modal.hidden) { return; }
      if (e.key === 'Escape') { closeModal(false); }
      if (e.key === 'ArrowLeft') { step(-1); }
      if (e.key === 'ArrowRight') { step(1); }
      if (e.key === 'Tab') {
        var f = $$('button, a[href]', modal).filter(function (n) { return !n.hidden && n.offsetParent !== null; });
        if (!f.length) { return; }
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    window.addEventListener('hashchange', route);

    getJSON('data/projects.json').then(function (data) {
      PROJECTS = normalize(data);
      sectors = uniq('sector');
      scopes = uniq('scope');
      var q = null;
      try { q = new URLSearchParams(location.search); } catch (e) { q = null; }
      if (q) {
        state.sector = findBySlug(sectors, slugify(q.get('sector') || ''));
        state.scope = findBySlug(scopes, slugify(q.get('scope') || ''));
      }
      renderPills();
      renderGrid(false);
      route();
    }).catch(function (err) { projectsError(grid, err); });
  }

  /* Contact form (works with Web3Forms; see README) */
  function initForm() {
    var form = $('#bid-form');
    if (!form) { return; }
    var status = $('#form-status');
    var btn = $('button[type="submit"]', form);
    function say(text, ok) {
      status.hidden = false;
      status.className = 'status' + (ok ? ' ok' : '');
      status.textContent = text;
      status.focus();
    }
    function fallbackText() {
      return 'Please call ' + (SITE.phone || '(845) 202-7745') + ' or email ' + (SITE.email || 'hudsonvalleydrywall1@gmail.com') + '.';
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var key = SITE.formAccessKey || '';
      if (!key || /PASTE|YOUR/i.test(key)) {
        say('The online form is not connected yet. ' + fallbackText(), false);
        return;
      }
      var data = new FormData(form);
      data.append('access_key', key);
      data.append('subject', 'Bid request from the Hudson Valley Drywall website');
      data.append('from_name', 'Hudson Valley Drywall website');
      btn.disabled = true;
      fetch('https://api.web3forms.com/submit', { method: 'POST', body: data })
        .then(function (r) { return r.json(); })
        .then(function (j) {
          if (j && j.success) { form.reset(); say('Thanks. We got your request and will get back to you.', true); }
          else { throw new Error((j && j.message) || 'failed'); }
        })
        .catch(function () { say('That did not send. ' + fallbackText(), false); })
        .then(function () { btn.disabled = false; });
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initNav();
    sweep();
    $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
    var pageEl = $('[data-page]');
    var page = pageEl ? pageEl.getAttribute('data-page') : '';
    getJSON('data/site.json').then(applySite).catch(function () { /* page keeps its built-in text */ });
    if (page === 'home') { initHome(); }
    if (page === 'projects') { initProjects(); }
    if (page === 'contact') { initForm(); }
  });
  window.addEventListener('load', function () { sweep(); });
})();
