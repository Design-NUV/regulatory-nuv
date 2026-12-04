/* NUVIOR Regulatory — site behaviour. Motion uses GSAP (js/vendor) when present. */
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");

  /* Header: shadow once the page scrolls; slides away while reading down,
     comes back on scroll up. Thin reading-progress line at the top. */
  var header = document.querySelector(".site-header");
  var bar = document.createElement("div");
  bar.className = "scroll-progress";
  bar.setAttribute("aria-hidden", "true");
  document.body.appendChild(bar);
  var lastY = window.scrollY;
  var ticking = false;
  function onScroll() {
    ticking = false;
    var y = window.scrollY;
    if (header) {
      header.classList.toggle("is-scrolled", y > 8);
      var busy = doc.classList.contains("menu-open") || header.querySelector(".nav__item.is-open");
      if (busy || y < 160 || y < lastY - 2) header.classList.remove("is-hidden");
      else if (y > lastY + 2) header.classList.add("is-hidden");
    }
    lastY = y;
    var max = doc.scrollHeight - window.innerHeight;
    bar.style.transform = "scaleX(" + (max > 0 ? Math.min(1, y / max) : 0) + ")";
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  if (header) header.addEventListener("focusin", function () { header.classList.remove("is-hidden"); });
  onScroll();

  /* Desktop dropdown menus: hover with a small close delay, click and keyboard */
  var items = Array.prototype.slice.call(document.querySelectorAll(".nav__item[data-menu]"));
  function closeAll(except) {
    items.forEach(function (it) {
      if (it === except) return;
      it.classList.remove("is-open");
      var b = it.querySelector(".nav__link");
      if (b) b.setAttribute("aria-expanded", "false");
    });
  }
  items.forEach(function (item) {
    var btn = item.querySelector(".nav__link");
    var timer;
    function open() {
      clearTimeout(timer);
      closeAll(item);
      item.classList.add("is-open");
      btn.setAttribute("aria-expanded", "true");
    }
    function close() {
      timer = setTimeout(function () {
        item.classList.remove("is-open");
        btn.setAttribute("aria-expanded", "false");
      }, 140);
    }
    item.addEventListener("mouseenter", open);
    item.addEventListener("mouseleave", close);
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      if (item.classList.contains("is-open")) {
        item.classList.remove("is-open");
        btn.setAttribute("aria-expanded", "false");
      } else {
        open();
      }
    });
    item.addEventListener("keydown", function (e) {
      if (e.key === "Escape") {
        item.classList.remove("is-open");
        btn.setAttribute("aria-expanded", "false");
        btn.focus();
      }
      if (e.key === "ArrowDown" && document.activeElement === btn) {
        e.preventDefault();
        open();
        var first = item.querySelector(".nav__menu a:not(.soon)");
        if (first) first.focus();
      }
    });
    item.addEventListener("focusout", function (e) {
      if (!item.contains(e.relatedTarget)) close();
    });
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".nav__item")) closeAll();
  });

  /* Mobile menu */
  var toggle = document.querySelector(".menu-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var openNow = doc.classList.toggle("menu-open");
      toggle.setAttribute("aria-expanded", openNow ? "true" : "false");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && doc.classList.contains("menu-open")) {
        doc.classList.remove("menu-open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });
    window.addEventListener("resize", function () {
      if (window.innerWidth > 1180 && doc.classList.contains("menu-open")) {
        doc.classList.remove("menu-open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* Reveal on scroll */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && reveals.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add("is-visible");
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* Dark panels: fine grain everywhere, slow teal mesh on the opening banner */
  var main = document.querySelector("main");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll(".panel--dark").forEach(function (panel) {
    var grain = document.createElement("div");
    grain.className = "fx-grain";
    grain.setAttribute("aria-hidden", "true");
    panel.insertBefore(grain, panel.firstChild);
    if (document.body.classList.contains("has-hero") && main && panel.parentElement === main.firstElementChild) {
      var mesh = document.createElement("div");
      mesh.className = "fx-mesh" + (reduce ? "" : " fx-mesh--live");
      mesh.setAttribute("aria-hidden", "true");
      mesh.innerHTML = "<i></i><i></i><i></i>";
      panel.insertBefore(mesh, panel.firstChild);
    }
  });

  /* Calm motion: headline lines, image reveals, banner card, process lines.
     Everything plays once; nothing moves with the scroll position. */
  var gsap = window.gsap;
  if (reduce || !gsap || !window.ScrollTrigger) {
    doc.classList.remove("motion");
  } else {
    window.NRS_MOTION = true;
    gsap.registerPlugin(window.ScrollTrigger);
    var Split = window.SplitText;
    if (Split) gsap.registerPlugin(Split);
    var EASE = "expo.out";
    var banner = main && main.firstElementChild && main.firstElementChild.querySelector(".hero__copy") ? main.firstElementChild : null;

    /* 1 · Headlines rise line by line from a mask */
    document.querySelectorAll(".display, .h2, .ins-title").forEach(function (el) {
      var inBanner = banner && banner.contains(el);
      if (!Split) { gsap.set(el, { visibility: "visible" }); return; }
      Split.create(el, {
        type: "lines", mask: "lines", linesClass: "split-line", autoSplit: true,
        onSplit: function (self) {
          gsap.set(el, { visibility: "visible" });
          return gsap.from(self.lines, {
            yPercent: 110, duration: 1.1, ease: EASE, stagger: 0.08, delay: inBanner ? 0.1 : 0,
            scrollTrigger: inBanner ? null : { trigger: el, start: "top 90%", once: true }
          });
        }
      });
    });

    /* 2 · Banner copy and visual settle in on load */
    if (banner) {
      var copyBits = banner.querySelectorAll(".hero__copy > :not(h1), .crumbs");
      gsap.from(copyBits, { opacity: 0, y: 18, duration: 0.9, ease: EASE, stagger: 0.07, delay: 0.25, clearProps: "transform,opacity" });
      var tracker = banner.querySelector(".home-tracker");
      if (tracker) {
        var tl = gsap.timeline({ delay: 0.3 });
        tl.from(tracker, { opacity: 0, y: 40, rotationX: 14, rotationY: -22, duration: 1.4, ease: EASE, clearProps: "transform,opacity" });
        var fill = tracker.querySelector(".progress > span");
        var pct = tracker.querySelector(".ui-card__top.small .mono");
        if (fill) {
          var target = fill.style.width || "0%";
          tl.fromTo(fill, { width: "0%" }, { width: target, duration: 1.6, ease: "power3.out" }, 0.45);
        }
        if (pct) {
          var n = parseInt(pct.textContent, 10) || 0;
          var counter = { v: 0 };
          tl.to(counter, { v: n, duration: 1.6, ease: "power3.out", onUpdate: function () { pct.textContent = Math.round(counter.v) + "%"; } }, 0.45);
        }
        tl.from(tracker.querySelectorAll(".ui-row"), { opacity: 0, x: -10, duration: 0.7, ease: EASE, stagger: 0.07, clearProps: "transform,opacity" }, 0.6);
      } else {
        gsap.from(banner.querySelectorAll(".hero__visual > .ui-card, .hero__visual > .media, .hero__visual > :not(.float-chip):not(.hero__note)"), {
          opacity: 0, y: 28, duration: 1.2, ease: EASE, delay: 0.35, clearProps: "transform,opacity"
        });
      }
      var chips = banner.querySelectorAll(".hero__visual .float-chip");
      gsap.from(chips, { opacity: 0, y: 16, scale: 0.96, duration: 0.9, ease: EASE, stagger: 0.15, delay: 0.9, clearProps: "opacity,scale" });
      chips.forEach(function (chip, i) {
        gsap.to(chip, { y: i % 2 ? 5 : -5, duration: 3.6 + i * 0.5, ease: "sine.inOut", yoyo: true, repeat: -1, delay: 1.8 });
      });
    }

    /* 3 · Photos open from a soft inset */
    document.querySelectorAll("main .media").forEach(function (el) {
      if (el.closest(".card") || (banner && banner.contains(el))) return;
      var img = el.querySelector("img");
      var r = getComputedStyle(el).borderTopLeftRadius || "20px";
      var st = { trigger: el, start: "top 88%", once: true };
      gsap.fromTo(el, { clipPath: "inset(10% 5% 0% 5% round " + r + ")" },
        { clipPath: "inset(0% 0% 0% 0% round " + r + ")", duration: 1.4, ease: EASE, scrollTrigger: st, clearProps: "clipPath" });
      if (img) gsap.fromTo(img, { scale: 1.08 }, { scale: 1, duration: 1.6, ease: EASE, scrollTrigger: st, clearProps: "transform" });
    });

    /* 4 · Process steps: dots appear, connector lines draw */
    document.querySelectorAll(".steps").forEach(function (list) {
      var steps = list.querySelectorAll(".step");
      var tl = gsap.timeline({ scrollTrigger: { trigger: list, start: "top 82%", once: true } });
      tl.from(list.querySelectorAll(".step__dot"), { opacity: 0, scale: 0.6, duration: 0.6, ease: "back.out(1.6)", stagger: 0.16, clearProps: "opacity,transform" }, 0)
        .fromTo(steps, { "--draw": 0 }, { "--draw": 1, duration: 0.7, ease: "power2.inOut", stagger: 0.16 }, 0.25);
    });

    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { window.ScrollTrigger.refresh(); });
  }

  /* Forms: inline validation, then continue to the thank-you page.
     The real submission (HubSpot + legal@nuvior.com, Decision 09) is wired later. */
  document.querySelectorAll("form[data-validate]").forEach(function (form) {
    form.setAttribute("novalidate", "");
    function check(field) {
      var ctrl = field.querySelector("input, select, textarea");
      if (!ctrl) return true;
      var ok = ctrl.checkValidity();
      field.classList.toggle("is-invalid", !ok);
      ctrl.setAttribute("aria-invalid", ok ? "false" : "true");
      return ok;
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var fields = form.querySelectorAll(".field");
      var firstBad = null;
      fields.forEach(function (f) {
        if (!check(f) && !firstBad) firstBad = f;
      });
      if (firstBad) {
        var c = firstBad.querySelector("input, select, textarea");
        if (c) c.focus();
        return;
      }
      window.location.href = form.getAttribute("action") || "thank-you.html";
    });
    form.addEventListener("input", function (e) {
      var f = e.target.closest(".field");
      if (f && f.classList.contains("is-invalid")) check(f);
    });
    form.addEventListener("change", function (e) {
      var f = e.target.closest(".field");
      if (f && f.classList.contains("is-invalid")) check(f);
    });
  });
})();
