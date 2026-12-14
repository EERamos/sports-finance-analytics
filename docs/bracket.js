"use strict";
/* Cuadro hipotético de 8 (ola 5). Ratings con nombre: REALES y citados, Elo propio K=32 del repo hermano sports-analytics sobre datos Jeff
   Sackmann / Tennis Abstract, CC BY-NC-SA 4.0, corte 2026-05-25 (pieza
   hermana EN CURSO, aún no publicada); mismos valores que
   docs/data/elo_volatility.json. Comodines A/B: ILUSTRATIVOS, sin nombre.
   Probabilidades EXACTAS por programación dinámica, idénticas a
   crossover/bracket.py. No es un cuadro real ni una predicción. */
const BRACKET_FIELD = [
  ["Jannik Sinner", 2249.6], ["Carlos Alcaraz", 2171.7],
  ["Alexander Zverev", 2004.0], ["Novak Djokovic", 1994.0],
  ["Arthur Fils", 1917.9], ["Jack Draper", 1870.0],
  ["Comodín A (ilustrativo)", 1820.0], ["Comodín B (ilustrativo)", 1780.0],
];
const SEED_ORDER = [0, 7, 3, 4, 1, 6, 2, 5];
function bracketWinProb(ra, rb) { return 1 / (1 + Math.pow(10, -(ra - rb) / 400)); }
function bracketField(topDelta, compression) {
  const mean = BRACKET_FIELD.reduce((s, f) => s + f[1], 0) / BRACKET_FIELD.length;
  const out = BRACKET_FIELD.map(([n, r]) => [n, mean + compression * (r - mean)]);
  out[0] = [out[0][0], out[0][1] + topDelta];
  return out;
}
function bracketProbabilities(field) {
  const ratings = field.map((f) => f[1]);
  let current = SEED_ORDER.map((i) => ({ [i]: 1 }));
  const rounds = [];
  while (current.length > 1) {
    const next = [];
    for (let k = 0; k < current.length; k += 2) {
      const dist = {};
      for (const [i, pi] of Object.entries(current[k]))
        for (const [j, pj] of Object.entries(current[k + 1])) {
          const w = pi * pj, p = bracketWinProb(ratings[i], ratings[j]);
          dist[i] = (dist[i] || 0) + w * p;
          dist[j] = (dist[j] || 0) + w * (1 - p);
        }
      next.push(dist);
    }
    rounds.push(next); current = next;
  }
  return field.map(([name, rating], i) => ({
    name, rating, seed: i + 1,
    semifinal: rounds[0].reduce((s, n) => s + (n[i] || 0), 0),
    final: rounds[1].reduce((s, n) => s + (n[i] || 0), 0),
    title: rounds[2].reduce((s, n) => s + (n[i] || 0), 0),
  }));
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { BRACKET_FIELD, bracketField, bracketProbabilities, bracketWinProb };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 0) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  function render() {
    const delta = Number($("br-delta").value);
    const comp = Number($("br-comp").value) / 100;
    $("val-br-delta").textContent = (delta >= 0 ? "+" : "−") + fmt(Math.abs(delta));
    $("val-br-comp").textContent = fmt(comp, 2) + "×";
    const rows = bracketProbabilities(bracketField(delta, comp));
    $("out-br-fav").textContent = fmt(rows[0].title * 100, 1) + " %";
    $("out-br-second").textContent = fmt(rows[1].title * 100, 1) + " %";
    $("out-br-rest").textContent = fmt((1 - rows[0].title - rows[1].title) * 100, 1) + " %";
    $("br-body").innerHTML = rows.map((r) =>
      `<tr><td>${r.seed}. ${r.name}</td><td>${fmt(r.rating)}</td>` +
      `<td>${fmt(r.semifinal * 100, 1)} %</td><td>${fmt(r.final * 100, 1)} %</td>` +
      `<td><span class="prob-bar" style="--w:${(r.title * 100).toFixed(1)}%"></span>` +
      `${fmt(r.title * 100, 1)} %</td></tr>`).join("");
  }
  ["br-delta", "br-comp"].forEach((id) => $(id).addEventListener("input", render));
  render();
}
