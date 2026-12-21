/* «استمع للمقال» audio bar for daily newsletter issues. No dependencies; plain HTML5 <audio>. */
(function () {
  function fmt(s) {
    if (!isFinite(s) || s < 0) s = 0;
    s = Math.floor(s);
    var m = Math.floor(s / 60), r = s % 60;
    return m + ':' + (r < 10 ? '0' : '') + r;
  }
  var SPEEDS = [1, 1.25, 1.5];
  function init(box) {
    var audio = box.querySelector('audio');
    var play = box.querySelector('.nl-audio-play');
    var seek = box.querySelector('.nl-audio-seek');
    var time = box.querySelector('.nl-audio-time');
    var speed = box.querySelector('.nl-audio-speed');
    if (!audio || !play || !seek) return;
    var total = parseFloat(box.getAttribute('data-duration')) || 0;
    var si = 0;
    function dur() { return (isFinite(audio.duration) && audio.duration > 0) ? audio.duration : total; }
    function paint() {
      var d = dur(), c = audio.currentTime || 0;
      var pct = d ? Math.min(100, (c / d) * 100) : 0;
      seek.value = pct;
      seek.style.setProperty('--p', pct + '%');
      if (time) time.textContent = fmt(c) + ' / ' + fmt(d);
      seek.setAttribute('aria-valuetext', fmt(c) + ' من ' + fmt(d));
    }
    function state() {
      var playing = !audio.paused && !audio.ended;
      box.classList.toggle('is-playing', playing);
      play.setAttribute('aria-label', playing ? 'إيقاف مؤقت' : 'استمع للمقال');
      play.setAttribute('aria-pressed', playing ? 'true' : 'false');
    }
    play.addEventListener('click', function () {
      if (audio.paused || audio.ended) {
        var p = audio.play();
        if (p && p.catch) p.catch(function () {});
      } else {
        audio.pause();
      }
    });
    seek.addEventListener('input', function () {
      var d = dur();
      if (d) { audio.currentTime = (parseFloat(seek.value) / 100) * d; paint(); }
    });
    if (speed) speed.addEventListener('click', function () {
      si = (si + 1) % SPEEDS.length;
      audio.playbackRate = SPEEDS[si];
      speed.textContent = SPEEDS[si] + 'x';
      speed.setAttribute('aria-label', 'سرعة التشغيل ' + SPEEDS[si] + 'x');
    });
    ['timeupdate', 'loadedmetadata', 'durationchange', 'seeked', 'ended'].forEach(function (ev) { audio.addEventListener(ev, paint); });
    ['play', 'pause', 'ended'].forEach(function (ev) { audio.addEventListener(ev, state); });
    audio.addEventListener('ended', function () { audio.currentTime = 0; paint(); });
    paint(); state();
  }
  function boot() { Array.prototype.forEach.call(document.querySelectorAll('[data-article-audio]'), init); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
