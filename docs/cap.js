"use strict";
/* Salary cap e impuesto de lujo (ola 5): mecánica genérica ILUSTRATIVA.
   No reproduce el convenio de ninguna liga ni nómina real alguna; todos
   los números los pone el lector. Fórmulas idénticas a crossover/cap_tax.py. */
function luxuryTax(payroll, threshold, baseRate, bracketWidth, rateStep, repeater) {
  let excess = Math.max(0, payroll - threshold), tax = 0, k = 0;
  while (excess > 0) {
    const chunk = Math.min(excess, bracketWidth);
    tax += chunk * (baseRate + k * rateStep) * repeater;
    excess -= chunk; k += 1;
  }
  return tax;
}
function capAnalyze(payroll, cap, threshold, baseRate, bracketWidth, rateStep,
                    repeater, nextSalary) {
  const tax = luxuryTax(payroll, threshold, baseRate, bracketWidth, rateStep, repeater);
  const taxAfter = luxuryTax(payroll + nextSalary, threshold, baseRate,
                             bracketWidth, rateStep, repeater);
  return { overCap: payroll - cap, tax, totalCost: payroll + tax,
           nextTaxDelta: taxAfter - tax,
           nextTotalCost: nextSalary + taxAfter - tax,
           nextMultiplier: (nextSalary + taxAfter - tax) / nextSalary };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { luxuryTax, capAnalyze };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 0) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const money = (x) => "$" + fmt(x, x % 1 ? 1 : 0) + " M";
  function render() {
    const payroll = Number($("cap-payroll").value), cap = Number($("cap-cap").value);
    const threshold = Number($("cap-threshold").value);
    const base = Number($("cap-base").value) / 100;
    const repeater = Number($("cap-repeater").value) / 100;
    const next = Number($("cap-next").value);
    $("val-cap-payroll").textContent = money(payroll);
    $("val-cap-cap").textContent = money(cap);
    $("val-cap-threshold").textContent = money(threshold);
    $("val-cap-base").textContent = fmt(base, 2) + "×";
    $("val-cap-repeater").textContent = fmt(repeater, 2) + "×";
    $("val-cap-next").textContent = money(next);
    const r = capAnalyze(payroll, cap, threshold, base, 5, 0.5, repeater, next);
    $("out-cap-tax").textContent = money(r.tax);
    $("out-cap-total").textContent = money(r.totalCost);
    $("out-cap-next").textContent = money(r.nextTotalCost);
    $("out-cap-over").textContent = (r.overCap >= 0 ? "+" : "−") + money(Math.abs(r.overCap));
    $("out-cap-mult").textContent = fmt(r.nextMultiplier, 2) + "× su salario";
    $("out-cap-nexttax").textContent = money(r.nextTaxDelta);
    $("cap-body").innerHTML = [150, 160, 170, 180, 190, 200, 210].map((p) => {
      const t = luxuryTax(p, threshold, base, 5, 0.5, repeater);
      const cls = p === payroll ? ' class="row-current"' : "";
      return `<tr${cls}><td>${money(p)}</td><td>${money(t)}</td><td>${money(p + t)}</td></tr>`;
    }).join("");
  }
  ["cap-payroll", "cap-cap", "cap-threshold", "cap-base", "cap-repeater", "cap-next"]
    .forEach((id) => $(id).addEventListener("input", render));
  render();
}
