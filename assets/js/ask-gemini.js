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
      return kind === "video"
        ? "لخّص هذا الفيديو وناقشه معي. الرابط: " + url
        : "لخّص هذا المقال وناقشه معي. الرابط: " + url;
    }
    return kind === "video"
      ? "Please summarize this video and discuss it with me. URL: " + url
      : "Please summarize this article and discuss it with me. URL: " + url;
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

  enhanceArticle();
  enhanceMediaLists();
  enhanceExplicit();
})();
