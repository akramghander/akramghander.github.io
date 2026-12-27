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
