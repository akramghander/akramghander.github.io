/* File 000 free-download form (Anomaly Files pages, AR + EN).
   Posts to Kit form 10332224 with fields[file000]=ar|en. A Kit automation ("File 000 · AR/EN form request") watches that field,
   tags the subscriber (file-000, file-000-ar|en) and starts a one-email sequence with the PDF link. Only people who use THIS form
   get the file email. The visitor stays on the page; the thank-you message appears inline. Without JS the form posts normally. */
(function () {
  var forms = document.querySelectorAll("form[data-file000]");
  Array.prototype.forEach.call(forms, function (f) {
    var lang = f.getAttribute("data-file000");
    var ar = lang === "ar";
    var msg = f.parentNode.querySelector(".f000-msg");
    var btn = f.querySelector("button[type=submit]");
    var label = btn.textContent;
    var T = ar ? {
      ok: "تمام! هيوصلك الملف 000 على بريدك خلال دقايق. شوف الـ Spam لو ما لقيتوش.",
      wait: "جاري الإرسال…",
      guard: "Kit طلب خطوة تحقق أمني قبل الاشتراك. كمّلها من هنا:",
      guardLink: "خطوة التحقق",
      err: "حصلت مشكلة في الإرسال. جرّب تاني بعد شوية."
    } : {
      ok: "Done! File 000 will reach your inbox within minutes. Check your Spam folder if you don't see it.",
      wait: "Sending…",
      guard: "Kit asked for a quick security check before subscribing. Finish it here:",
      guardLink: "Security check",
      err: "Something went wrong. Please try again in a moment."
    };
    function show(text, ok, link) {
      msg.textContent = "";
      msg.appendChild(document.createTextNode(text + (link ? " " : "")));
      if (link) { var a = document.createElement("a"); a.href = link.href; a.target = "_blank"; a.rel = "noopener"; a.textContent = link.text; msg.appendChild(a); }
      msg.className = "f000-msg " + (ok ? "ok" : "bad");
      msg.hidden = false;
    }
    f.addEventListener("submit", function (e) {
      if (!window.fetch || !window.FormData) return;
      e.preventDefault();
      btn.disabled = true; btn.textContent = T.wait;
      fetch(f.action, { method: "POST", body: new FormData(f), headers: { Accept: "application/json" } })
        .then(function (r) { return r.json(); })
        .then(function (d) {
          if (d && d.status === "quarantined" && d.url) { show(T.guard, false, { href: d.url, text: T.guardLink }); }
          else if (d && (d.status === "success" || d.status === "created" || d.status === "ok")) { f.hidden = true; show(T.ok, true); }
          else { show(T.err, false); }
        })
        .catch(function () { show(T.err, false); })
        .then(function () { btn.disabled = false; btn.textContent = label; });
    });
  });
})();
