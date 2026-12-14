"use strict";
/* EV del premio de un torneo (ola 6), SIMULADOR ETIQUETADO.
   Probabilidades exactas del cuadro de la ola 5 (bracket.js: Elo real
   citado + 2 comodines ilustrativos). Premios ILUSTRATIVOS del lector:
   ninguna bolsa ni torneo real. Mismas fórmulas que crossover/prize_ev.py. */
function prizeSplit(championShare) {
  const unit = (1 - championShare) / 6; /* finalista 2u, semi u, cuartos u/2 */
  return { champion: championShare, finalist: 2 * unit,
           semifinalist: unit, quarterfinalist: 0.5 * unit };
}
function prizeEV(rows, pool, championShare) {
  const s = prizeSplit(championShare);
  return rows.map((r) => {
    const outcomes = [
      [r.title, s.champion * pool],
      [r.final - r.title, s.finalist * pool],
      [r.semifinal - r.final, s.semifinalist * pool],
      [1 - r.semifinal, s.quarterfinalist * pool],
    ];
    const ev = outcomes.reduce((a, [p, x]) => a + p * x, 0);
    const sd = Math.sqrt(outcomes.reduce((a, [p, x]) => a + p * (x - ev) ** 2, 0));
    return { ...r, ev, sd };
  });
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { prizeSplit, prizeEV };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  function render() {
    const pool = Number($("pz-pool").value);
    const champ = Number($("pz-champ").value) / 100;
    const comp = Number($("pz-comp").value) / 100;
    $("val-pz-pool").textContent = fmt(pool, 0);
    $("val-pz-champ").textContent = fmt(champ * 100, 0) + " %";
    $("val-pz-comp").textContent = fmt(comp, 2) + "×";
    const rows = prizeEV(bracketProbabilities(bracketField(0, comp)), pool, champ);
    $("out-pz-fav").textContent = fmt(rows[0].ev);
    $("out-pz-second").textContent = fmt(rows[1].ev);
    $("out-pz-share").textContent = fmt(rows[0].ev / pool * 100) + " %";
    $("pz-body").innerHTML = rows.map((r) =>
      `<tr><td>${r.seed}. ${r.name}</td><td>${fmt(r.title * 100)} %</td>` +
      `<td>${fmt(r.ev)}</td><td>${fmt(r.sd)}</td>` +
      `<td>${fmt(r.ev / pool * 100)} %</td></tr>`).join("");
  }
  ["pz-pool", "pz-champ", "pz-comp"].forEach((id) =>
    $(id).addEventListener("input", render));
  render();
}
