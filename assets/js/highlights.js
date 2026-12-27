(function(){
  var track = document.querySelector('.hl-track');
  if(!track) return;
  var slides = Array.prototype.slice.call(track.querySelectorAll('.hl-slide'));
  var dots = Array.prototype.slice.call(document.querySelectorAll('.hl-dots button'));
  var rtl = getComputedStyle(track).direction === 'rtl';
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function current(){
    var best = 0, bd = Infinity, tr = track.getBoundingClientRect();
    var tc = rtl ? tr.right : tr.left;
    slides.forEach(function(s,i){
      var r = s.getBoundingClientRect();
      var d = Math.abs((rtl ? r.right : r.left) - tc);
      if(d < bd){ bd = d; best = i; }
    });
    return best;
  }
  function go(i){
    i = Math.max(0, Math.min(slides.length-1, i));
    var s = slides[i];
    var delta = rtl ? (s.getBoundingClientRect().right - track.getBoundingClientRect().right) : (s.getBoundingClientRect().left - track.getBoundingClientRect().left);
    track.scrollBy({left: delta, behavior: reduce ? 'auto' : 'smooth'});
  }
  function sync(){
    var c = current();
    dots.forEach(function(d,i){ d.setAttribute('aria-current', i===c ? 'true' : 'false'); });
    slides.forEach(function(s,i){
      var v = s.querySelector('video');
      if(!v) return;
      if(i===c && !reduce){ var p = v.play(); if(p && p.catch) p.catch(function(){}); }
      else v.pause();
    });
  }
  var t;
  track.addEventListener('scroll', function(){ clearTimeout(t); t = setTimeout(sync, 120); }, {passive:true});
  var prev = document.querySelector('.hl-prev'), next = document.querySelector('.hl-next');
  if(prev) prev.addEventListener('click', function(){ go(current()-1); });
  if(next) next.addEventListener('click', function(){ go(current()+1); });
  dots.forEach(function(d,i){ d.addEventListener('click', function(){ go(i); }); });
  if('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){
        var v = track.querySelector('video');
        if(!v) return;
        if(!e.isIntersecting) v.pause(); else sync();
      });
    }, {threshold: 0.35});
    io.observe(track);
  }
  document.addEventListener('visibilitychange', function(){ if(document.hidden){ var v = track.querySelector('video'); if(v) v.pause(); } else sync(); });
  sync();
})();
