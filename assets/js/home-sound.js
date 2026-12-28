/* Homepage sound (preview, branch home-sound).
   Small fixed speaker toggle. Default OFF. When ON:
   - calm healing ambient pad (Web Audio, generated in code, no audio files)
   - crisp, brighter typing click with a light echo, synced with the doors typewriter
   - the interview montage card plays with its sound, with its own speaker button
   The choice is remembered in localStorage. If it was ON, sound starts again on the visitor's first tap.
   AudioContext is created only when sound is turned on. Everything pauses while the tab is hidden. */
(function () {
  'use strict';
  var KEY = 'akram-home-sound';
  var lang = (document.documentElement.getAttribute('lang') || 'ar').toLowerCase();
  var AR = lang.indexOf('ar') === 0;
  var T = AR ? {
    on: 'تشغيل الصوت', off: 'إيقاف الصوت',
    von: 'تشغيل صوت المقابلة', voff: 'كتم صوت المقابلة'
  } : {
    on: 'Turn sound on', off: 'Turn sound off',
    von: 'Turn on interview sound', voff: 'Mute interview sound'
  };

  var video = document.querySelector('video.hl-video');
  var want = false;          // visitor wants sound
  var running = false;       // audio actually playing
  var pendingGesture = false;
  var videoOn = false;       // interview card sound (follows the main toggle, can be changed on the card)
  try { want = localStorage.getItem(KEY) === 'on'; } catch (e) {}

  function save() { try { localStorage.setItem(KEY, want ? 'on' : 'off'); } catch (e) {} }

  /* ---------- icons ---------- */
  var ICON_ON = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 9.5v5h3.2L12 18.5v-13L7.2 9.5H4z" fill="currentColor"/><path d="M15.2 8.6a4.6 4.6 0 0 1 0 6.8M17.6 6.2a8 8 0 0 1 0 11.6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
  var ICON_OFF = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 9.5v5h3.2L12 18.5v-13L7.2 9.5H4z" fill="currentColor"/><path d="M15.5 9.5l5 5M20.5 9.5l-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';

  var toggle = document.createElement('button');
  toggle.type = 'button';
  toggle.className = 'sound-toggle';
  toggle.id = 'sound-toggle';
  // Lives in the sticky header, in the free slot of its second row on mobile and beside the language switch on desktop,
  // so it never covers the doors, the carousel dots or the Start here button.
  var langToggle = document.querySelector('.site-header .lang-toggle');
  if (langToggle && langToggle.parentNode) langToggle.parentNode.insertBefore(toggle, langToggle.nextSibling);
  else document.body.appendChild(toggle);
  var inner = document.querySelector('.site-header .header-inner');
  function layoutToggle() {
    if (!inner || !langToggle) return;
    inner.classList.remove('sound-two-rows');
    var lr = langToggle.getBoundingClientRect(), ir = inner.getBoundingClientRect();
    // language switch dropped to a second row?
    if (lr.top - ir.top > 40) inner.classList.add('sound-two-rows');
  }
  layoutToggle();
  window.addEventListener('resize', layoutToggle);
  window.addEventListener('orientationchange', layoutToggle);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(layoutToggle);

  var cardBtn = null;
  if (video) {
    var media = video.closest('.hl-media') || video.parentNode;
    var holder = media.parentNode;
    cardBtn = document.createElement('button');
    cardBtn.type = 'button';
    cardBtn.className = 'hl-sound';
    holder.appendChild(cardBtn);
  }

  function paint() {
    toggle.setAttribute('aria-pressed', want ? 'true' : 'false');
    toggle.setAttribute('aria-label', want ? T.off : T.on);
    toggle.setAttribute('title', want ? T.off : T.on);
    toggle.innerHTML = want ? ICON_ON : ICON_OFF;
    toggle.classList.toggle('is-on', want);
    if (cardBtn) {
      var audible = videoOn && running && !video.muted;
      cardBtn.setAttribute('aria-pressed', videoOn ? 'true' : 'false');
      cardBtn.setAttribute('aria-label', videoOn ? T.voff : T.von);
      cardBtn.innerHTML = videoOn ? ICON_ON : ICON_OFF;
      cardBtn.classList.toggle('is-on', !!audible || (videoOn && want));
    }
  }

  /* ---------- Web Audio ---------- */
  var ctx = null, master = null, ambGain = null, noiseBuf = null;
  var AMB = 0.05;        // very low background level
  var DUCK = 0.012;      // ambient level while the interview plays with sound

  function ensureCtx() {
    if (ctx) return true;
    var AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return false;
    ctx = new AC();
    master = ctx.createGain();
    master.gain.value = 1;
    master.connect(ctx.destination);
    return true;
  }

  function startAmbient() {
    if (ambGain) return;
    var t = ctx.currentTime;
    ambGain = ctx.createGain();
    ambGain.gain.setValueAtTime(0.0001, t);
    ambGain.gain.exponentialRampToValueAtTime(AMB, t + 3.0);

    // warm, open tone for the healing pad
    var lp = ctx.createBiquadFilter();
    lp.type = 'lowpass';
    lp.frequency.value = 1800;
    lp.Q.value = 0.5;
    lp.connect(ambGain);
    ambGain.connect(master);

    // slow filter movement
    var lfo = ctx.createOscillator();
    lfo.type = 'sine';
    lfo.frequency.value = 0.035;
    var lfoAmt = ctx.createGain();
    lfoAmt.gain.value = 500;
    lfo.connect(lfoAmt); lfoAmt.connect(lp.frequency);
    lfo.start(t);

    // calm healing pad: soft 216 Hz warmth, 432 Hz root, 528 Hz layer, gentle fifth 648 Hz
    // each layer swells slowly on its own timing so the pad keeps moving without repeating
    var layers = [
      [216.00, 'sine',     0.30, 0.041, 0.0],
      [432.00, 'sine',     0.34, 0.053, 1.3],
      [432.40, 'triangle', 0.10, 0.047, 2.1],
      [528.00, 'sine',     0.20, 0.061, 0.7],
      [648.00, 'sine',     0.08, 0.037, 2.8]
    ];
    layers.forEach(function (v) {
      var o = ctx.createOscillator();
      o.type = v[1];
      o.frequency.value = v[0];
      var g = ctx.createGain();
      g.gain.value = v[2];
      var swell = ctx.createOscillator();
      swell.type = 'sine';
      swell.frequency.value = v[3];
      var swellAmt = ctx.createGain();
      swellAmt.gain.value = v[2] * 0.45;
      swell.connect(swellAmt); swellAmt.connect(g.gain);
      swell.start(t + v[4]);
      o.connect(g); g.connect(lp);
      o.start(t);
    });

    // very soft shimmer on top (1056 Hz), barely there
    var sh = ctx.createOscillator();
    sh.type = 'sine';
    sh.frequency.value = 1056;
    var shg = ctx.createGain();
    shg.gain.value = 0.025;
    var shl = ctx.createOscillator();
    shl.type = 'sine';
    shl.frequency.value = 0.09;
    var shla = ctx.createGain();
    shla.gain.value = 0.018;
    shl.connect(shla); shla.connect(shg.gain);
    shl.start(t);
    sh.connect(shg); shg.connect(lp);
    sh.start(t);

    // slow breathing of the whole pad
    var breath = ctx.createOscillator();
    breath.type = 'sine';
    breath.frequency.value = 0.06;
    var breathAmt = ctx.createGain();
    breathAmt.gain.value = 0.15;
    breath.connect(breathAmt); breathAmt.connect(ambGain.gain);
    breath.start(t);
  }

  function duck(on) {
    if (!ambGain || !ctx) return;
    var t = ctx.currentTime;
    ambGain.gain.cancelScheduledValues(t);
    ambGain.gain.setTargetAtTime(on ? DUCK : AMB, t, 0.35);
  }

  function stopAmbient() {
    if (!ambGain || !ctx) return;
    var t = ctx.currentTime;
    ambGain.gain.cancelScheduledValues(t);
    ambGain.gain.setTargetAtTime(0.0001, t, 0.25);
  }

  function getNoise() {
    if (noiseBuf) return noiseBuf;
    var len = Math.floor(ctx.sampleRate * 0.05);
    noiseBuf = ctx.createBuffer(1, len, ctx.sampleRate);
    var d = noiseBuf.getChannelData(0);
    for (var i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / len);
    return noiseBuf;
  }

  // light echo for the typing: short delay with a little feedback, low wet mix
  var echoIn = null;
  function getEcho() {
    if (echoIn) return echoIn;
    echoIn = ctx.createGain();
    var delay = ctx.createDelay(1.0);
    delay.delayTime.value = 0.16;
    var fb = ctx.createGain();
    fb.gain.value = 0.28;
    var damp = ctx.createBiquadFilter();
    damp.type = 'lowpass';
    damp.frequency.value = 5200;
    var wet = ctx.createGain();
    wet.gain.value = 0.22;
    echoIn.connect(delay);
    delay.connect(damp); damp.connect(fb); fb.connect(delay);
    damp.connect(wet); wet.connect(master);
    return echoIn;
  }

  var lastClick = 0;
  function typeClick() {
    if (!running || !ctx || document.hidden) return;
    var now = performance.now();
    if (now - lastClick < 60) return;   // throttle so fast typing does not pile up
    lastClick = now;
    var t = ctx.currentTime;
    var r = 0.92 + Math.random() * 0.16;  // slight random pitch
    var echo = getEcho();

    // crisp, bright key click: short noise burst, high band, sharp attack
    var src = ctx.createBufferSource();
    src.buffer = getNoise();
    src.playbackRate.value = 1.6 * r;
    var hp = ctx.createBiquadFilter();
    hp.type = 'highpass';
    hp.frequency.value = 2400;
    var bp = ctx.createBiquadFilter();
    bp.type = 'bandpass';
    bp.frequency.value = 4600 * r;
    bp.Q.value = 1.6;
    var g = ctx.createGain();
    var peak = 0.36 + Math.random() * 0.08;
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(peak, t + 0.001);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 0.022);
    src.connect(hp); hp.connect(bp); bp.connect(g);
    g.connect(master); g.connect(echo);
    src.start(t);
    src.stop(t + 0.035);

    // bright key tone, higher pitch, quick decay
    var o = ctx.createOscillator();
    o.type = 'triangle';
    o.frequency.setValueAtTime(2600 * r, t);
    o.frequency.exponentialRampToValueAtTime(1700 * r, t + 0.025);
    var og = ctx.createGain();
    og.gain.setValueAtTime(0.0001, t);
    og.gain.exponentialRampToValueAtTime(0.13, t + 0.001);
    og.gain.exponentialRampToValueAtTime(0.0001, t + 0.03);
    o.connect(og);
    og.connect(master); og.connect(echo);
    o.start(t); o.stop(t + 0.04);
  }

  /* ---------- doors typing sync ---------- */
  var outs = Array.prototype.slice.call(document.querySelectorAll('.door-type .tw-out'));
  if (outs.length && 'MutationObserver' in window) {
    var lastLen = outs.map(function (o) { return o.textContent.length; });
    var mo = new MutationObserver(function () {
      outs.forEach(function (o, i) {
        var txt = o.textContent, len = txt.length;
        if (len > lastLen[i]) {
          var ch = Array.from(txt).pop();
          if (ch && !/\s/.test(ch)) typeClick();
        }
        lastLen[i] = len;
      });
    });
    outs.forEach(function (o) { mo.observe(o, { childList: true, characterData: true, subtree: true }); });
  }

  /* ---------- interview card ---------- */
  function videoVisible() {
    if (!video) return false;
    var slide = video.closest('.hl-slide');
    var track = video.closest('.hl-track');
    if (!slide || !track) return false;
    var a = slide.getBoundingClientRect(), b = track.getBoundingClientRect();
    return Math.abs((a.left + a.right) / 2 - (b.left + b.right) / 2) < a.width / 2;
  }
  function applyVideo() {
    if (!video) return;
    var audible = running && videoOn && !document.hidden;
    video.muted = !audible;
    if (audible) {
      video.volume = 0.85;
      if (video.paused && videoVisible() && !video.ended) { var p = video.play(); if (p && p.catch) p.catch(function () {}); }
    }
    updateDuck();
    paint();
  }
  function updateDuck() {
    if (!video) return;
    duck(running && videoOn && !video.muted && !video.paused && !video.ended && videoVisible());
  }
  if (video) {
    ['play', 'pause', 'ended', 'volumechange'].forEach(function (ev) { video.addEventListener(ev, updateDuck); });
    var track = video.closest('.hl-track');
    if (track) track.addEventListener('scroll', function () { setTimeout(updateDuck, 150); }, { passive: true });
    setInterval(updateDuck, 1000);
  }

  /* ---------- state ---------- */
  function start() {
    if (!ensureCtx()) return;
    running = true;
    var go = function () {
      if (!running) return;
      if (!ambGain) startAmbient();
      else {
        var t = ctx.currentTime;
        ambGain.gain.cancelScheduledValues(t);
        ambGain.gain.setTargetAtTime(AMB, t, 0.6);
      }
      applyVideo();
    };
    if (ctx.state === 'suspended') ctx.resume().then(go, go); else go();
    paint();
  }

  function stop() {
    running = false;
    stopAmbient();
    applyVideo();
    paint();
  }

  toggle.addEventListener('click', function (e) {
    e.preventDefault();
    pendingGesture = false;
    want = !want;
    save();
    if (want) { videoOn = true; start(); } else { videoOn = false; stop(); }
  });

  if (cardBtn) {
    var swallow = function (e) { e.stopPropagation(); };
    cardBtn.addEventListener('pointerdown', swallow);
    cardBtn.addEventListener('touchstart', swallow, { passive: false });
    cardBtn.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopPropagation();
      pendingGesture = false;
      videoOn = !videoOn;
      if (videoOn && !running) { want = true; save(); start(); }
      else applyVideo();
      paint();
    });
  }

  /* remembered ON: start on the first tap or key press anywhere */
  function firstGesture(e) {
    if (!pendingGesture) return;
    if (e.target && e.target.closest && (e.target.closest('#sound-toggle') || e.target.closest('.hl-sound'))) return;
    pendingGesture = false;
    start();
    removeGesture();
  }
  function removeGesture() {
    document.removeEventListener('pointerdown', firstGesture, true);
    document.removeEventListener('keydown', firstGesture, true);
    document.removeEventListener('touchend', firstGesture, true);
  }
  if (want) {
    videoOn = true;
    pendingGesture = true;
    document.addEventListener('pointerdown', firstGesture, true);
    document.addEventListener('keydown', firstGesture, true);
    document.addEventListener('touchend', firstGesture, true);
  }

  document.addEventListener('visibilitychange', function () {
    if (!ctx) return;
    if (document.hidden) {
      if (video && !video.muted) video.muted = true;
      if (ctx.state === 'running') ctx.suspend();
    } else if (running) {
      ctx.resume().then(function () { applyVideo(); }, function () {});
    }
  });

  paint();
})();
