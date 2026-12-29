/* Ask Gemini: static GitHub Pages flow. No API keys and no backend.
   Copies a prompt that already contains the exact page or video URL, then opens Gemini. */
(function () {
  var AR = (document.documentElement.lang || "").toLowerCase().indexOf("ar") === 0;
  var GEMINI = "https://gemini.google.com/app";
  var LABEL = AR ? "اسأل جيميني" : "Ask Gemini";
  var COPIED = AR ? "اتنسخ السؤال. الصقه في جيميني." : "Prompt copied. Paste it in Gemini.";
  var ICON = '<svg class="ask-gemini-icon" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 1.6c.4 3.7 2.7 6 6.4 6.4-3.7.4-6 2.7-6.4 6.4-.4-3.7-2.7-6-6.4-6.4 3.7-.4 6-2.7 6.4-6.4zm7.2 11.2c.2 1.8 1.3 2.9 3.1 3.1-1.8.2-2.9 1.3-3.1 3.1-.2-1.8-1.3-2.9-3.1-3.1 1.8-.2 2.9-1.3 3.1-3.1zM5.2 14.4c.2 1.5 1.1 2.4 2.6 2.6-1.5.2-2.4 1.1-2.6 2.6-.2-1.5-1.1-2.4-2.6-2.6 1.5-.2 2.4-1.1 2.6-2.6z"/></svg>';

  function canonical() {
    var link = document.querySelector('link[rel="canonical"]');
    return (link && link.href) || location.href.split("#")[0];
  }

  function promptFor(url, kind) {
    if (AR) {
      if (kind === "video") return "لخّص هذا الفيديو وناقشه معي. الرابط: " + url;
      if (kind === "page") return "لخّص هذه الصفحة وناقشها معي. الرابط: " + url;
      return "لخّص هذا المقال وناقشه معي. الرابط: " + url;
    }
    if (kind === "video") return "Please summarize this video and discuss it with me. URL: " + url;
    if (kind === "page") return "Please summarize this page and discuss it with me. URL: " + url;
    return "Please summarize this article and discuss it with me. URL: " + url;
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy"); resolve(); }
      catch (e) { reject(e); }
      ta.remove();
    });
  }

  function toast(msg) {
    var el = document.getElementById("ask-gemini-toast");
    if (!el) {
      el = document.createElement("div");
      el.id = "ask-gemini-toast";
      el.className = "ask-gemini-toast";
      el.setAttribute("role", "status");
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.hidden = false;
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.hidden = true; }, 3200);
  }

  function makeButton(url, kind) {
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "ask-gemini";
    btn.setAttribute("data-ask-gemini", kind);
    btn.setAttribute("data-url", url);
    btn.innerHTML = ICON + "<span>" + LABEL + "</span>";
    btn.addEventListener("click", function () {
      var text = promptFor(url, kind);
      copyText(text).then(function () { toast(COPIED); }).catch(function () { toast(text); });
      window.open(GEMINI, "_blank", "noopener");
    });
    return btn;
  }

  function placeAfter(node, btn) {
    if (!node || node.parentNode.querySelector(":scope > .ask-gemini")) return;
    if (node.nextSibling) node.parentNode.insertBefore(btn, node.nextSibling);
    else node.parentNode.appendChild(btn);
  }

  function enhanceArticle() {
    var article = document.querySelector("article.nl-article, article.sm22-page, .nl-article");
    if (!article) return;
    if (article.querySelector(".ask-gemini")) return;
    var h1 = article.querySelector("h1");
    if (!h1) return;
    var wrap = document.createElement("p");
    wrap.className = "ask-gemini-row";
    wrap.appendChild(makeButton(canonical(), "article"));
    if (h1.nextSibling) h1.parentNode.insertBefore(wrap, h1.nextSibling);
    else h1.parentNode.appendChild(wrap);
  }

  function enhanceMediaLists() {
    var path = location.pathname;
    var isVideos = /\/videos\/?$/.test(path);
    var isArticles = /\/articles\/?$/.test(path);
    if (!isVideos && !isArticles) return;
    var kind = isVideos ? "video" : "article";
    Array.prototype.forEach.call(document.querySelectorAll(".media-item"), function (item) {
      if (item.querySelector(".ask-gemini")) return;
      var link = item.querySelector("a.title-link, a.tv-pointer-title, a[href*='youtube'], a[href*='instagram']");
      var url = link && link.href ? link.href : "";
      if (!url && item.querySelector(".icon-links a")) url = item.querySelector(".icon-links a").href;
      if (!url) return;
      var btn = makeButton(url, kind);
      var host = item.querySelector(".video-main") || item;
      host.appendChild(btn);
    });
  }

  function enhanceExplicit() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-ask-gemini-url]"), function (host) {
      if (host.querySelector(".ask-gemini")) return;
      var url = host.getAttribute("data-ask-gemini-url");
      var kind = host.getAttribute("data-ask-gemini-kind") || "article";
      host.appendChild(makeButton(url, kind));
    });
  }

  /* Every other page (hubs, books, about, homepages...): one page-level button.
     Homepages keep it quiet in the footer. Other pages get it right under the H1,
     unless the H1 sits in a top hero block; then it goes just after that block so
     the lines right under the H1 stay untouched. */
  var FALLBACK_CSS = ".ask-gemini-row{margin:.7rem 0 1rem}" +
    ".ask-gemini{display:inline-flex;align-items:center;gap:.4rem;margin:.45rem 0 0;padding:.38rem .8rem;border-radius:999px;border:1px solid #d8d2c4;background:#fffdf8;color:#0f4c5c;font:inherit;font-size:.88rem;font-weight:700;cursor:pointer;line-height:1.2}" +
    ".ask-gemini:hover,.ask-gemini:focus-visible{border-color:#0f4c5c}" +
    ".ask-gemini-icon{display:block;flex:none}" +
    ".ask-gemini-hero-wrap{max-width:1120px;margin:0.9rem auto 0;padding:0 1.2rem;box-sizing:border-box}" +
    ".ask-gemini-toast{position:fixed;inset-inline-start:50%;bottom:1.2rem;transform:translateX(-50%);z-index:80;background:#0f4c5c;color:#fff;padding:.55rem .95rem;border-radius:999px;font-size:.9rem}" +
    "[dir=rtl] .ask-gemini-toast{transform:translateX(50%)}";
  var HOME_CSS = ".site-footer .ask-gemini-row.ask-gemini-home{margin:.35rem 0 0}" +
    ".site-footer .ask-gemini-home .ask-gemini{margin:0;padding:.26rem .68rem;font-size:.8rem;font-weight:600;background:transparent;color:#eef3f9;border-color:rgba(238,243,249,.38)}" +
    ".site-footer .ask-gemini-home .ask-gemini:hover,.site-footer .ask-gemini-home .ask-gemini:focus-visible{border-color:#E3BE74;background:rgba(255,255,255,.06)}";

  function addStyle(id, css) {
    if (document.getElementById(id)) return;
    var st = document.createElement("style");
    st.id = id;
    st.textContent = css;
    document.head.appendChild(st);
  }

  function usesSiteCss() {
    return !!document.querySelector('link[rel="stylesheet"][href*="/assets/css/site.css"]');
  }

  function isHome() {
    var p = location.pathname.replace(/index\.html$/, "");
    return p === "/" || p === "/ar" || p === "/ar/";
  }

  function enhancePage() {
    if (document.querySelector(".ask-gemini-row")) return;
    var article = document.querySelector("article.nl-article, article.sm22-page, .nl-article");
    if (article && article.querySelector(".ask-gemini")) return;
    if (!usesSiteCss()) addStyle("ask-gemini-fallback-style", FALLBACK_CSS);
    var wrap = document.createElement("p");
    wrap.className = "ask-gemini-row";
    if (isHome()) {
      var foot = document.querySelector("footer.site-footer .wrap");
      if (!foot) return;
      addStyle("ask-gemini-home-style", HOME_CSS);
      wrap.className = "ask-gemini-row ask-gemini-home";
      wrap.appendChild(makeButton(canonical(), "page"));
      var small = foot.querySelector("small");
      if (small) foot.insertBefore(wrap, small);
      else foot.appendChild(wrap);
      return;
    }
    var h1 = document.querySelector("main h1") || document.querySelector("h1");
    if (!h1) return;
    var inArticle = !!(article && article.contains(h1));
    var hero = inArticle ? null : h1.closest("section.page-hero, section.hero, .hero-head");
    if (hero && hero.parentNode) {
      wrap.appendChild(makeButton(canonical(), "page"));
      wrap.className = "ask-gemini-row ask-gemini-after-hero";
      if (hero.classList.contains("hero-head")) {
        if (hero.nextSibling) hero.parentNode.insertBefore(wrap, hero.nextSibling);
        else hero.parentNode.appendChild(wrap);
        return;
      }
      var inner = document.createElement("div");
      inner.className = "wrap ask-gemini-hero-wrap";
      inner.appendChild(wrap);
      if (hero.nextSibling) hero.parentNode.insertBefore(inner, hero.nextSibling);
      else hero.parentNode.appendChild(inner);
      return;
    }
    wrap.appendChild(makeButton(canonical(), inArticle ? "article" : "page"));
    if (h1.nextSibling) h1.parentNode.insertBefore(wrap, h1.nextSibling);
    else h1.parentNode.appendChild(wrap);
  }

  enhanceArticle();
  enhanceMediaLists();
  enhanceExplicit();
  enhancePage();
})();
