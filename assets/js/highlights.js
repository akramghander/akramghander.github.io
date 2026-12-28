(function(){
  var track = document.querySelector('.hl-track');
  if(!track) return;
  var slides = Array.prototype.slice.call(track.querySelectorAll('.hl-slide'));
  var dots = Array.prototype.slice.call(document.querySelectorAll('.hl-dots button'));
  var rtl = getComputedStyle(track).direction === 'rtl';
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var INTERVAL = 1500;      // auto-advance: every 1.5 s per slide
  var VIDEO_FALLBACK = 1500; // the interview slide moves on after 1.5 s too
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
  function go(i, instant){
    i = (i + slides.length) % slides.length;
    var s = slides[i];
    var delta = rtl ? (s.getBoundingClientRect().right - track.getBoundingClientRect().right) : (s.getBoundingClientRect().left - track.getBoundingClientRect().left);
    // automatic steps switch instantly so every slide, including the wrap back to the first, changes exactly every 1.5 s
    track.scrollBy({left: delta, behavior: (reduce || instant) ? 'instant' : 'smooth'});
  }

  // ---- auto-advance ----
  var timer = null, shown = -1, autoMoved = false, hovering = false, touching = false, visible = true, resumeT = null;
  function clearTimer(){ if(timer){ clearTimeout(timer); timer = null; } }
  function paused(){ return hovering || touching || !visible || document.hidden; }
  function schedule(){
    clearTimer();
    if(reduce || paused() || slides.length < 2) return;
    var c = current();
    var v = slides[c].querySelector('video');
    if(v){
      // the interview slide stays until its clip finishes
      timer = setTimeout(advance, VIDEO_FALLBACK);
      return;
    }
    timer = setTimeout(advance, INTERVAL);
  }
  function advance(){ timer = null; if(paused()) return; go(current()+1, true); autoMoved = true; schedule(); }
  function resumeSoon(delay){
    clearTimeout(resumeT);
    resumeT = setTimeout(function(){ touching = false; schedule(); }, delay || 1200);
  }

  function sync(){
    var c = current();
    dots.forEach(function(d,i){ d.setAttribute('aria-current', i===c ? 'true' : 'false'); });
    slides.forEach(function(s,i){
      var v = s.querySelector('video');
      if(!v) return;
      if(i===c && !reduce && visible){
        if(shown !== c){ try { v.currentTime = 0; } catch(e){} }
        var p = v.play(); if(p && p.catch) p.catch(function(){});
      }
      else v.pause();
    });
    if(shown !== c){ shown = c; if(autoMoved && timer){ autoMoved = false; } else { schedule(); } }
  }
  var video = track.querySelector('video');
  if(video){
    video.loop = false;
    video.addEventListener('ended', function(){
      if(slides[current()].contains(video) && !reduce){ clearTimer(); if(!paused()) timer = setTimeout(advance, INTERVAL); }
    });
  }
  var t;
  track.addEventListener('scroll', function(){ clearTimeout(t); t = setTimeout(sync, 120); }, {passive:true});
  var prev = document.querySelector('.hl-prev'), next = document.querySelector('.hl-next');
  if(prev) prev.addEventListener('click', function(){ go(current()-1); schedule(); });
  if(next) next.addEventListener('click', function(){ go(current()+1); schedule(); });
  dots.forEach(function(d,i){ d.addEventListener('click', function(){ go(i); schedule(); }); });

  // pause while the user touches, swipes or hovers, then resume
  var section = track.closest('.hl') || track;
  section.addEventListener('mouseenter', function(){ hovering = true; clearTimer(); });
  section.addEventListener('mouseleave', function(){ hovering = false; schedule(); });
  track.addEventListener('pointerdown', function(){ touching = true; clearTimer(); clearTimeout(resumeT); });
  window.addEventListener('pointerup', function(){ if(touching) resumeSoon(1200); });
  window.addEventListener('pointercancel', function(){ if(touching) resumeSoon(1200); });
  track.addEventListener('touchstart', function(){ touching = true; clearTimer(); clearTimeout(resumeT); }, {passive:true});
  track.addEventListener('touchend', function(){ resumeSoon(1200); }, {passive:true});
  track.addEventListener('focusin', function(){ hovering = true; clearTimer(); });
  track.addEventListener('focusout', function(){ hovering = false; schedule(); });
  track.addEventListener('keydown', function(e){
    if(e.key === 'ArrowLeft'){ e.preventDefault(); go(current() + (rtl ? 1 : -1)); }
    if(e.key === 'ArrowRight'){ e.preventDefault(); go(current() + (rtl ? -1 : 1)); }
  });

  if('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){
        visible = e.isIntersecting;
        var v = track.querySelector('video');
        if(!v) return;
        if(!e.isIntersecting){ v.pause(); clearTimer(); } else { sync(); schedule(); }
      });
    }, {threshold: 0.35});
    io.observe(track);
  }
  document.addEventListener('visibilitychange', function(){ if(document.hidden){ var v = track.querySelector('video'); if(v) v.pause(); clearTimer(); } else { sync(); schedule(); } });
  sync();
  schedule();
})();
