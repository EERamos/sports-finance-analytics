"use strict";
/* Derechos de medios (ola 7), METODOLOGÍA + calculadora ilustrativa.
   Ningún contrato ni liga real: supuestos del lector. Mismas fórmulas que
   crossover/media_rights.py (pago al inicio de cada año del ciclo). */
function mediaPresentValue(first, growth, discount, years) {
  let pv = 0;
  for (let t = 0; t < years; t++) {
    pv += first * (1 + growth) ** t / (1 + discount) ** t;
  }
  return pv;
}
function analyzeMedia(first = 100, growth = 0.05, discount = 0.08,
                      years = 6, renewal = 1.3) {
  const pvCycle = mediaPresentValue(first, growth, discount, years);
  const lastYear = first * (1 + growth) ** (years - 1);
  const pvNext = mediaPresentValue(lastYear * renewal, growth, discount, years)
    / (1 + discount) ** years;
  let nominal = 0;
  for (let t = 0; t < years; t++) nominal += first * (1 + growth) ** t;
  return { pvCycle, nominal, lastYear, pvNext,
           pvTwo: pvCycle + pvNext,
           shareRenewal: pvNext / (pvCycle + pvNext),
           flatEquivalent: pvCycle / mediaPresentValue(1, 0, discount, years) };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { presentValue:mediaPresentValue, analyzeMedia };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const ids = ["md-growth", "md-discount", "md-years", "md-renewal"];
  function render() {
    const g = Number($("md-growth").value);
    const r = Number($("md-discount").value);
    const years = Number($("md-years").value);
    const renewal = Number($("md-renewal").value);
    $("val-md-growth").textContent = fmt(g, 0) + " %";
    $("val-md-discount").textContent = fmt(r, 0) + " %";
    $("val-md-years").textContent = years;
    $("val-md-renewal").textContent = fmt(renewal, 0) + " %";
    const a = analyzeMedia(100, g / 100, r / 100, years, renewal / 100);
    $("out-md-pv").textContent = fmt(a.pvCycle, 0);
    $("out-md-nominal").textContent = fmt(a.nominal, 0);
    $("out-md-share").textContent = fmt(a.shareRenewal * 100, 0) + " %";
    $("out-md-flat").textContent = fmt(a.flatEquivalent, 0) + " / año";
    $("out-md-last").textContent = fmt(a.lastYear, 0);
  }
  ids.forEach((id) => $(id).addEventListener("input", render));
  render();
}
