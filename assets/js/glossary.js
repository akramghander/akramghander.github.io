/* Accessible tooltips for acronyms: <abbr class="gl" title="...">. Works on hover, keyboard focus and tap (touch).
   Without JavaScript the native title tooltip still shows (first line = label, then the definition).
   Terms with a glossary page (ADO, ARO) show a «صفحة المصطلح» link inside the tooltip. */
(function () {
  var AR = (document.documentElement.lang || "").toLowerCase().indexOf("ar") === 0;
  window.GL_TERMS = AR ? {
    "SEO": {label: "مصطلح متداول", def: "تحسين محركات البحث (Search Engine Optimization): أن يظهر موقعك في نتائج البحث التقليدية."},
    "AEO": {label: "مصطلح متداول", def: "تحسين محركات الإجابة (Answer Engine Optimization): أن تكون إجابة مباشرة تعرضها محركات الإجابة.", href: "https://akramghander.substack.com/p/38a"},
    "GEO": {label: "مصطلح متداول", def: "تحسين الظهور في المحركات التوليدية (Generative Engine Optimization): أن تُقتبس في إجابات الذكاء الاصطناعي.", href: "https://medium.com/@akramghander5/beyond-geo-e33ae9ad708b"},
    "AIVO": {label: "مصطلح متداول", def: "تحسين الظهور في الذكاء الاصطناعي (AI Visibility Optimization): أن يعرف النموذج اسمك ويذكرك.", href: "https://akramghander.substack.com/p/38a"},
    "ADO": {label: "تسمية المؤلف", def: "تحسين اكتشاف وكلاء الذكاء الاصطناعي لك (Agent Discovery Optimization): أن يكتشفك وكيل الذكاء الاصطناعي. مصطلح ما زال يتشكّل.", href: "/ar/glossary/ado/"},
    "ARO": {label: "تسمية المؤلف", def: "تحسين توصية وكلاء الذكاء الاصطناعي بك (Agent Recommendation Optimization): أن تكون الخيار الذي يوصي به الوكيل ويختاره. مصطلح ما زال يتشكّل.", href: "/ar/glossary/aro/"}
  } : {
    "SEO": {label: "Common term", def: "Search Engine Optimization: appearing in ordinary search results."},
    "AEO": {label: "Common term", def: "Answer Engine Optimization: being the direct answer shown by answer engines.", href: "https://akramghander.substack.com/p/38a"},
    "GEO": {label: "Common term", def: "Generative Engine Optimization: being cited in AI answers.", href: "https://medium.com/@akramghander5/beyond-geo-e33ae9ad708b"},
    "AIVO": {label: "Common term", def: "AI Visibility Optimization: the model knowing your name and mentioning you.", href: "https://akramghander.substack.com/p/38a"},
    "ADO": {label: "Author's term", def: "Agent Discovery Optimization: being found by an AI agent. The term is still taking shape.", href: "/glossary/ado/"},
    "ARO": {label: "Author's term", def: "Agent Recommendation Optimization: being the option an agent recommends and chooses. The term is still taking shape.", href: "/glossary/aro/"}
  };
  window.GL_PAGE_LINK = AR ? "صفحة المصطلح \u2190" : "Term page";
})();
(function () {
  var tip = null, current = null, shownAt = 0, hideTimer = null;
  function make() {
    tip = document.createElement('div');
    tip.className = 'gl-tip';
    tip.id = 'gl-tip';
    tip.setAttribute('role', 'tooltip');
    tip.hidden = true;
    tip.addEventListener('mouseover', function () { clearTimeout(hideTimer); });
    tip.addEventListener('mouseout', function () { scheduleHide(); });
    document.body.appendChild(tip);
  }
  function target(el) {
    if (!el || !el.closest) return null;
    var a = el.closest('abbr.gl');
    if (a) return a;
    var l = el.closest('a');
    return l ? l.querySelector('abbr.gl') : null;
  }
  function fill(a) {
    var key = (a.textContent || '').trim(), t = window.GL_TERMS[key];
    if (a.hasAttribute('title')) { a.setAttribute('data-def', a.getAttribute('title')); a.removeAttribute('title'); }
    tip.textContent = '';
    if (t) {
      var l = document.createElement('strong'); l.className = 'gl-tip-label'; l.textContent = t.label; tip.appendChild(l);
      var d = document.createElement('span'); d.textContent = t.def; tip.appendChild(d);
      if (t.href && t.href.charAt(0) === '/') {
        var k = document.createElement('a'); k.href = t.href; k.className = 'gl-tip-link'; k.textContent = window.GL_PAGE_LINK || 'Term page'; tip.appendChild(k);
      }
      tip.classList.toggle('has-link', !!(t.href && t.href.charAt(0) === '/'));
      return true;
    }
    var def = a.getAttribute('data-def');
    if (!def) return false;
    var parts = def.split('\n');
    if (parts.length > 1) { var l2 = document.createElement('strong'); l2.className = 'gl-tip-label'; l2.textContent = parts.shift(); tip.appendChild(l2); }
    var d2 = document.createElement('span'); d2.textContent = parts.join(' '); tip.appendChild(d2);
    tip.classList.remove('has-link');
    return true;
  }
  function show(a) {
    if (!tip) make();
    clearTimeout(hideTimer);
    if (!fill(a)) return;
    current = a;
    shownAt = Date.now();
    tip.hidden = false;
    a.setAttribute('aria-describedby', 'gl-tip');
    var r = a.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight, vw = document.documentElement.clientWidth;
    var left = r.left + r.width / 2 - w / 2;
    left = Math.max(8, Math.min(left, vw - w - 8));
    var top = r.top - h - 4;
    if (top < 8) top = r.bottom + 4;
    tip.style.left = left + 'px';
    tip.style.top = top + 'px';
  }
  function hide() {
    clearTimeout(hideTimer);
    if (!tip) return;
    tip.hidden = true;
    if (current) current.removeAttribute('aria-describedby');
    current = null;
  }
  function scheduleHide() { clearTimeout(hideTimer); hideTimer = setTimeout(hide, 250); }
  document.addEventListener('mouseover', function (e) { var a = target(e.target); if (a) show(a); });
  document.addEventListener('mouseout', function (e) { if (target(e.target)) scheduleHide(); });
  document.addEventListener('focusin', function (e) { var a = target(e.target); if (a) show(a); });
  document.addEventListener('focusout', function (e) { if (target(e.target)) hide(); });
  document.addEventListener('click', function (e) {
    if (tip && tip.contains(e.target)) return;   /* tapping the tooltip itself (its link) must not close it first */
    var a = target(e.target);
    if (a && a === current && !tip.hidden && !e.target.closest('a') && Date.now() - shownAt > 500) hide(); else if (a) show(a); else hide();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') hide(); });
  window.addEventListener('scroll', function () { if (Date.now() - shownAt > 400) hide(); }, { passive: true });
})();
/* «مفتاح المصطلحات» chip (<details class="nl-glossary"> in the issue meta line).
   Closed by default. Mouse hover opens it (and closes on leave); a click/tap toggles and pins it.
   Outside click/tap or Esc closes it. The glossary text itself is plain HTML, so it works and is readable without JS. */
(function () {
  var d = document.querySelector('details.nl-glossary');
  if (!d) return;
  var s = d.querySelector('summary'), hoverOpen = false, t = null;
  function sync() { s.setAttribute('aria-expanded', d.open ? 'true' : 'false'); if (!d.open) hoverOpen = false; }
  d.addEventListener('toggle', sync); sync();
  d.addEventListener('pointerenter', function (e) { if (e.pointerType !== 'mouse') return; clearTimeout(t); if (!d.open) { hoverOpen = true; d.open = true; } });
  d.addEventListener('pointerleave', function (e) { if (e.pointerType !== 'mouse' || !hoverOpen) return; clearTimeout(t); t = setTimeout(function () { if (hoverOpen) d.open = false; }, 300); });
  s.addEventListener('click', function (e) { if (hoverOpen) { e.preventDefault(); hoverOpen = false; clearTimeout(t); } });
  document.addEventListener('click', function (e) { if (d.open && !d.contains(e.target)) d.open = false; });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && d.open) { d.open = false; s.focus(); } });
})();
