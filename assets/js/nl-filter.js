/* Archive filter by section on /ar/daily/. Without JS all issues stay visible; the buttons appear only when this runs. */
(function () {
  var bar = document.querySelector('.nl-filter');
  var list = document.getElementById('nl-archive');
  if (!bar || !list) return;
  bar.hidden = false;
  var btns = bar.querySelectorAll('button');
  function apply(f) {
    Array.prototype.forEach.call(btns, function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-f') === f ? 'true' : 'false'); });
    Array.prototype.forEach.call(list.children, function (it) { it.hidden = !(f === 'all' || it.getAttribute('data-section') === f); });
  }
  Array.prototype.forEach.call(btns, function (b) { b.addEventListener('click', function () { apply(b.getAttribute('data-f')); }); });
  var m = /[?&]section=(tech|anomalies|witness)/.exec(location.search);
  if (m) apply(m[1]);
})();
