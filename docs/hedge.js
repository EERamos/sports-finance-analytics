"use strict";
/* Seguro/cobertura para equipos (ola 6), MODELO ILUSTRATIVO, ningún
   equipo ni contrato real. Mismas fórmulas que crossover/team_hedge.py. */
function analyzeHedge(q, loss, hedge, hit, falseAlarm, loading, base) {
  const pTrig = q * hit + (1 - q) * falseAlarm;
  const premium = (1 + loading) * pTrig * hedge;
  const moments = (out) => {
    const mean = out.reduce((s, [p, x]) => s + p * x, 0);
    return [mean, Math.sqrt(out.reduce((s, [p, x]) => s + p * (x - mean) ** 2, 0))];
  };
  const [meanUn, sdUn] = moments([[q, base - loss], [1 - q, base]]);
  const [meanHe, sdHe] = moments([
    [q * hit, base - loss + hedge - premium],
    [q * (1 - hit), base - loss - premium],
    [(1 - q) * falseAlarm, base + hedge - premium],
    [(1 - q) * (1 - falseAlarm), base - premium],
  ]);
  const varTrig = pTrig * (1 - pTrig);
  const hStar = varTrig > 0 ? loss * (q * hit - q * pTrig) / varTrig : 0;
  return { pTrig, premium, fair: pTrig * hedge, meanUn, sdUn, meanHe, sdHe,
           cost: meanUn - meanHe, sdReduction: sdUn ? 1 - sdHe / sdUn : 0, hStar };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { analyzeHedge };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const ids = ["hg-q", "hg-loss", "hg-hedge", "hg-hit", "hg-false", "hg-load"];
  function render() {
    const [q, loss, hedge, hit, fa, load] = ids.map((id) => Number($(id).value));
    $("val-hg-q").textContent = fmt(q, 0) + " %";
    $("val-hg-loss").textContent = "$" + fmt(loss, 0) + " M";
    $("val-hg-hedge").textContent = "$" + fmt(hedge, 0) + " M";
    $("val-hg-hit").textContent = fmt(hit, 0) + " %";
    $("val-hg-false").textContent = fmt(fa, 0) + " %";
    $("val-hg-load").textContent = fmt(load, 0) + " %";
    const r = analyzeHedge(q / 100, loss, hedge, hit / 100, fa / 100, load / 100, 200);
    $("out-hg-sd").textContent = fmt(r.sdUn) + " → " + fmt(r.sdHe);
    $("out-hg-red").textContent = fmt(r.sdReduction * 100, 0) + " %";
    $("out-hg-premium").textContent = "$" + fmt(r.premium, 2) + " M";
    $("out-hg-cost").textContent = "$" + fmt(r.cost, 2) + " M";
    $("out-hg-hstar").textContent = "$" + fmt(r.hStar) + " M";
    $("out-hg-mean").textContent = "$" + fmt(r.meanUn, 0) + " → $" + fmt(r.meanHe, 0) + " M";
  }
  ids.forEach((id) => $(id).addEventListener("input", render));
  render();
}
