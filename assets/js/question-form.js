(function () {
  const form = document.getElementById("question-form");
  if (!form) return;
  const status = form.querySelector(".form-status");
  const to = form.getAttribute("data-email") || "akramghander5@gmail.com";
  const subject = form.getAttribute("data-subject") || "Self-development question";
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    const name = (form.querySelector('[name="name"]') || {}).value || "";
    const question = (form.querySelector('[name="question"]') || {}).value || "";
    const body = "Name: " + name.trim() + "\n\n" + question.trim();
    const href = "mailto:" + to + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    if (status) status.textContent = form.getAttribute("data-status") || "Opening your email app…";
    window.location.href = href;
  });
})();
