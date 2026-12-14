"use strict";
/* Subastas y pujas de draft (ola 7), SIMULADOR etiquetado, teoría de
   juegos de libro de texto; ningún jugador ni liga real. Mismas fórmulas
   y mismo RNG (mulberry32, semilla 42) que crossover/auction.py. */
function mulberry32Auction(seed) {
  let state = seed >>> 0;
  return function () {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function optimalBid(value, n) { return value * (n - 1) / n; }
function winProb(bid, n, vmax = 100) {
  if (bid <= 0) return 0;
  return Math.min(1, bid * n / ((n - 1) * vmax)) ** (n - 1);
}
function analyzePrivate(value, n, shadeFrac) {
  const bid = value * (1 - shadeFrac);
  const opt = optimalBid(value, n);
  return { bid, opt, pWin: winProb(bid, n),
           surplus: (value - bid) * winProb(bid, n),
           surplusOpt: (value - opt) * winProb(opt, n) };
}
function simulateWinnersCurse(n = 8, noise = 20, shade = 0,
                              trials = 20000, seed = 42) {
  const rng = mulberry32Auction(seed);
  let wins = 0, profit = 0;
  for (let i = 0; i < trials; i++) {
    const value = 100 * rng();
    const myBid = value + (2 * rng() - 1) * noise - shade;
    let rivalBest = -Infinity;
    for (let j = 0; j < n - 1; j++) {
      rivalBest = Math.max(rivalBest, value + (2 * rng() - 1) * noise);
    }
    if (myBid > rivalBest) { wins += 1; profit += value - myBid; }
  }
  return { pWin: wins / trials,
           meanProfitIfWin: wins ? profit / wins : 0,
           expectedProfit: profit / trials };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { optimalBid, winProb, analyzePrivate,
                     simulateWinnersCurse };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const ids = ["au-value", "au-n", "au-shade", "au-curse-shade"];
  function render() {
    const value = Number($("au-value").value);
    const n = Number($("au-n").value);
    const shade = Number($("au-shade").value);
    const curseShade = Number($("au-curse-shade").value);
    $("val-au-value").textContent = fmt(value, 0);
    $("val-au-n").textContent = n;
    $("val-au-shade").textContent = fmt(shade, 0) + " %";
    $("val-au-curse-shade").textContent = fmt(curseShade, 0);
    const r = analyzePrivate(value, n, shade / 100);
    $("out-au-bid").textContent = fmt(r.bid) + " (óptima " + fmt(r.opt) + ")";
    $("out-au-pwin").textContent = fmt(r.pWin * 100, 0) + " %";
    $("out-au-surplus").textContent =
      fmt(r.surplus, 2) + " (óptimo " + fmt(r.surplusOpt, 2) + ")";
    const c = simulateWinnersCurse(8, 20, curseShade);
    $("out-au-curse").textContent =
      fmt(c.meanProfitIfWin) + " si ganas · P(ganar) " +
      fmt(c.pWin * 100, 1) + " %";
  }
  ids.forEach((id) => $(id).addEventListener("input", render));
  render();
}
