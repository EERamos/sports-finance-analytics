"use strict";
/* Capital humano del atleta (ola 8), VPN ILUSTRATIVO etiquetado.
   Ningún atleta ni salario real: supuestos del lector. Mismas fórmulas
   que crossover/human_capital.py. Educación, no consejo financiero. */
function analyzeHumanCapital(firstSalary = 2.0, growth = 0.08, years = 12,
                             hazard = 0.03, discount = 0.08,
                             postAnnual = 0.2, postYears = 20) {
  let pvCareer = 0, nominalExpected = 0, pvNoHazard = 0;
  let weightedT = 0, pvFirst5 = 0;
  for (let t = 0; t < years; t++) {
    const salary = firstSalary * (1 + growth) ** t;
    const survival = (1 - hazard) ** t;
    const pv = salary * survival / (1 + discount) ** t;
    pvCareer += pv;
    nominalExpected += salary * survival;
    pvNoHazard += salary / (1 + discount) ** t;
    weightedT += t * pv;
    if (t < 5) pvFirst5 += pv;
  }
  let pvPost = 0;
  for (let t = years; t < years + postYears; t++)
    pvPost += postAnnual / (1 + discount) ** t;
  return {
    pvCareer, pvPost, pvTotal: pvCareer + pvPost, nominalExpected,
    pvNoHazard, hazardCost: pvNoHazard - pvCareer,
    pSurviveCareer: (1 - hazard) ** years,
    shareFirst5: pvCareer ? pvFirst5 / pvCareer : 0,
    duration: pvCareer ? weightedT / pvCareer : 0,
    lastSalary: firstSalary * (1 + growth) ** (years - 1),
    sharePost: pvCareer + pvPost ? pvPost / (pvCareer + pvPost) : 0,
  };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { analyzeHumanCapital };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const ids = ["hc-salary", "hc-growth", "hc-years", "hc-hazard", "hc-discount"];
  function render() {
    const salary = Number($("hc-salary").value) / 10;
    const growth = Number($("hc-growth").value);
    const years = Number($("hc-years").value);
    const hazard = Number($("hc-hazard").value);
    const discount = Number($("hc-discount").value);
    $("val-hc-salary").textContent = "$" + fmt(salary, 1) + " M";
    $("val-hc-growth").textContent = fmt(growth, 0) + " %";
    $("val-hc-years").textContent = years;
    $("val-hc-hazard").textContent = fmt(hazard, 0) + " %";
    $("val-hc-discount").textContent = fmt(discount, 0) + " %";
    const a = analyzeHumanCapital(salary, growth / 100, years,
                                  hazard / 100, discount / 100);
    $("out-hc-pv").textContent = "$" + fmt(a.pvTotal, 1) + " M";
    $("out-hc-nominal").textContent = "$" + fmt(a.nominalExpected, 1) + " M";
    $("out-hc-hazard-cost").textContent = "$" + fmt(a.hazardCost, 1) + " M";
    $("out-hc-share5").textContent = fmt(a.shareFirst5 * 100, 0) + " %";
    $("out-hc-duration").textContent = fmt(a.duration, 1) + " años";
    $("out-hc-survive").textContent = fmt(a.pSurviveCareer * 100, 0) + " %";
  }
  ids.forEach((id) => $(id).addEventListener("input", render));
  render();
}
