/* Subscribe menu («اشترك» / "Subscribe"): one button that opens a small list of free ways to follow the newsletter.
   No libraries, no tracking, no cookies. Markup is static HTML (works without JS as a plain list); this file only adds
   open/close behaviour: aria-expanded toggle, close on outside click / Esc / focus leaving, tap on mobile, edge clamping.

   ============================ EMAIL SLOT (wire Kit here) ============================
   The email entry is a Substack subscribe link. Kit wiring below is unused unless a data-sub-email slot returns.
   To switch it on, paste the email service's form action URL below (Kit: the "action" of the embedded form,
   e.g. https://app.kit.com/forms/XXXXXXX/subscriptions) and, if the service uses another field name, change "field".
   Every <li data-sub-email> on every page then turns into a real email form (input + submit button, opens in a new tab).
   Leave action as "" to keep «قريبًا». Nothing else on the site needs to change.
   ===================================================================================== */
(function () {
  var EMAIL_FORM = {
    action: "https://app.kit.com/forms/10332224/subscriptions", // Kit form "Newsletter site" (uid 3a8332124a)
    method: "post",
    field: "email_address",  // Kit's default field name for the address
    hidden: {}               // extra hidden fields the service asks for, e.g. { "some_name": "value" }
  };

  var AR = (document.documentElement.lang || "").toLowerCase().indexOf("ar") === 0;

  function wireEmail() {
    if (!EMAIL_FORM.action) return;
    var items = document.querySelectorAll("[data-sub-email]");
    Array.prototype.forEach.call(items, function (li) {
      var f = document.createElement("form");
      f.className = "sub-email-form";
      f.action = EMAIL_FORM.action;
      f.method = EMAIL_FORM.method;
      f.target = "_blank";
      f.rel = "noopener";
      var t = document.createElement("span");
      t.className = "sub-t";
      t.textContent = AR ? "بالإيميل" : "By email";
      f.appendChild(t);
      var row = document.createElement("span");
      row.className = "sub-email-row";
      var i = document.createElement("input");
      i.type = "email";
      i.name = EMAIL_FORM.field;
      i.required = true;
      i.autocomplete = "email";
      i.placeholder = AR ? "بريدك الإلكتروني" : "Your email";
      i.setAttribute("aria-label", AR ? "البريد الإلكتروني" : "Email address");
      var b = document.createElement("button");
      b.type = "submit";
      b.textContent = AR ? "اشترك" : "Subscribe";
      row.appendChild(i);
      row.appendChild(b);
      f.appendChild(row);
      Object.keys(EMAIL_FORM.hidden).forEach(function (k) {
        var h = document.createElement("input");
        h.type = "hidden";
        h.name = k;
        h.value = EMAIL_FORM.hidden[k];
        f.appendChild(h);
      });
      li.textContent = "";
      li.removeAttribute("aria-disabled");
      li.classList.remove("sub-soon");
      li.appendChild(f);
    });
  }

  var menus = [];

  function place(m) {
    var p = m.panel;
    p.style.transform = "";
    m.root.classList.remove("sub-up");
    if (m.root.classList.contains("sub-foot")) m.root.classList.add("sub-up");
    var r = p.getBoundingClientRect(), vh = window.innerHeight || document.documentElement.clientHeight;
    if (!m.root.classList.contains("sub-foot")) {
      var b = m.btn.getBoundingClientRect();
      if (r.bottom > vh && b.top > r.height + 12) { m.root.classList.add("sub-up"); r = p.getBoundingClientRect(); }
    }
    var vw = document.documentElement.clientWidth, dx = 0;
    if (r.left < 8) dx = 8 - r.left;
    else if (r.right > vw - 8) dx = vw - 8 - r.right;
    if (dx) p.style.transform = "translateX(" + Math.round(dx) + "px)";
  }

  function setOpen(m, open) {
    m.root.classList.toggle("sub-open", open);
    m.btn.setAttribute("aria-expanded", open ? "true" : "false");
    if (open) { m.panel.hidden = false; place(m); } else { m.panel.hidden = true; }
  }

  function closeAll(except) {
    menus.forEach(function (m) { if (m !== except && !m.panel.hidden) setOpen(m, false); });
  }

  function init() {
    wireEmail();
    var roots = document.querySelectorAll("[data-sub-menu]");
    Array.prototype.forEach.call(roots, function (root) {
      var btn = root.querySelector(".sub-btn"), panel = root.querySelector(".sub-panel");
      if (!btn || !panel) return;
      var m = { root: root, btn: btn, panel: panel };
      menus.push(m);
      root.classList.add("sub-js");
      setOpen(m, false);
      btn.addEventListener("click", function () {
        var willOpen = panel.hidden;
        closeAll(m);
        setOpen(m, willOpen);
      });
      root.addEventListener("focusout", function (e) {
        if (!panel.hidden && e.relatedTarget && !root.contains(e.relatedTarget)) setOpen(m, false);
      });
    });
    if (!menus.length) return;
    document.addEventListener("click", function (e) {
      menus.forEach(function (m) { if (!m.panel.hidden && !m.root.contains(e.target)) setOpen(m, false); });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape" && e.key !== "Esc") return;
      menus.forEach(function (m) {
        if (!m.panel.hidden) { setOpen(m, false); if (m.root.contains(document.activeElement)) m.btn.focus(); }
      });
    });
    window.addEventListener("resize", function () { menus.forEach(function (m) { if (!m.panel.hidden) place(m); }); });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
