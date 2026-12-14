"use strict";
/* Glosario quant-deporte (ola 6): filtro en el cliente, sin acentos. */
function normalizeGloss(s) {
  return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { normalizeGloss };
}
if (typeof document !== "undefined") {
  const q = document.getElementById("gloss-q");
  const items = [...document.querySelectorAll(".gloss-item")];
  const groups = [...document.querySelectorAll(".gloss-group")];
  const count = document.getElementById("gloss-count");
  const empty = document.getElementById("gloss-empty");
  function render() {
    const needle = normalizeGloss(q.value).trim();
    let visible = 0;
    items.forEach((el) => {
      const hit = !needle || normalizeGloss(el.textContent).includes(needle);
      el.hidden = !hit;
      if (hit) visible++;
    });
    groups.forEach((g) => {
      let el = g.nextElementSibling, any = false;
      if (el) any = [...el.querySelectorAll(".gloss-item")].some((i) => !i.hidden);
      g.hidden = !any;
      if (el) el.hidden = !any;
    });
    count.textContent = visible + " de " + items.length + " términos";
    empty.hidden = visible > 0;
  }
  q.addEventListener("input", render);
  render();
}
