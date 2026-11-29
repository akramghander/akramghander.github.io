(function () {
  const img = document.getElementById("viewer-img");
  const cap = document.getElementById("viewer-caption");
  const book = document.getElementById("viewer-book");
  const page = document.getElementById("viewer-page");
  if (!img || !book || !page) return;

  const pages = {
    "science-and-magic": {
      1: "/assets/img/pages/science-and-magic-p1-placeholder.jpg",
      2: "/assets/img/pages/science-and-magic-p2-placeholder.jpg",
      3: "/assets/img/pages/science-and-magic-p3-placeholder.jpg",
    },
  };

  function update() {
    const b = book.value;
    const p = page.value;
    const src = (pages[b] || {})[p];
    if (!src) return;
    img.src = src;
    img.alt = (img.getAttribute("data-alt-template") || "Placeholder for page {n} — not a real book page").replace("{n}", p);
    if (cap) {
      const t = cap.getAttribute("data-template") || cap.textContent;
      cap.textContent = t.replace("{n}", p);
    }
  }
  book.addEventListener("change", update);
  page.addEventListener("change", update);
})();
