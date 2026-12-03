/* NUVIOR Regulatory — site behaviour (no dependencies) */
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add("js");

  /* Header shadow once the page scrolls */
  var header = document.querySelector(".site-header");
  function onScroll() {
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 8);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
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
