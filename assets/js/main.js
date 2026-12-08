/* NUVIOR Regulatory: motion & interaction */
(function () {
  'use strict';
  var doc = document.documentElement;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var hasGsap = !!(window.gsap && window.ScrollTrigger);
  if (reduce || !hasGsap) doc.classList.add('reduced');

  /* ---------------- loader ---------------- */
  var loader = $('.loader');
  function hideLoader(cb) {
    if (!loader) { cb && cb(); return; }
    var seen = false; try { seen = sessionStorage.getItem('nv-intro') === '1'; sessionStorage.setItem('nv-intro', '1'); } catch (e) {}
    if (reduce || !hasGsap || seen) { loader.classList.add('is-done'); cb && cb(); return; }
    var tl = gsap.timeline({ onComplete: function () { loader.classList.add('is-done'); } });
    tl.from('.loader-mark', { scale: .6, opacity: 0, duration: .5, ease: 'back.out(2)' })
      .to('.loader-mark', { scale: 1.15, opacity: 0, duration: .35, ease: 'power2.in' }, '+=.15')
      .to(loader, { clipPath: 'inset(0 0 100% 0)', duration: .8, ease: 'expo.inOut' }, '-=.15')
      .add(function () { cb && cb(); }, '-=.55');
  }

  /* ---------------- smooth scroll ---------------- */
  var lenis = null;
  if (!reduce && window.Lenis) {
    lenis = new Lenis({ duration: 1.15, easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); }, smoothWheel: true });
    if (hasGsap) {
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
      gsap.ticker.lagSmoothing(0);
    } else {
      (function raf(t) { lenis.raf(t); requestAnimationFrame(raf); })(0);
    }
  }
  function scrollToEl(el, offset) {
    if (lenis) lenis.scrollTo(el, { offset: offset || -100, duration: 1.4 });
    else el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
  }
  window.NV = window.NV || {}; NV.lenis = lenis; NV.scrollToEl = scrollToEl;
  // fast scrollers shouldn't wait for entrance animations
  function pace(anim) { if (anim && window.NV && NV.sense && NV.sense.fast) anim.timeScale(3.5); return anim; }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute('href');
    if (id.length < 2) { if (a.hasAttribute('data-todo')) e.preventDefault(); return; }
    var t = document.getElementById(id.slice(1));
    if (t) { e.preventDefault(); scrollToEl(t); history.replaceState(null, '', id); }
  });
  if (location.hash.length > 1) {
    var tgt = document.getElementById(location.hash.slice(1));
    if (tgt) setTimeout(function () { scrollToEl(tgt); }, 300);
  }

  /* ---------------- header ---------------- */
  var header = $('[data-header]');
  var lastY = 0;
  var progress = document.createElement('div'); progress.className = 'progress'; document.body.appendChild(progress);
  var toTop = document.createElement('button'); toTop.className = 'to-top'; toTop.type = 'button'; toTop.setAttribute('aria-label', 'Back to top');
  toTop.innerHTML = '<svg viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="24"/></svg><span aria-hidden="true">↑</span>';
  toTop.addEventListener('click', function () { if (lenis) lenis.scrollTo(0, { duration: 1.6 }); else window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });
  document.body.appendChild(toTop);
  var darkZones = $$('.hero-shell, .dark-shell, .cta-inner, .site-footer, .form-side--dark');
  function onScroll() {
    var y = window.scrollY, max = document.documentElement.scrollHeight - innerHeight;
    var p = max > 0 ? y / max : 0;
    progress.style.transform = 'scaleX(' + p + ')';
    toTop.style.setProperty('--p', p.toFixed(3));
    toTop.classList.toggle('is-on', y > 700);
    if (header) {
      var menuOpen = document.body.classList.contains('menu-open') || $('.nav-item.is-open');
      // open and full width at the top; the first scroll docks it into a centred glass bar
      header.classList.toggle('is-docked', y > 8 && !document.body.classList.contains('menu-open'));
      var probe = 46, onDark = false;
      for (var i = 0; i < darkZones.length; i++) { var r = darkZones[i].getBoundingClientRect(); if (r.top <= probe && r.bottom >= probe) { onDark = true; break; } }
      header.classList.toggle('on-dark', onDark);
    }
    lastY = y;
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* mega menus */
  $$('.nav-item.has-menu').forEach(function (item) {
    var btn = $('.nav-link', item), t;
    function open() { clearTimeout(t); $$('.nav-item.is-open').forEach(function (o) { if (o !== item) close(o, true); }); item.classList.add('is-open'); btn.setAttribute('aria-expanded', 'true'); }
    function close(it, now) { var c = function () { it.classList.remove('is-open'); $('.nav-link', it).setAttribute('aria-expanded', 'false'); }; if (now) c(); else t = setTimeout(c, 180); }
    item.addEventListener('mouseenter', open); item.addEventListener('mouseleave', function () { close(item); });
    btn.addEventListener('click', function () { item.classList.contains('is-open') ? close(item, true) : open(); });
    item.addEventListener('focusout', function (e) { if (!item.contains(e.relatedTarget)) close(item, true); });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    $$('.nav-item.is-open').forEach(function (o) { o.classList.remove('is-open'); $('.nav-link', o).setAttribute('aria-expanded', 'false'); $('.nav-link', o).focus(); });
    if (document.body.classList.contains('menu-open')) toggleMenu(false);
  });

  /* mobile menu */
  var burger = $('.burger'), mob = $('#mobile-menu');
  function toggleMenu(open) {
    if (!mob) return;
    if (open) { mob.hidden = false; requestAnimationFrame(function () { mob.classList.add('is-open'); }); }
    else { mob.classList.remove('is-open'); setTimeout(function () { if (!mob.classList.contains('is-open')) mob.hidden = true; }, 800); }
    document.body.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    if (header) header.classList.toggle('on-dark', open);
    if (lenis) open ? lenis.stop() : lenis.start();
    if (open && hasGsap && !reduce) gsap.fromTo($$('a, .mono', mob), { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: .7, stagger: .035, ease: 'expo.out', delay: .2 });
  }
  if (burger) burger.addEventListener('click', function () { toggleMenu(burger.getAttribute('aria-expanded') !== 'true'); });

  /* ---------------- accordions ---------------- */
  $$('.acc-item').forEach(function (it) {
    var q = $('.acc-q', it);
    q.addEventListener('click', function () {
      var open = !it.classList.contains('is-open');
      it.classList.toggle('is-open', open); q.setAttribute('aria-expanded', open ? 'true' : 'false');
      setTimeout(function () { if (hasGsap) ScrollTrigger.refresh(); if (lenis) lenis.resize(); }, 650);
    });
  });

  /* ---------------- booking calendar ---------------- */
  var cal = $('[data-cal]');
  if (cal) {
    var label = $('.cal-label', cal), toast = $('.toast');
    var parts = (cal.getAttribute('data-month') || 'October 2026').split(' ');
    var mi = ['January','February','March','April','May','June','July','August','September','October','November','December'].indexOf(parts[0]);
    $$('.day', cal).forEach(function (d) {
      d.addEventListener('click', function () {
        $$('.day', cal).forEach(function (x) { x.classList.toggle('is-sel', x === d); });
        var dt = new Date(+parts[1], mi, +d.getAttribute('data-day'));
        label.textContent = dt.toLocaleDateString('en-CA', { weekday: 'short' }) + ', ' + dt.toLocaleDateString('en-CA', { month: 'short' }).replace('.', '') + ' ' + dt.getDate() + ' · Eastern Time';
        if (hasGsap && !reduce) gsap.fromTo($$('.slot', cal), { y: 10, opacity: 0 }, { y: 0, opacity: 1, stagger: .05, duration: .5, ease: 'expo.out' });
      });
    });
    $$('.slot', cal).forEach(function (s) {
      s.addEventListener('click', function () {
        $$('.slot', cal).forEach(function (x) { x.classList.toggle('is-sel', x === s); });
        toast.textContent = 'Selected: ' + label.textContent.replace(' · Eastern Time', '') + ' at ' + s.textContent + ' (Eastern Time)';
        toast.hidden = false;
        if (hasGsap && !reduce) gsap.fromTo(toast, { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: .6, ease: 'back.out(1.8)' });
        clearTimeout(toast._t); toast._t = setTimeout(function () { toast.hidden = true; }, 3400);
      });
    });
  }

  /* ---------------- forms ---------------- */
  $$('[data-form]').forEach(function (form) {
    var msg = $('.form-msg', form);
    form.addEventListener('submit', function (e) {
      var bad = $$('[required]', form).filter(function (f) {
        if (f.type === 'checkbox') return !f.checked;
        var v = (f.value || '').trim(); if (!v) return true;
        return f.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
      });
      $$('.is-invalid', form).forEach(function (x) { x.classList.remove('is-invalid'); x.removeAttribute('aria-invalid'); });
      if (bad.length) {
        e.preventDefault();
        bad.forEach(function (f) { var el = f.type === 'checkbox' ? f.closest('.check') : f; void el.offsetWidth; el.classList.add('is-invalid'); f.setAttribute('aria-invalid', 'true'); });
        if (msg) msg.hidden = false; bad[0].focus();
      }
    });
    form.addEventListener('input', function (e) { var el = e.target.type === 'checkbox' ? e.target.closest('.check') : e.target; if (el) el.classList.remove('is-invalid'); e.target.removeAttribute('aria-invalid'); });
  });

  /* ---------------- whole-card links ---------------- */
  $$('.card').forEach(function (c) {
    if (c.tagName === 'A') return;
    var links = $$('a[href]', c); if (links.length !== 1 || links[0].getAttribute('href') === '#') return;
    c.style.cursor = 'pointer'; c.setAttribute('data-cursor', 'Open');
    c.addEventListener('click', function (e) { if (!e.target.closest('a')) links[0].click(); });
  });

  if (reduce || !hasGsap) { var hs = $('.hero'); if (hs) stageFx(hs); hideLoader(); return; }

  /* =====================================================
     GSAP motion
     ===================================================== */
  gsap.registerPlugin(ScrollTrigger);
  if (window.SplitText) gsap.registerPlugin(SplitText);
  var ease = 'expo.out';

  function splitReveal(el, immediate, delay) {
    gsap.set(el, { opacity: 1 });
    if (!window.SplitText) { gsap.from(el, { y: 40, opacity: 0, duration: 1.1, ease: ease, delay: delay || 0, scrollTrigger: immediate ? null : { trigger: el, start: 'top 88%' } }); return; }
    SplitText.create(el, {
      type: 'lines', mask: 'lines', linesClass: 'split-line', autoSplit: true,
      onSplit: function (self) {
        return gsap.from(self.lines, { yPercent: 115, rotate: 2, duration: 1.25, ease: ease, stagger: .09, delay: delay || 0,
          scrollTrigger: immediate ? null : { trigger: el, start: 'top 88%', once: true, onEnter: function (st) { pace(st.animation); } } });
      }
    });
  }

  function scramble(el) {
    var final = el.textContent, chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789·/', f = 0, total = 22;
    (function step() {
      var out = '';
      for (var i = 0; i < final.length; i++) {
        if (final[i] === ' ' || i < (f / total) * final.length) out += final[i];
        else out += chars[(Math.random() * chars.length) | 0];
      }
      el.textContent = out; f++;
      if (f <= total) requestAnimationFrame(step); else el.textContent = final;
    })();
  }

  function infoFx(root, tl, t) {
    $$('[data-info]', root).concat(root.matches && root.matches('[data-info]') ? [root] : []).forEach(function (p) {
      var rows = $$('.track li', p);
      if (rows.length) tl.fromTo(rows, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: .8, stagger: .22, ease: ease }, t)
        .fromTo($$('.tk-bar i', p), { scaleX: 0 }, { scaleX: 1, duration: 1.1, stagger: .22, ease: ease }, t + .2);
      var arc = $('.cy-arc', p), nodes = $$('.cy-node', p), core = $('.cy-core', p);
      if (arc) tl.fromTo(arc, { strokeDashoffset: 100 }, { strokeDashoffset: 0, duration: 1.6, ease: 'power2.inOut' }, t);
      if (core) tl.fromTo(core, { opacity: 0, scale: .9 }, { opacity: 1, scale: 1, duration: .9, ease: ease }, t + .1);
      if (nodes.length) {
        tl.fromTo(nodes, { opacity: 0, scale: .8 }, { opacity: 1, scale: 1, duration: .7, stagger: .32, ease: 'back.out(1.8)' }, t + .2);
        if (!reduce) tl.add(function () { var i = 0; setInterval(function () { nodes.forEach(function (n, k) { n.classList.toggle('is-on', k === i % nodes.length); }); i++; }, 1800); }, t + 1.6);
      }
    });
  }

  function heroIntro() {
    var hero = $('.hero');
    if (!hero) return;
    var tl = gsap.timeline({ defaults: { ease: ease } });
    var h = $('[data-split]', hero);
    $$('.crumbs, .eyebrow', hero).forEach(function (el, i) { tl.to(el, { opacity: 1, y: 0, duration: 1 }, i * .08); });
    if (h) { splitReveal(h, true, .1); }
    $$('[data-reveal]', hero).forEach(function (el) {
      if (el.closest('.hero-strip')) return;
      tl.to(el, { opacity: 1, y: 0, duration: 1.2 }, .35);
    });
    $$('.eyebrow [data-scramble]', hero).forEach(scramble);
    var staged = stageFx(hero, tl);
    var rows = staged ? [] : $$('[data-row]', hero);
    if (rows.length) tl.to(rows, { opacity: 1, x: 0, duration: .9, stagger: .08 }, .5);
    var meter = staged ? null : $('[data-meter]', hero);
    if (meter) tl.add(function () { meter.style.setProperty('--v', meter.getAttribute('data-meter') + '%'); var m = $('.panel-sub span:last-child', hero); if (m && /%$/.test(m.textContent)) countUp(m, parseInt(meter.getAttribute('data-meter'), 10)); }, .6);
    var rungs = $$('.rung', hero);
    if (rungs.length) tl.to(rungs, { scaleY: 1, duration: 1.3, stagger: .12, ease: 'back.out(1.4)' }, .45);
    infoFx(hero, tl, .45);
    var chips = staged ? [] : $$('.float-chip', hero);
    if (chips.length) tl.fromTo(chips, { opacity: 0, scale: .85, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 1, stagger: .12, ease: 'back.out(1.7)' }, .8);
    chips.forEach(function (c, i) { gsap.to(c, { y: '+=10', duration: 2.6 + i * .4, repeat: -1, yoyo: true, ease: 'sine.inOut', delay: 1.8 + i * .2 }); });
    var strip = $$('.hero-strip [data-stagger] > *', hero);
    if (strip.length) tl.to(strip, { opacity: 1, y: 0, duration: 1, stagger: .08 }, .9);
    var img = $('.hero-img', hero);
    if (img) { tl.from(img, { clipPath: 'inset(20% 10% 20% 10% round 28px)', scale: 1.06, duration: 1.6 }, .3); gsap.to($('img', img), { yPercent: -10, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } }); }
    var vis = $('.hero-visual', hero);
    if (vis && fine && !staged) {
      var xT = gsap.quickTo(vis, 'x', { duration: 1.2, ease: 'power3' }), yT = gsap.quickTo(vis, 'y', { duration: 1.2, ease: 'power3' });
      hero.addEventListener('pointermove', function (e) { var r = hero.getBoundingClientRect(); xT(((e.clientX - r.left) / r.width - .5) * -18); yT(((e.clientY - r.top) / r.height - .5) * -14); });
    }
    // hero copy drifts slightly on scroll
    gsap.to($('.hero-grid', hero), { yPercent: 6, opacity: .4, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
  }

  /* home hero: 3D pathway card (CSS 3D, crisp DOM text) */
  function stageFx(hero, tl) {
    var stage = $('[data-stage]', hero);
    if (!stage) return false;
    var rig = $('[data-rig]', stage), ptl = $('[data-ptl]', stage), ring = $('[data-ring]', stage);
    var rows = $$('[data-row]', stage), chips = $$('[data-chip]', stage), card = $('.pcard', stage);
    var cur = rows.findIndex(function (li) { return li.classList.contains('ptl-now'); });
    if (cur < 0) cur = rows.length - 1;
    function fill() {
      var rail = $('.ptl-rail', ptl), li = rows[cur], node = li && $('.ptl-node', li);
      if (!rail || !node) return;
      ptl.style.setProperty('--fh', (li.offsetTop + node.offsetTop + node.offsetHeight / 2 - rail.offsetTop) + 'px');
    }
    function ringGo() {
      if (!ring) return;
      var c = parseFloat(ring.style.getPropertyValue('--c')), pct = parseInt(ring.getAttribute('data-ring'), 10) || 0;
      ring.style.setProperty('--off', (c * (1 - pct / 100)).toFixed(1));
      var b = $('b', ring); if (b && !reduce && hasGsap) countUp(b, pct);
    }
    window.addEventListener('resize', fill);
    if (reduce || !hasGsap) { fill(); ringGo(); ptl.classList.add('is-on'); return true; }

    // entrance: card swings in from a steep angle, layers settle at their depths
    var narrow = window.matchMedia('(max-width: 980px)').matches, amp = narrow ? .45 : 1;
    var base = narrow ? { rx: 4, ry: -7 } : { rx: 7, ry: -17 }, st = { rx: 26 * amp, ry: -42 * amp, ty: 70 };
    gsap.set(stage, { opacity: 0 });
    tl.to(stage, { opacity: 1, duration: 1.2 }, .2)
      .to(st, { rx: base.rx, ry: base.ry, ty: 0, duration: 2.1, ease: 'expo.out' }, .2)
      .fromTo(rows, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: .9, stagger: .09, clearProps: 'transform' }, .7)
      .add(function () { fill(); ringGo(); }, .95)
      .add(function () { ptl.classList.add('is-on'); }, 1.6)
      .fromTo(chips, { opacity: 0, scale: .7, z: 0 }, { opacity: 1, scale: 1, z: function (i) { return i ? 70 : 90; }, duration: 1.2, stagger: .15, ease: 'back.out(1.6)' }, 1.1);
    chips.forEach(function (c, i) { gsap.to(c, { y: i ? -8 : 10, duration: 2.8 + i * .5, repeat: -1, yoyo: true, ease: 'sine.inOut', delay: 2.4 + i * .3 }); });

    // pointer tilt + idle sway + scroll lean (one ticker, smoothed)
    var mx = 0, my = 0, cx = 0, cy = 0, vx = 0, vy = 0, sp = 0, cs = 0, active = false, t0 = performance.now();
    hero.addEventListener('pointermove', function (e) {
      if (!fine) return;
      var r = hero.getBoundingClientRect(); active = true;
      mx = (e.clientX - r.left) / r.width - .5; my = (e.clientY - r.top) / r.height - .5;
    });
    hero.addEventListener('pointerleave', function () { mx = 0; my = 0; active = false; });
    ScrollTrigger.create({ trigger: hero, start: 'top top', end: 'bottom top', onUpdate: function (s) { sp = s.progress; } });
    var onScreen = true;
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { onScreen = es[0].isIntersecting; }).observe(hero);
    gsap.ticker.add(function () {
      if (!onScreen) return;
      var t = (performance.now() - t0) / 1000;
      var idle = active ? 0 : 1;
      // spring: a quick flick overshoots a little and settles, a slow move just follows
      vx = (vx + (mx - cx) * .055) * .8; vy = (vy + (my - cy) * .055) * .8; cx += vx; cy += vy; cs += (sp - cs) * .1;
      var ry = st.ry + cx * 26 + Math.sin(t * .45) * 2.6 * amp * idle;
      var rx = st.rx - cy * 16 + Math.cos(t * .38) * 1.6 * amp * idle + cs * 18 * amp;
      rig.style.setProperty('--ry', ry.toFixed(2) + 'deg');
      rig.style.setProperty('--rx', rx.toFixed(2) + 'deg');
      rig.style.setProperty('--ty', (st.ty - cs * 60).toFixed(1) + 'px');
      card.style.setProperty('--sx', (78 - cx * 70 - (ry - base.ry) * 1.5).toFixed(1) + '%');
    });
    // idle at the top of the page: the card walks through its own steps
    var demoT = 0, demoI = 0;
    function demoStop() { clearInterval(demoT); demoT = 0; rows.forEach(function (r) { r.classList.remove('is-spot'); }); }
    window.addEventListener('nv:idle', function () {
      if (!onScreen || window.scrollY > window.innerHeight * .5 || demoT) return;
      demoI = 0;
      demoT = setInterval(function () { rows.forEach(function (r, i) { r.classList.toggle('is-spot', i === demoI % rows.length); }); demoI++; }, 1300);
    });
    window.addEventListener('nv:active', demoStop);
    return true;
  }

  function countUp(el, end) { var o = { v: 0 }; gsap.to(o, { v: end, duration: 1.8, ease: 'power3.out', onUpdate: function () { el.textContent = Math.round(o.v) + '%'; } }); }

  function scrollAnims() {
    // headings
    $$('main [data-split]').forEach(function (el) { if (!el.closest('.hero')) splitReveal(el, false); });
    // single reveals (batched for staggering)
    var singles = $$('main [data-reveal]').filter(function (el) { return (!el.closest('.hero') || el.closest('.hero-strip')) && !el.closest('[data-steps]'); });
    ScrollTrigger.batch(singles, { start: 'top 90%', once: true, onEnter: function (b) { pace(gsap.to(b, { opacity: 1, y: 0, duration: 1.1, ease: ease, stagger: .08, overwrite: true })); } });
    // staggered groups
    $$('main [data-stagger]').forEach(function (g) {
      if (g.closest('.hero')) return;
      gsap.to(g.children, { opacity: 1, y: 0, duration: 1.1, ease: ease, stagger: .09, scrollTrigger: { trigger: g, start: 'top 86%', once: true, onEnter: function (st) { pace(st.animation); } } });
    });
    // eyebrows scramble
    $$('main [data-scramble]').forEach(function (el) { if (el.closest('.hero')) return; ScrollTrigger.create({ trigger: el, start: 'top 92%', once: true, onEnter: function () { scramble(el); } }); });
    // image clip reveal + parallax
    $$('[data-clip]').forEach(function (el) { gsap.to(el, { clipPath: 'inset(0% 0% 0% 0% round 28px)', duration: 1.6, ease: ease, scrollTrigger: { trigger: el, start: 'top 88%', once: true, onEnter: function (st) { pace(st.animation); } } }); });
    $$('[data-parallax-img]').forEach(function (el) { gsap.fromTo(el, { yPercent: -6 }, { yPercent: 6, ease: 'none', scrollTrigger: { trigger: el.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } }); });
    // steps: progress line
    // steps: one after another, left to right, with the line drawing along
    $$('[data-steps]').forEach(function (w) {
      var cards = $$('.card--step', w), line = $('.steps-line span', w), gap = .32;
      var stl = gsap.timeline({ paused: true });
      if (line) stl.fromTo(line, { scaleX: 0 }, { scaleX: 1, duration: gap * cards.length + .4, ease: 'none' }, 0);
      cards.forEach(function (c, i) {
        stl.fromTo(c, { opacity: 0, x: -28, y: 0 }, { opacity: 1, x: 0, duration: .8, ease: ease }, i * gap);
        var n = $('.step-num', c); if (n) stl.fromTo(n, { scale: .4 }, { scale: 1, duration: .7, ease: 'back.out(2)' }, i * gap);
      });
      ScrollTrigger.create({ trigger: w, start: 'top 82%', once: true, onEnter: function () { pace(stl.play()); } });
    });
    // panels outside hero
    $$('main [data-panel]').forEach(function (p) { if (p.closest('.hero')) return; var rows = $$('[data-row]', p); if (rows.length) gsap.to(rows, { opacity: 1, x: 0, stagger: .07, duration: .9, ease: ease, scrollTrigger: { trigger: p, start: 'top 85%', once: true } }); });
    $$('main [data-info]').forEach(function (p) { if (p.closest('.hero')) return; var itl = gsap.timeline({ paused: true }); infoFx(p, itl, 0); ScrollTrigger.create({ trigger: p, start: 'top 85%', once: true, onEnter: function () { itl.play(); } }); });
    $$('main .rungs').forEach(function (r) { if (r.closest('.hero')) return; gsap.to($$('.rung', r), { scaleY: 1, stagger: .12, duration: 1.3, ease: 'back.out(1.4)', scrollTrigger: { trigger: r, start: 'top 85%', once: true } }); });
    // cta: scale-in panel
    $$('.cta-inner, .dark-shell').forEach(function (el) { gsap.fromTo(el, { scale: .94, borderRadius: '56px' }, { scale: 1, borderRadius: '36px', ease: 'none', scrollTrigger: { trigger: el, start: 'top bottom', end: 'top 55%', scrub: true } }); });
    // footer word
    var fw = $('[data-footer-word]');
    if (fw && window.SplitText) {
      var st = SplitText.create(fw, { type: 'chars' });
      gsap.from(st.chars, { yPercent: 100, opacity: 0, stagger: .025, duration: 1.2, ease: ease, scrollTrigger: { trigger: '.site-footer', start: 'top 70%', once: true } });
    }
    // TOC scrollspy
    $$('[data-toc]').forEach(function (toc) {
      var links = $$('a', toc);
      links.forEach(function (a) {
        var t = document.getElementById(a.getAttribute('href').slice(1)); if (!t) return;
        ScrollTrigger.create({ trigger: t, start: 'top 45%', endTrigger: t.nextElementSibling ? t : t, end: 'bottom -400%', onToggle: function (s) { if (s.isActive) links.forEach(function (l) { l.classList.toggle('is-active', l === a); }); } });
      });
      if (links[0]) links[0].classList.add('is-active');
    });
    // marquee speed follows scroll velocity
    $$('[data-marquee] .marquee-track').forEach(function (track) {
      var anim = track.getAnimations ? track.getAnimations()[0] : null; if (!anim || !lenis) return;
      lenis.on('scroll', function (l) { var v = Math.min(6, 1 + Math.abs(l.velocity) / 12); anim.playbackRate = v; clearTimeout(track._t); track._t = setTimeout(function () { gsap.to(anim, { playbackRate: 1, duration: 1.2 }); }, 120); });
    });
  }

  /* pointer interactions */
  function pointerFx() {
    if (!fine) return;
    // dark section spotlight
    $$('.hero-shell, .dark-shell, .cta-inner').forEach(function (el) {
      el.addEventListener('pointermove', function (e) { var r = el.getBoundingClientRect(); el.style.setProperty('--spot-x', (e.clientX - r.left) + 'px'); el.style.setProperty('--spot-y', (e.clientY - r.top) + 'px'); el.style.setProperty('--spot-o', '1'); });
      el.addEventListener('pointerleave', function () { el.style.setProperty('--spot-o', '0'); });
    });
    // card spotlight (no tilt)
    $$('.card[data-tilt], .card--link, .feature').forEach(function (c) {
      c.addEventListener('pointermove', function (e) {
        var r = c.getBoundingClientRect();
        c.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 100) + '%'); c.style.setProperty('--my', ((e.clientY - r.top) / r.height * 100) + '%');
      });
    });
    // magnetic buttons
    $$('[data-magnetic]').forEach(function (b) {
      var xT = gsap.quickTo(b, 'x', { duration: .6, ease: 'elastic.out(1,.4)' }), yT = gsap.quickTo(b, 'y', { duration: .6, ease: 'elastic.out(1,.4)' });
      b.addEventListener('pointermove', function (e) { var r = b.getBoundingClientRect(); xT((e.clientX - r.left - r.width / 2) * .28); yT((e.clientY - r.top - r.height / 2) * .38); });
      b.addEventListener('pointerleave', function () { xT(0); yT(0); });
    });
    // custom cursor
    var cur = $('.cursor'); if (!cur) return;
    doc.classList.add('has-cursor');
    var dot = $('.cursor-dot', cur), ring = $('.cursor-ring', cur), lab = $('em', ring);
    var dx = gsap.quickTo(dot, 'x', { duration: .03 }), dy = gsap.quickTo(dot, 'y', { duration: .03 });
    var rxq = gsap.quickTo(ring, 'x', { duration: .16, ease: 'power3' }), ryq = gsap.quickTo(ring, 'y', { duration: .16, ease: 'power3' });
    window.addEventListener('pointermove', function (e) {
      dx(e.clientX); dy(e.clientY); rxq(e.clientX); ryq(e.clientY);
      var t = e.target;
      var lbl = t.closest && t.closest('[data-cursor]');
      var link = t.closest && t.closest('a, button, input, select, textarea, label');
      cur.classList.toggle('is-label', !!lbl && !link);
      if (lbl) lab.textContent = lbl.getAttribute('data-cursor');
      cur.classList.toggle('is-link', !!link);
      cur.classList.toggle('is-dark', !!(t.closest && t.closest('.hero-shell, .dark-shell, .cta-inner, .site-footer, .mobile-menu, .form-side--dark, .feature--dark, .aside-cta')));
      cur.classList.toggle('is-hidden', !!(t.closest && t.closest('input, select, textarea')));
    });
    document.addEventListener('pointerleave', function () { cur.classList.add('is-hidden'); });
    document.addEventListener('pointerenter', function () { cur.classList.remove('is-hidden'); });
  }

  hideLoader(function () { heroIntro(); });
  scrollAnims();
  pointerFx();
  window.addEventListener('load', function () { ScrollTrigger.refresh(); });
})();
