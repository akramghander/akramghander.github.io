/* Accessible tooltips for acronyms: <abbr class="gl" title="...">. Works on hover, keyboard focus and tap.
   Without JavaScript the native title tooltip still shows. */
window.GL_TERMS = {
 "SEO": "تحسين محركات البحث (Search Engine Optimization): أن يظهر موقعك في نتائج البحث التقليدية.",
 "AEO": "تحسين محركات الإجابة (Answer Engine Optimization): أن تكون إجابة مباشرة تعرضها محركات الإجابة.",
 "GEO": "تحسين الظهور في المحركات التوليدية (Generative Engine Optimization): أن تُقتبس في إجابات الذكاء الاصطناعي.",
 "AIVO": "تحسين الظهور في الذكاء الاصطناعي (AI Visibility Optimization): أن يعرف النموذج اسمك ويذكرك.",
 "ADO/ARO": "ADO (Agent Discovery Optimization): أن يكتشفك وكيل الذكاء الاصطناعي. ARO (Agent Recommendation Optimization): أن تكون الخيار الذي يوصي به الوكيل ويختاره. مصطلحات ما زالت تتشكّل.",
 "ASO/ARO": "ADO (Agent Discovery Optimization): أن يكتشفك وكيل الذكاء الاصطناعي. ARO (Agent Recommendation Optimization): أن تكون الخيار الذي يوصي به الوكيل ويختاره. مصطلحات ما زالت تتشكّل."
};
(function () {
  var tip = null, current = null, shownAt = 0;
  function make() {
    tip = document.createElement('div');
    tip.className = 'gl-tip';
    tip.id = 'gl-tip';
    tip.setAttribute('role', 'tooltip');
    tip.hidden = true;
    document.body.appendChild(tip);
  }
  function target(el) {
    if (!el || !el.closest) return null;
    var a = el.closest('abbr.gl');
    if (a) return a;
    var l = el.closest('a');
    return l ? l.querySelector('abbr.gl') : null;
  }
  function show(a) {
    if (!tip) make();
    if (a.hasAttribute('title')) { a.setAttribute('data-def', a.getAttribute('title')); a.removeAttribute('title'); }
    var def = a.getAttribute('data-def');
    if (!def) return;
    current = a;
    shownAt = Date.now();
    tip.textContent = def;
    tip.hidden = false;
    a.setAttribute('aria-describedby', 'gl-tip');
    var r = a.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight, vw = document.documentElement.clientWidth;
    var left = r.left + r.width / 2 - w / 2;
    left = Math.max(8, Math.min(left, vw - w - 8));
    var top = r.top - h - 8;
    if (top < 8) top = r.bottom + 8;
    tip.style.left = left + 'px';
    tip.style.top = top + 'px';
  }
  function hide() {
    if (!tip) return;
    tip.hidden = true;
    if (current) current.removeAttribute('aria-describedby');
    current = null;
  }
  document.addEventListener('mouseover', function (e) { var a = target(e.target); if (a) show(a); });
  document.addEventListener('mouseout', function (e) { if (target(e.target)) hide(); });
  document.addEventListener('focusin', function (e) { var a = target(e.target); if (a) show(a); });
  document.addEventListener('focusout', function (e) { if (target(e.target)) hide(); });
  document.addEventListener('click', function (e) {
    var a = target(e.target);
    if (a && a === current && !tip.hidden && !e.target.closest('a') && Date.now() - shownAt > 500) hide(); else if (a) show(a); else hide();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') hide(); });
  window.addEventListener('scroll', function () { if (Date.now() - shownAt > 400) hide(); }, { passive: true });
})();
