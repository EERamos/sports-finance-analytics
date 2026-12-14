"use strict";
/* Seguro del atleta, MODELO ILUSTRATIVO, ningún atleta real.
   Mismas fórmulas que crossover/insurance.py. Educación, no consejo. */
function careerRuinProb(p, n) { return 1 - Math.pow(1 - p, n); }
function utility(w, g) { return g === 1 ? Math.log(w) : Math.pow(w, 1 - g) / (1 - g); }
function certaintyEquivalent(outcomes, g) {
  if (g === 0) return outcomes.reduce((s, [p, w]) => s + p * w, 0);
  const eu = outcomes.reduce((s, [p, w]) => s + p * utility(w, g), 0);
  return g === 1 ? Math.exp(eu) : Math.pow((1 - g) * eu, 1 / (1 - g));
}
function analyzeInsurance(p, n, V, L, c, loading, gamma, W0) {
  const P = careerRuinProb(p, n), loss = L * V, ind = c * loss;
  const fair = P * ind, premium = (1 + loading) * fair, w = W0 + V;
  const ceUn = certaintyEquivalent([[1 - P, w], [P, w - loss]], gamma);
  const ceIn = certaintyEquivalent(
    [[1 - P, w - premium], [P, w - loss + ind - premium]], gamma);
  let lo = 0, hi = ind;
  for (let i = 0; i < 80; i++) {
    const mid = (lo + hi) / 2;
    const ce = certaintyEquivalent(
      [[1 - P, w - mid], [P, w - loss + ind - mid]], gamma);
    if (ce >= ceUn) lo = mid; else hi = mid;
  }
  return { P, expectedLoss: P * loss, fair, premium, ceUn, ceIn,
           ceGain: ceIn - ceUn, maxPremium: lo };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { careerRuinProb, analyzeInsurance };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const ids = ["ins-p", "ins-n", "ins-v", "ins-l", "ins-c", "ins-load", "ins-gamma", "ins-w"];
  function render() {
    const [p, n, V, L, c, load, gamma, W0] = ids.map((id) => Number($(id).value));
    $("val-ins-p").textContent = fmt(p) + " %";
    $("val-ins-n").textContent = n;
    $("val-ins-v").textContent = "$" + fmt(V, 0) + " M";
    $("val-ins-l").textContent = fmt(L, 0) + " %";
    $("val-ins-c").textContent = fmt(c, 0) + " %";
    $("val-ins-load").textContent = fmt(load, 0) + " %";
    $("val-ins-gamma").textContent = fmt(gamma);
    $("val-ins-w").textContent = "$" + fmt(W0, 0) + " M";
    const r = analyzeInsurance(p / 100, n, V, L / 100, c / 100, load / 100, gamma, W0);
    $("out-ins-ruin").textContent = fmt(r.P * 100) + " %";
    $("out-ins-fair").textContent = "$" + fmt(r.fair, 2) + " M";
    $("out-ins-premium").textContent = "$" + fmt(r.premium, 2) + " M";
    $("out-ins-exploss").textContent = "$" + fmt(r.expectedLoss, 2) + " M";
    $("out-ins-cegain").textContent = (r.ceGain >= 0 ? "+$" : "−$") + fmt(Math.abs(r.ceGain), 2) + " M";
    $("out-ins-cegain").parentElement.classList.toggle("ruin", r.ceGain < 0);
    $("out-ins-max").textContent = "$" + fmt(r.maxPremium, 2) + " M";
    $("ins-verdict").textContent = r.ceGain >= 0
      ? "Con estos supuestos, asegurar sube tu equivalente cierto aun pagando el recargo: estás comprando tranquilidad a un precio que tu aversión al riesgo justifica."
      : "Con estos supuestos, el recargo supera lo que tu aversión al riesgo paga por tranquilidad: el equivalente cierto baja al asegurar.";
  }
  ids.forEach((id) => $(id).addEventListener("input", render));
  render();
}
