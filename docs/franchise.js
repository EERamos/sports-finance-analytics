"use strict";
/* Valoración de franquicias, calculadora de método con supuestos del
   lector. TODOS los números son ilustrativos: no hay valuaciones de
   equipos reales en esta página (las estimaciones anuales son privadas y
   sin licencia verificada para republicar; ver franchise/valuation.py).
   Educación únicamente, no es consejo de inversión. */

function presentValue(revenue, growth, exitMultiple, discountRate, years) {
  const revenueT = revenue * Math.pow(1 + growth, years);
  const exitValue = revenueT * exitMultiple;
  return { revenueT, exitValue, pv: exitValue / Math.pow(1 + discountRate, years) };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { presentValue };
}

if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 0) => x === null || !isFinite(x) ? "-"
    : x.toLocaleString("es-MX", { minimumFractionDigits: d, maximumFractionDigits: d });
  const ids = ["fr-revenue", "fr-multiple", "fr-growth", "fr-rate", "fr-years"];

  function render() {
    const [revenue, multiple, growth, rate, years] =
      ids.map((id) => Number($(id).value));
    $("val-fr-revenue").textContent = "$" + fmt(revenue) + " M";
    $("val-fr-multiple").textContent = fmt(multiple, 1).replace(".", ",") + "×";
    $("val-fr-growth").textContent = fmt(growth, 1).replace(".", ",") + " %";
    $("val-fr-rate").textContent = fmt(rate, 1).replace(".", ",") + " %";
    $("val-fr-years").textContent = years;
    $("out-fr-today").textContent = "$" + fmt(revenue * multiple) + " M";
    const r = presentValue(revenue, growth / 100, multiple, rate / 100, years);
    $("out-fr-exit").textContent = "$" + fmt(r.exitValue) + " M";
    $("out-fr-pv").textContent = "$" + fmt(r.pv) + " M";
    // sensibilidad: múltiplo de salida × crecimiento, resto fijo
    const multiples = [4, 6, 8, 10], growths = [0, 3, 6, 9];
    $("fr-sens-head").innerHTML = "<th>múltiplo \\ crecimiento</th>" +
      growths.map((g) => `<th>${g} %</th>`).join("");
    $("fr-sens-body").innerHTML = multiples.map((m) =>
      `<tr><td>${m}×</td>` + growths.map((g) => {
        const v = presentValue(revenue, g / 100, m, rate / 100, years).pv;
        const hot = m === Math.round(multiple) && g === Math.round(growth);
        return `<td${hot ? ' class="neg"' : ""}>$${fmt(v)} M</td>`;
      }).join("") + "</tr>").join("");
  }
  ids.forEach((id) => $(id).addEventListener("input", render));
  render();
}
