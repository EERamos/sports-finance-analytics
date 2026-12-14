"use strict";
/* Diversificación Elo (ola 6). Correlaciones REALES derivadas de la historia
   mensual Elo del repo hermano (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25;
   pieza hermana en curso): cambios entre meses consecutivos, pairwise con
   n=14-52 por pareja. Mismos valores que docs/data/elo_correlation.json,
   generados por crossover/elo_portfolio.py. El simulador simétrico de abajo
   es el modelo de libro (sigma, n, rho del lector). */
const ELO_PAIRS = [{"a": "Jannik Sinner", "b": "Carlos Alcaraz", "n": 42, "corr": -0.151, "first": "2021-03", "last": "2026-04"}, {"a": "Jannik Sinner", "b": "Alexander Zverev", "n": 52, "corr": -0.021, "first": "2019-05", "last": "2026-05"}, {"a": "Jannik Sinner", "b": "Novak Djokovic", "n": 29, "corr": -0.214, "first": "2019-05", "last": "2025-11"}, {"a": "Jannik Sinner", "b": "Arthur Fils", "n": 18, "corr": 0.023, "first": "2023-06", "last": "2026-05"}, {"a": "Jannik Sinner", "b": "Jack Draper", "n": 18, "corr": 0.264, "first": "2022-06", "last": "2026-04"}, {"a": "Carlos Alcaraz", "b": "Alexander Zverev", "n": 41, "corr": 0.183, "first": "2021-03", "last": "2026-04"}, {"a": "Carlos Alcaraz", "b": "Novak Djokovic", "n": 23, "corr": -0.019, "first": "2021-05", "last": "2025-11"}, {"a": "Carlos Alcaraz", "b": "Arthur Fils", "n": 21, "corr": 0.326, "first": "2023-06", "last": "2026-04"}, {"a": "Carlos Alcaraz", "b": "Jack Draper", "n": 22, "corr": -0.544, "first": "2022-06", "last": "2026-04"}, {"a": "Alexander Zverev", "b": "Novak Djokovic", "n": 33, "corr": 0.113, "first": "2019-04", "last": "2025-11"}, {"a": "Alexander Zverev", "b": "Arthur Fils", "n": 23, "corr": -0.128, "first": "2023-06", "last": "2026-05"}, {"a": "Alexander Zverev", "b": "Jack Draper", "n": 21, "corr": -0.148, "first": "2023-04", "last": "2026-04"}, {"a": "Novak Djokovic", "b": "Arthur Fils", "n": 14, "corr": 0.051, "first": "2023-08", "last": "2025-05"}, {"a": "Novak Djokovic", "b": "Jack Draper", "n": 16, "corr": -0.131, "first": "2022-06", "last": "2025-06"}, {"a": "Arthur Fils", "b": "Jack Draper", "n": 18, "corr": -0.187, "first": "2023-09", "last": "2026-04"}];
const ELO_PLAYERS = [{"name": "Jannik Sinner", "changes": 57, "sd_monthly_change": 32.4}, {"name": "Carlos Alcaraz", "changes": 46, "sd_monthly_change": 43.0}, {"name": "Alexander Zverev", "changes": 63, "sd_monthly_change": 37.4}, {"name": "Novak Djokovic", "changes": 37, "sd_monthly_change": 27.0}, {"name": "Arthur Fils", "changes": 23, "sd_monthly_change": 42.0}, {"name": "Jack Draper", "changes": 23, "sd_monthly_change": 36.2}];
function symmetricBasketSd(sigma, n, rho) {
  return sigma * Math.sqrt(Math.max(0, (1 + (n - 1) * rho) / n));
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { ELO_PAIRS, ELO_PLAYERS, symmetricBasketSd };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const short = (n) => n.split(" ").slice(-1)[0];
  $("pf-body").innerHTML = ELO_PAIRS.map((p) =>
    `<tr><td>${short(p.a)} – ${short(p.b)}</td>` +
    `<td class="${p.corr < 0 ? "neg" : ""}">${fmt(p.corr, 2)}</td>` +
    `<td>${p.n}</td><td>${p.first} → ${p.last}</td></tr>`).join("");
  function render() {
    const sigma = Number($("pf-sigma").value);
    const n = Number($("pf-n").value);
    const rho = Number($("pf-rho").value) / 100;
    $("val-pf-sigma").textContent = fmt(sigma, 0);
    $("val-pf-n").textContent = n;
    $("val-pf-rho").textContent = fmt(rho, 2);
    const basket = symmetricBasketSd(sigma, n, rho);
    $("out-pf-basket").textContent = fmt(basket);
    $("out-pf-ratio").textContent = fmt(basket / sigma, 2) + "×";
    $("out-pf-floor").textContent = fmt(sigma * Math.sqrt(Math.max(rho, 0)));
  }
  ["pf-sigma", "pf-n", "pf-rho"].forEach((id) =>
    $(id).addEventListener("input", render));
  render();
}
