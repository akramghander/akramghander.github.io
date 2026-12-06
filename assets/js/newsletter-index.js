/* Renders the newsletter list (newest first) from a JSON array. The page keeps its native
   heading, intro and empty-state text for indexing; this only fills in the list when items exist. */
(function () {
  var box = document.getElementById('nl-list');
  if (!box) return;
  var url = box.getAttribute('data-json');
  var base = box.getAttribute('data-base');
  var empty = document.getElementById('nl-empty');
  function fmt(d) {
    var t = new Date(d + 'T00:00:00Z');
    if (isNaN(t.getTime())) return d || '';
    try {
      return t.toLocaleDateString('ar-EG', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });
    } catch (e) { return d; }
  }
  fetch(url, { cache: 'no-cache' })
    .then(function (r) { return r.ok ? r.json() : []; })
    .then(function (items) {
      if (!Array.isArray(items) || !items.length) return;
      items = items.slice().sort(function (a, b) {
        return String(b.date || '').localeCompare(String(a.date || ''));
      });
      var frag = document.createDocumentFragment();
      var terms = window.GL_TERMS || {};
      items.forEach(function (it) {
        if (!it || !it.slug || !it.title) return;
        var art = document.createElement('article');
        art.className = 'media-item nl-item';
        var a = document.createElement('a');
        a.className = 'title-link';
        a.href = base + encodeURIComponent(it.slug) + '/';
        a.textContent = it.title;
        art.appendChild(a);
        var meta = document.createElement('p');
        meta.className = 'meta';
        var time = document.createElement('time');
        time.setAttribute('datetime', it.date || '');
        time.textContent = fmt(it.date);
        meta.appendChild(time);
        art.appendChild(meta);
        if (it.excerpt) {
          var p = document.createElement('p');
          p.textContent = it.excerpt;
          art.appendChild(p);
        }
        if (Array.isArray(it.tags) && it.tags.length) {
          var tg = document.createElement('div');
          tg.className = 'nl-tags';
          it.tags.forEach(function (t) {
            var s = document.createElement('span');
            if (terms[t]) { var ab = document.createElement('abbr'); ab.className = 'gl'; ab.tabIndex = 0; ab.title = terms[t]; ab.textContent = t; s.appendChild(ab); } else { s.textContent = t; }
            tg.appendChild(s);
          });
          art.appendChild(tg);
        }
        frag.appendChild(art);
      });
      if (!frag.childNodes.length) return;
      box.textContent = '';
      box.appendChild(frag);
      if (empty) empty.hidden = true;
    })
    .catch(function () { /* keep the native empty state */ });
})();
