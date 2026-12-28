(function(){
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var doors = Array.prototype.slice.call(document.querySelectorAll('.door'));
  doors.forEach(function(door){
    var btn = door.querySelector('.door-btn');
    var panel = door.querySelector('.door-panel');
    btn.addEventListener('click', function(){
      var open = btn.getAttribute('aria-expanded') === 'true';
      doors.forEach(function(d){
        d.classList.remove('is-open');
        d.querySelector('.door-btn').setAttribute('aria-expanded','false');
        d.querySelector('.door-panel').hidden = true;
      });
      if(!open){
        door.classList.add('is-open');
        btn.setAttribute('aria-expanded','true');
        panel.hidden = false;
      }
    });
  });
  // Typewriter: each door types its question, holds it, then the next door starts.
  // After the 4th door finishes, the cycle starts again from door 1 and keeps looping.
  // The loop only rewrites the question lines; it never opens or closes a door.
  var types = Array.prototype.slice.call(document.querySelectorAll('.door-type'));
  types.forEach(function(el){
    var q = el.getAttribute('data-question');
    var out = el.querySelector('.tw-out');
    if(reduce){ out.textContent = q; return; }
  });
  if(reduce || !types.length) return;
  var idx = 0;
  function run(){
    if(idx >= types.length){
      idx = 0;
      setTimeout(function(){
        types.forEach(function(el){ el.querySelector('.tw-out').textContent = ''; });
        run();
      }, 2200);
      return;
    }
    var el = types[idx], q = el.getAttribute('data-question'), out = el.querySelector('.tw-out');
    out.textContent = '';
    var chars = Array.from(q), ci = 0;
    var caret = document.createElement('span'); caret.className = 'caret'; caret.setAttribute('aria-hidden','true');
    var span = document.createElement('span');
    out.appendChild(span); out.appendChild(caret);
    (function tick(){
      ci++; span.textContent = chars.slice(0, ci).join('');
      if(ci >= chars.length){
        setTimeout(function(){ caret.remove(); idx++; run(); }, 900);
        return;
      }
      setTimeout(tick, 50);
    })();
  }
  setTimeout(run, 400);
})();

/* Door cards: sequential warm glow once the doors come into view (3 pulses, one card after another), then stop.
   Mouse: slight grow and subtle 3D tilt toward the pointer. Touch: gentle press scale only. */
(function(){
  var doors = Array.prototype.slice.call(document.querySelectorAll('.door'));
  if(!doors.length) return;
  var mm = function(q){ return window.matchMedia && matchMedia(q).matches; };
  var reduce = mm('(prefers-reduced-motion: reduce)');

  if(!reduce){
    var started = false;
    var PULSES = 3;          // total soft pulses
    var STEP = 850;          // time from one card lighting to the next
    var run = function(){
      if(started) return;
      started = true;
      for(var k = 0; k < PULSES; k++){
        (function(k){
          setTimeout(function(){
            var d = doors[k % doors.length];
            d.classList.remove('is-glow');
            void d.offsetWidth;
            d.classList.add('is-glow');
            setTimeout(function(){ d.classList.remove('is-glow'); }, 1100);
          }, 350 + k * STEP);
        })(k);
      }
    };
    var target = document.querySelector('.doors');
    if('IntersectionObserver' in window){
      var io = new IntersectionObserver(function(es){
        es.forEach(function(e){ if(e.isIntersecting){ run(); io.disconnect(); } });
      }, {threshold: 0.35});
      io.observe(target);
    } else run();
  }

  var finePointer = mm('(hover: hover) and (pointer: fine)');
  if(finePointer && !reduce){
    doors.forEach(function(card){
      card.classList.add('door-tilt');
      card.addEventListener('pointermove', function(e){
        if(e.pointerType && e.pointerType !== 'mouse') return;
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width;
        var y = (e.clientY - r.top) / r.height;
        var rx = (0.5 - y) * 5;     // max about 2.5 degrees
        var ry = (x - 0.5) * 6;     // max about 3 degrees
        card.classList.add('is-tilting');
        card.style.transform = 'perspective(1100px) rotateX(' + rx.toFixed(2) + 'deg) rotateY(' + ry.toFixed(2) + 'deg) scale(1.015)';
      });
      card.addEventListener('pointerleave', function(){
        card.classList.remove('is-tilting');
        card.style.transform = '';
      });
    });
  } else if(!reduce){
    doors.forEach(function(card){
      card.classList.add('door-press');
      var off = function(){ card.classList.remove('is-pressed'); };
      card.addEventListener('pointerdown', function(){ card.classList.add('is-pressed'); });
      card.addEventListener('pointerup', off);
      card.addEventListener('pointercancel', off);
      card.addEventListener('pointerleave', off);
    });
  }
})();
