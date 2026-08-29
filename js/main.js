(function () {
  "use strict";

  var cfg = window.SITE_CONFIG || {};

  /* Inject business info into any element with a data-config attribute.
     Usage: <span data-config="phoneDisplay"></span>
            <a data-config-href="phoneHref" data-href-prefix="tel:">Call</a> */
  function injectConfig() {
    document.querySelectorAll("[data-config]").forEach(function (el) {
      var key = el.getAttribute("data-config");
      if (cfg[key] !== undefined) el.textContent = cfg[key];
    });
    document.querySelectorAll("[data-config-href]").forEach(function (el) {
      var key = el.getAttribute("data-config-href");
      var prefix = el.getAttribute("data-href-prefix") || "";
      if (cfg[key] !== undefined) el.setAttribute("href", prefix + cfg[key]);
    });
  }

  /* Mobile nav toggle */
  function initMobileNav() {
    var toggle = document.querySelector(".menu-toggle");
    var nav = document.querySelector(".mobile-nav");
    if (!toggle || !nav) return;
    toggle.addEventListener("click", function () {
      var isOpen = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
    });
  }

  /* Lightweight scroll reveal */
  function initReveal() {
    var items = document.querySelectorAll(".reveal");
    if (!items.length) return;
    if (!("IntersectionObserver" in window)) {
      items.forEach(function (el) { el.classList.add("is-visible"); });
      return;
    }
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    items.forEach(function (el) { observer.observe(el); });
  }

  /* Optional analytics loaders — only fire if IDs are supplied in config.js */
  function initAnalytics() {
    if (cfg.googleAnalyticsId) {
      var s = document.createElement("script");
      s.async = true;
      s.src = "https://www.googletagmanager.com/gtag/js?id=" + cfg.googleAnalyticsId;
      document.head.appendChild(s);
      window.dataLayer = window.dataLayer || [];
      function gtag() { window.dataLayer.push(arguments); }
      gtag("js", new Date());
      gtag("config", cfg.googleAnalyticsId);
    }
    if (cfg.googleTagManagerId) {
      var g = document.createElement("script");
      g.innerHTML =
        "(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});" +
        "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';" +
        "j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);" +
        "})(window,document,'script','dataLayer','" + cfg.googleTagManagerId + "');";
      document.head.appendChild(g);
    }
  }

  document.addEventListener("DOMContentLoaded", function () {
    injectConfig();
    initMobileNav();
    initReveal();
    initAnalytics();
  });
})();
