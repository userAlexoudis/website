/* Καρδιολογικό Ιατρείο Αλεξούδη Αποστόλου — site behaviour
   Built by CLINICBRAIN · https://clinicbrain.gr/ */
(function () {
  "use strict";

  var q  = function (s, r) { return (r || document).querySelector(s); };
  var qa = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var clamp = function (v) { return v < 0 ? 0 : v > 1 ? 1 : v; };
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var EASE = "cubic-bezier(.16,1,.3,1)";
  var header = q("header");

  /* ---------------------------------------------------------- εμφάνιση σελίδας */
  var page = q('[data-anim="page"]');
  if (page && !reduce) {
    page.style.opacity = "0";
    page.style.filter = "blur(10px)";
    requestAnimationFrame(function () {
      page.style.transition = "opacity 1s ease-in-out, filter 1s ease-in-out";
      page.style.opacity = "1";
      page.style.filter = "blur(0px)";
    });
  }

  qa('[data-anim="hero-in"]').forEach(function (el) {
    if (reduce) return;
    var d = el.getAttribute("data-delay") || "0";
    el.style.opacity = "0";
    el.style.transform = "translateY(50px)";
    requestAnimationFrame(function () {
      el.style.transition = "opacity 1s " + EASE + " " + d + "s, transform 1s " + EASE + " " + d + "s";
      el.style.opacity = "1";
      el.style.transform = "none";
    });
  });

  var cue = q('[data-anim="cue"]');
  if (cue && !reduce) {
    cue.style.opacity = "0";
    setTimeout(function () {
      cue.style.transition = "opacity 1s ease";
      cue.style.opacity = "1";
    }, 1000);
  }

  /* ---------------------------------------------------------- εμφάνιση στο scroll */
  var revealables = qa("[data-reveal]");
  if (revealables.length) {
    if (reduce || !("IntersectionObserver" in window)) {
      revealables.forEach(function (el) { el.classList.add("is-in"); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
        });
      }, { rootMargin: "0px 0px -12% 0px", threshold: 0.08 });
      revealables.forEach(function (el) { io.observe(el); });
    }
  }

  /* ---------------------------------------------------------- parallax + marquees */
  var heroImg = q('[data-anim="hero-img"]');
  var heroContent = q('[data-anim="hero-content"]');
  var hero = heroImg && heroImg.closest("section");
  var marqs = qa('[data-anim="marq"]');
  var ticking = false;

  function frame() {
    ticking = false;
    var y = window.pageYOffset;
    if (hero) {
      var p = clamp(y / hero.offsetHeight);
      if (heroImg) heroImg.style.transform = "translateY(" + (40 * p) + "%) scale(" + (1 + 0.05 * p) + ")";
      if (heroContent) heroContent.style.opacity = String(1 - p);
    }
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var sp = max > 0 ? clamp(y / max) : 0;
    marqs.forEach(function (m) {
      var dir = m.getAttribute("data-dir") === "1";
      m.style.transform = "translateX(" + (dir ? -50 * sp : -50 + 50 * sp) + "%)";
    });
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  if (!reduce && (hero || marqs.length)) {
    addEventListener("scroll", onScroll, { passive: true });
    addEventListener("resize", onScroll);
    frame();
  }

  /* ---------------------------------------------------------- δείκτης ποντικιού */
  var cur = q(".custom-cursor");
  if (cur && matchMedia("(min-width: 768px)").matches && !reduce) {
    addEventListener("mousemove", function (e) {
      cur.style.left = e.clientX + "px";
      cur.style.top = e.clientY + "px";
    });
    addEventListener("mouseover", function (e) {
      var t = e.target;
      cur.classList.toggle("hovering", !!(t.closest && (t.closest("a") || t.closest("button"))));
    });
  }

  /* ---------------------------------------------------------- FAQ */
  qa(".faq-answer").forEach(function (a) {
    var btn = a.parentElement.querySelector("button");
    if (!btn) return;
    btn.setAttribute("aria-expanded", "false");
    btn.addEventListener("click", function () {
      var open = a.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      var ic = btn.querySelector("svg");
      if (ic) ic.style.transform = open ? "rotate(180deg)" : "";
    });
  });

  /* ---------------------------------------------------------- μενού κινητού */
  var menu = q("#cb-menu");
  var burger = q("header button.lg\\:hidden");
  function openMenu() {
    if (!menu) return;
    menu.classList.add("open");
    menu.setAttribute("aria-hidden", "false");
    document.body.classList.add("dln-locked");
    var f = menu.querySelector("a");
    if (f) f.focus();
  }
  function closeMenu() {
    if (!menu) return;
    menu.classList.remove("open");
    menu.setAttribute("aria-hidden", "true");
    document.body.classList.remove("dln-locked");
  }
  if (burger && menu) burger.addEventListener("click", openMenu);
  var mClose = q("#cb-menu-close");
  if (mClose) mClose.addEventListener("click", closeMenu);
  addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });

  /* ---------------------------------------------------------- ομαλή κύλιση */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href*="#"]');
    if (!a) return;
    var href = a.getAttribute("href") || "";
    var hash = href.indexOf("#") === 0 ? href : null;
    if (!hash || hash === "#") { if (menu) closeMenu(); return; }
    var el = q(hash);
    if (!el) return;
    e.preventDefault();
    closeMenu();
    var off = header ? header.getBoundingClientRect().height : 0;
    var y = el.getBoundingClientRect().top + window.pageYOffset - off - 8;
    window.scrollTo({ top: y < 0 ? 0 : y, behavior: reduce ? "auto" : "smooth" });
  });

  /* ---------------------------------------------------------- «ανοιχτά τώρα» */
  var openBadge = q("[data-open-status]");
  if (openBadge) {
    /* Δευ, Τρι, Πεμ: 08:30–13:30 & 17:30–20:00 · Τετ, Παρ: 08:30–13:30 */
    var SCHEDULE = {
      1: [[510, 810], [1050, 1200]],
      2: [[510, 810], [1050, 1200]],
      3: [[510, 810]],
      4: [[510, 810], [1050, 1200]],
      5: [[510, 810]]
    };
    var now = new Date();
    var mins = now.getHours() * 60 + now.getMinutes();
    var today = SCHEDULE[now.getDay()] || [];
    var isOpen = today.some(function (r) { return mins >= r[0] && mins < r[1]; });
    openBadge.textContent = isOpen ? "Ανοιχτά τώρα" : "Κλειστά αυτή τη στιγμή";
    openBadge.classList.add(isOpen ? "is-open" : "is-closed");
  }
})();
