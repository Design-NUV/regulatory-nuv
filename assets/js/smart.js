/* NUVIOR Regulatory — adaptive layer.
   Reads how the visitor moves (scroll speed, pointer speed, pauses, input type, reading pace,
   device performance) and lets the site respond. Everything here is progressive enhancement:
   no content depends on it, and "reduce motion" keeps the helpful parts without the movement. */
(function () {
  'use strict';
  var NV = window.NV = window.NV || {};
  var doc = document.documentElement;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var motion = !reduce && !!(window.gsap && window.ScrollTrigger);
  var store = { get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
                set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} },
                del: function (k) { try { localStorage.removeItem(k); } catch (e) {} } };
  function emit(n, d) { window.dispatchEvent(new CustomEvent(n, { detail: d })); }
  function scrollTo(y) {
    if (NV.lenis) NV.lenis.scrollTo(y, { duration: 1.3 });
    else window.scrollTo({ top: y, behavior: reduce ? 'auto' : 'smooth' });
  }

  /* ================= signals ================= */
  var S = NV.sense = { sv: 0, fast: false, dir: 1, px: -1, py: -1, pv: 0, pvx: 0, pvy: 0, idle: false, input: fine ? 'mouse' : 'touch', reading: false, lite: false };
  doc.classList.add('input-' + S.input);

  function setLite() { if (S.lite) return; S.lite = true; doc.classList.add('lite'); emit('nv:lite'); }
  var con = navigator.connection;
  if (con && (con.saveData || /(^|-)2g/.test(con.effectiveType || ''))) setLite();
  var forceFull = /[?&]full\b/.test(location.search);

  // scroll + pointer velocity, sampled once per frame
  var lastY = window.scrollY, lastT = performance.now(), fastSince = 0, slowSince = 0;
  var frames = [], fpsChecks = 0, startT = performance.now();
  function tick(now) {
    var dt = Math.max(1, now - lastT), y = window.scrollY;
    var v = (y - lastY) / dt * 1000;
    lastY = y; lastT = now;
    S.sv += (v - S.sv) * 0.25;
    var a = Math.abs(S.sv);
    if (a > 2400) {
      slowSince = 0;
      if (!fastSince) fastSince = now;
      if (!S.fast && now - fastSince > 110) { S.fast = true; doc.classList.add('is-fast'); emit('nv:fast', true); }
    } else {
      fastSince = 0;
      if (S.fast) { if (!slowSince) slowSince = now; if (now - slowSince > 380) { S.fast = false; doc.classList.remove('is-fast'); emit('nv:fast', false); } }
    }
    if (a > 30) S.dir = S.sv > 0 ? 1 : -1;
    S.pv *= 0.88;
    // performance watch: two slow windows in a row -> lighter visuals
    if (!S.lite && !forceFull && !document.hidden && now - startT > 2500) {
      frames.push(dt);
      if (frames.length >= 90) {
        var avg = frames.reduce(function (s, x) { return s + x; }, 0) / frames.length; frames = [];
        fpsChecks = 1000 / avg < 38 ? fpsChecks + 1 : 0;
        if (fpsChecks >= 2) setLite();
      }
    }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);

  var lpx = 0, lpy = 0, lpt = 0;
  window.addEventListener('pointermove', function (e) {
    var now = performance.now();
    if (lpt && now - lpt < 120) {
      var d = Math.max(8, now - lpt), vx = (e.clientX - lpx) / d * 1000, vy = (e.clientY - lpy) / d * 1000;
      S.pv = Math.max(S.pv * 0.75, Math.sqrt(vx * vx + vy * vy)); S.pvx = vx; S.pvy = vy;
    }
    lpx = e.clientX; lpy = e.clientY; lpt = now; S.px = e.clientX; S.py = e.clientY;
    if (e.pointerType === 'mouse') setInput('mouse');
    poke();
  }, { passive: true });

  // input mode: mouse / touch / keyboard
  function setInput(m) {
    if (S.input === m) return;
    doc.classList.remove('input-' + S.input); S.input = m; doc.classList.add('input-' + m);
  }
  window.addEventListener('keydown', function (e) { if (e.key === 'Tab' || /^Arrow|^Page|Home|End/.test(e.key)) setInput('kb'); poke(); });
  window.addEventListener('touchstart', function () { setInput('touch'); poke(); }, { passive: true });
  window.addEventListener('pointerdown', function (e) { if (e.pointerType === 'mouse') setInput('mouse'); poke(); });

  // pauses
  var idleT = 0;
  function poke() {
    if (S.idle) { S.idle = false; doc.classList.remove('is-idle'); emit('nv:active'); }
    clearTimeout(idleT);
    idleT = setTimeout(function () { if (document.hidden) return; S.idle = true; doc.classList.add('is-idle'); emit('nv:idle'); }, 6000);
  }
  window.addEventListener('scroll', poke, { passive: true });
  window.addEventListener('wheel', poke, { passive: true });
  poke();

  /* ================= intent: prefetch on hover / touch / focus ================= */
  var fetched = {};
  fetched[location.pathname] = 1;
  function prefetch(a) {
    var u; try { u = new URL(a.getAttribute('href'), location.href); } catch (e) { return; }
    if (u.origin !== location.origin || !/\.html$/.test(u.pathname) || fetched[u.pathname] || location.protocol === 'file:') return;
    fetched[u.pathname] = 1;
    var l = document.createElement('link'); l.rel = 'prefetch'; l.href = u.pathname; document.head.appendChild(l);
  }
  var hoverT = 0;
  document.addEventListener('pointerover', function (e) {
    var a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
    clearTimeout(hoverT); hoverT = setTimeout(function () { prefetch(a); }, 65);
  });
  document.addEventListener('pointerout', function () { clearTimeout(hoverT); });
  document.addEventListener('touchstart', function (e) { var a = e.target.closest && e.target.closest('a[href]'); if (a) prefetch(a); }, { passive: true });
  document.addEventListener('focusin', function (e) { if (e.target.matches && e.target.matches('a[href]')) prefetch(e.target); });

  /* ================= section jump pill (appears when scrolling fast) ================= */
  var secs = $$('main > section').filter(function (s) { return !s.classList.contains('hero') && $('h2', s); });
  var jump = null;
  if (secs.length >= 3) {
    var labels = secs.map(function (s) { return $('h2', s).textContent.replace(/\s+/g, ' ').trim(); });
    jump = document.createElement('div');
    jump.className = 'jump';
    jump.innerHTML = '<ol class="jump-list" id="jump-list" hidden>' + labels.map(function (l, i) {
      return '<li><button type="button" data-i="' + i + '"><span class="mono">' + ('0' + (i + 1)).slice(-2) + '</span>' + l.replace(/[<&>]/g, '') + '</button></li>';
    }).join('') + '</ol><button type="button" class="jump-btn" aria-expanded="false" aria-controls="jump-list" aria-label="Jump to section">'
      + '<span class="jump-n mono"></span><span class="jump-l"></span><span class="jump-ic" aria-hidden="true"></span></button>';
    document.body.appendChild(jump);
    var jBtn = $('.jump-btn', jump), jList = $('.jump-list', jump), jN = $('.jump-n', jump), jL = $('.jump-l', jump);
    var jHide = 0, jCur = -1, jOpen = false;
    function jUpdate() {
      var mid = window.innerHeight * 0.42, cur = -1;
      for (var i = 0; i < secs.length; i++) { var r = secs[i].getBoundingClientRect(); if (r.top <= mid) cur = i; }
      if (cur !== jCur) {
        jCur = cur;
        jN.textContent = cur < 0 ? '—' : ('0' + (cur + 1)).slice(-2) + ' / ' + ('0' + secs.length).slice(-2);
        jL.textContent = cur < 0 ? 'Overview' : labels[cur];
        $$('button', jList).forEach(function (b, i) { b.classList.toggle('is-current', i === cur); });
      }
    }
    function jShow() { clearTimeout(jHide); jUpdate(); jump.classList.add('is-on'); }
    function jLater(ms) { clearTimeout(jHide); jHide = setTimeout(function () { if (!jOpen && !jump.matches(':hover') && !jump.contains(document.activeElement)) jump.classList.remove('is-on'); }, ms); }
    function jToggle(open) {
      jOpen = open; jList.hidden = !open; jBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      jump.classList.toggle('is-open', open);
      if (open) { jShow(); var c = $('.is-current', jList) || $('button', jList); c && c.focus({ preventScroll: true }); } else jLater(1400);
    }
    window.addEventListener('nv:fast', function (e) { if (e.detail) jShow(); else jLater(1800); });
    window.addEventListener('scroll', function () { if (jump.classList.contains('is-on')) jUpdate(); }, { passive: true });
    jBtn.addEventListener('click', function () { jToggle(!jOpen); });
    jList.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var s = secs[+b.getAttribute('data-i')];
      jToggle(false);
      scrollTo(s.getBoundingClientRect().top + window.scrollY - 90);
      var h = $('h2', s); if (h) { h.setAttribute('tabindex', '-1'); setTimeout(function () { h.focus({ preventScroll: true }); }, 900); }
    });
    jump.addEventListener('mouseleave', function () { if (!jOpen) jLater(1200); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && jOpen) { jToggle(false); jBtn.focus(); } });
    document.addEventListener('pointerdown', function (e) { if (jOpen && !jump.contains(e.target)) jToggle(false); });
    // keyboard users can always reach it with "g"
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'g' || e.metaKey || e.ctrlKey || e.altKey || /input|textarea|select/i.test(document.activeElement.tagName)) return;
      jToggle(!jOpen);
    });
  }

  /* ================= reading pace (articles & policies) ================= */
  var prose = $('.prose');
  if (prose) {
    var words = (prose.textContent.match(/\S+/g) || []).length;
    var key = 'nv-read:' + location.pathname;
    var left = document.createElement('div');
    left.className = 'read-left'; left.setAttribute('aria-hidden', 'true');
    document.body.appendChild(left);
    var lastSave = 0, slowFor = 0, lastTick = performance.now(), startY = window.scrollY;
    function frac() {
      var r = prose.getBoundingClientRect();
      return Math.min(1, Math.max(0, (window.innerHeight * 0.6 - r.top) / r.height));
    }
    function readTick() {
      var now = performance.now(), dt = now - lastTick; lastTick = now;
      var p = frac(), r = prose.getBoundingClientRect();
      var inZone = r.top < window.innerHeight * 0.5 && r.bottom > window.innerHeight * 0.3;
      var mins = Math.ceil(words * (1 - p) / 230);
      left.textContent = p > 0.97 ? 'End of article' : (mins <= 1 ? 'Under 1 min left' : mins + ' min left');
      left.classList.toggle('is-on', inZone && p > 0.02);
      // steady downward scrolling at reading pace -> focus mode
      var a = S.sv;
      if (inZone && a > 5 && a < 900) slowFor += dt;
      else if (Math.abs(a) > 1400 || a < -60 || !inZone) slowFor = 0;
      var reading = slowFor > 2200 && !S.fast;
      if (reading !== S.reading) { S.reading = reading; doc.classList.toggle('is-reading', reading); }
      if (reading) {
        var mid = window.innerHeight * 0.45;
        $$('p, li, h2, h3, .pill', prose).forEach(function (el) {
          var b = el.getBoundingClientRect(); el.classList.toggle('is-near', b.bottom > mid - 260 && b.top < mid + 220);
        });
      }
      if (now - lastSave > 1000) {
        lastSave = now;
        if (p > 0.08 && p < 0.92) store.set(key, p.toFixed(3)); else if (p >= 0.92) store.del(key);
      }
      requestAnimationFrame(readTick);
    }
    // leaving focus mode: any real pointer movement or a pause
    window.addEventListener('pointermove', function () { if (S.pv > 500) slowFor = 0; }, { passive: true });
    window.addEventListener('nv:idle', function () { slowFor = 0; });
    requestAnimationFrame(readTick);

    // returning reader
    var saved = parseFloat(store.get(key) || '0');
    if (saved > 0.08 && saved < 0.92 && window.scrollY < 200 && !location.hash) {
      var chip = document.createElement('div');
      chip.className = 'resume'; chip.setAttribute('role', 'status');
      chip.innerHTML = '<span><strong>Welcome back</strong><small>You read about ' + Math.round(saved * 100) + '% of this page</small></span>'
        + '<button type="button" class="btn btn-primary btn-sm" data-go>Continue reading</button><button type="button" class="resume-x" aria-label="Dismiss">×</button>';
      document.body.appendChild(chip);
      var kill = function () { chip.classList.remove('is-on'); setTimeout(function () { chip.remove(); }, 600); };
      setTimeout(function () { chip.classList.add('is-on'); }, 1400);
      var auto = setTimeout(kill, 12000);
      $('[data-go]', chip).addEventListener('click', function () {
        clearTimeout(auto); kill();
        var r = prose.getBoundingClientRect();
        scrollTo(window.scrollY + r.top + r.height * saved - window.innerHeight * 0.6);
      });
      $('.resume-x', chip).addEventListener('click', function () { clearTimeout(auto); kill(); store.del(key); });
    }
  }

  /* ================= forms: respond to each field, help after repeated attempts ================= */
  $$('[data-form]').forEach(function (form) {
    var hint = document.createElement('p');
    hint.className = 'form-hint'; hint.setAttribute('aria-live', 'polite');
    var actions = $('[type=submit]', form);
    if (actions && actions.parentNode) actions.parentNode.insertBefore(hint, actions);
    function check(f) {
      if (f.type === 'checkbox') return f.checked;
      var v = (f.value || '').trim(); if (!v) return false;
      return f.type !== 'email' || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
    }
    function mark(f) {
      if (f.type === 'checkbox' || f.type === 'file') return;
      var ok = check(f), filled = !!(f.value || '').trim();
      f.classList.toggle('is-valid', ok && filled);
      if (filled && !ok) { f.classList.add('is-invalid'); f.setAttribute('aria-invalid', 'true'); }
    }
    $$('[required]', form).forEach(function (f) {
      f.addEventListener('blur', function () { if ((f.value || '').trim()) { f.dataset.touched = '1'; mark(f); } });
      f.addEventListener('input', function () { if (f.dataset.touched) { f.classList.remove('is-invalid'); mark(f); } else if (check(f)) f.classList.add('is-valid'); else f.classList.remove('is-valid'); });
    });
    var tries = [];
    form.addEventListener('submit', function () {
      setTimeout(function () {
        var bad = $$('[required]', form).filter(function (f) { return !check(f); });
        if (!bad.length) { hint.textContent = ''; return; }
        var now = Date.now(); tries = tries.filter(function (t) { return now - t < 5000; }); tries.push(now);
        hint.textContent = bad.length === 1 ? '1 required field still needs attention.' : bad.length + ' required fields still need attention.';
        if (tries.length >= 2) {
          var el = bad[0].type === 'checkbox' ? bad[0].closest('.check') : bad[0];
          var r = el.getBoundingClientRect();
          if (r.top < 90 || r.bottom > window.innerHeight - 40) scrollTo(window.scrollY + r.top - window.innerHeight * 0.35);
          el.classList.remove('is-nudge'); void el.offsetWidth; el.classList.add('is-nudge');
          hint.classList.remove('is-nudge'); void hint.offsetWidth; hint.classList.add('is-nudge');
        }
      }, 0);
    });
  });

  if (!motion) return;

  /* ================= motion responses ================= */
  // reaching the end at speed: the footer wordmark absorbs the impact
  var fw = $('[data-footer-word]'), bumpAt = 0;
  if (fw) window.addEventListener('scroll', function () {
    var max = document.documentElement.scrollHeight - window.innerHeight;
    if (window.scrollY >= max - 4 && S.sv > 900 && performance.now() - bumpAt > 1500) {
      bumpAt = performance.now();
      gsap.fromTo(fw, { scaleY: 1 + Math.min(0.28, S.sv / 14000), transformOrigin: '50% 100%' }, { scaleY: 1, duration: 1.4, ease: 'elastic.out(1,.32)' });
    }
  }, { passive: true });

  // cursor: stretches along its path when moved fast, presses on click
  var dot = $('.cursor-dot'), ring = $('.cursor-ring');
  if (fine && dot) {
    var ds = 1, da = 0;
    gsap.ticker.add(function () {
      var target = 1 + Math.min(2.4, S.pv / 1100);
      ds += (target - ds) * 0.3;
      if (S.pv > 120) da = Math.atan2(S.pvy, S.pvx) * 180 / Math.PI;
      gsap.set(dot, { scaleX: ds, scaleY: 1 / Math.sqrt(ds), rotation: da });
    });
    window.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || !ring) return;
      gsap.to(ring, { scale: 0.72, duration: 0.18, ease: 'power3.out' });
    });
    window.addEventListener('pointerup', function () { if (ring) gsap.to(ring, { scale: 1, duration: 0.7, ease: 'elastic.out(1,.4)' }); });
    // repeated clicks on something that isn't interactive: a visible "nothing here" ripple
    var clicks = [];
    window.addEventListener('click', function (e) {
      if (e.target.closest('a, button, input, select, textarea, label, [role=button], .card--link')) { clicks = []; return; }
      var now = Date.now(); clicks = clicks.filter(function (c) { return now - c.t < 800 && Math.abs(c.x - e.clientX) < 40 && Math.abs(c.y - e.clientY) < 40; });
      clicks.push({ t: now, x: e.clientX, y: e.clientY });
      if (clicks.length >= 3) {
        clicks = [];
        var b = document.createElement('span'); b.className = 'burst'; b.style.left = e.clientX + 'px'; b.style.top = e.clientY + 'px';
        document.body.appendChild(b); setTimeout(function () { b.remove(); }, 900);
      }
    });
  }
})();
