// Consciousness lines: on touch, light a card/hero for ~1.4s (hover does the same with a mouse). Decorative only.
document.addEventListener("pointerdown", function (e) {
  var t = e.target.closest && e.target.closest(".path-card, a.card, .hero");
  if (!t) return;
  t.classList.add("lit");
  clearTimeout(t._clt);
  t._clt = setTimeout(function () { t.classList.remove("lit"); }, 1400);
}, { passive: true });
