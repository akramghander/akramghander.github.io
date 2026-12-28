/* Renders the newsletter list (newest first) from a JSON array. The page keeps its native
   heading, intro and empty-state text for indexing; this only fills in the list when items exist. */
(function () {
  var box = document.getElementById('nl-list');
  if (!box) return;
  var url = box.getAttribute('data-json');
  var base = box.getAttribute('data-base');
  var thumbBase = box.getAttribute('data-thumb-base') || base;
  var empty = document.getElementById('nl-empty');
  function fmt(d) {
    var t = new Date(d + 'T00:00:00Z');
    if (isNaN(t.getTime())) return d || '';
    try {
      var loc = (document.documentElement.lang || '').toLowerCase().indexOf('ar') === 0 ? 'ar-EG' : 'en-GB';
      return t.toLocaleDateString(loc, { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });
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
        art.className = 'media-item nl-item has-thumb';
        var thumb = document.createElement('a');   // small cover thumbnail at the start side (hidden if the file is missing)
        thumb.className = 'nl-thumb';
        thumb.href = base + encodeURIComponent(it.slug) + '/';
        thumb.tabIndex = -1;
        thumb.setAttribute('aria-hidden', 'true');
        var timg = document.createElement('img');
        timg.src = thumbBase + encodeURIComponent(it.slug) + '/thumb.webp';
        timg.alt = ''; timg.width = 400; timg.height = 225; timg.loading = 'lazy'; timg.decoding = 'async';
        timg.onerror = function () { thumb.hidden = true; };
        thumb.appendChild(timg);
        art.appendChild(thumb);
        var body = art;                              // text goes in .nl-body beside the thumbnail
        art = document.createElement('div');
        art.className = 'nl-body';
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
        body.appendChild(art);
        frag.appendChild(body);
      });
      if (!frag.childNodes.length) return;
      box.textContent = '';
      box.appendChild(frag);
      if (empty) empty.hidden = true;
    })
    .catch(function () { /* keep the native empty state */ });
})();
