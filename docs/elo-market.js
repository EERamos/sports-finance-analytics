"use strict";
/* Elo contra el mercado (ola 8), educación sobre eficiencia.
   Sin cuotas reales: cuotas del lector. Mismas fórmulas que
   crossover/elo_market.py. Desacuerdo != ventaja. */
function eloMarketWinProb(diff) { return 1 / (1 + Math.pow(10, -diff / 400)); }
function analyzeEloMarket(eloDiff = 100, oddsA = 1.65, oddsB = 2.30) {
  const pModel = eloMarketWinProb(eloDiff);
  const ia = 1 / oddsA, ib = 1 / oddsB;
  const pMarket = ia / (ia + ib);
  const breakeven = ia;
  let wStar = null;
  if (pModel !== pMarket) {
    const w = (breakeven - pMarket) / (pModel - pMarket);
    if (w >= 0 && w <= 1) wStar = w;
  }
  const brier = (f, t) => t * (1 - f) ** 2 + (1 - t) * f ** 2;
  return {
    pModel, pMarket, breakeven, wStar,
    overround: ia + ib - 1,
    disagreementPp: (pModel - pMarket) * 100,
    roiIfModelTrue: pModel * oddsA - 1,
    roiIfMarketTrue: pMarket * oddsA - 1,
    brierModelIfModelTrue: brier(pModel, pModel),
    brierMarketIfModelTrue: brier(pMarket, pModel),
    brierModelIfMarketTrue: brier(pModel, pMarket),
    brierMarketIfMarketTrue: brier(pMarket, pMarket),
    kellyIfModelTrue: Math.max(0,
      ((oddsA - 1) * pModel - (1 - pModel)) / (oddsA - 1)),
  };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { analyzeEloMarket, eloMarketWinProb };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const pct = (x, d = 1) => fmt(x * 100, d) + " %";
  const signed = (x, d = 1) => (x >= 0 ? "+" : "−") + pct(Math.abs(x), d);
  const ids = ["em-diff", "em-odds-a", "em-odds-b"];
  function render() {
    const diff = Number($("em-diff").value);
    const oddsA = Number($("em-odds-a").value) / 100;
    const oddsB = Number($("em-odds-b").value) / 100;
    $("val-em-diff").textContent = (diff >= 0 ? "+" : "−") + fmt(Math.abs(diff), 0);
    $("val-em-odds-a").textContent = fmt(oddsA, 2);
    $("val-em-odds-b").textContent = fmt(oddsB, 2);
    const a = analyzeEloMarket(diff, oddsA, oddsB);
    $("out-em-model").textContent = pct(a.pModel);
    $("out-em-market").textContent = pct(a.pMarket);
    $("out-em-wstar").textContent = a.wStar === null
      ? "ni creyéndote al 100 %"
      : pct(a.wStar, 0) + " de peso a tu modelo";
    $("out-em-roi-model").textContent = signed(a.roiIfModelTrue);
    $("out-em-roi-market").textContent = signed(a.roiIfMarketTrue);
    $("out-em-brier").textContent =
      "si tú tienes razón, Brier tuyo " + fmt(a.brierModelIfModelTrue, 3) +
      " contra " + fmt(a.brierMarketIfModelTrue, 3) + " del mercado; " +
      "si el mercado tiene razón, " + fmt(a.brierModelIfMarketTrue, 3) +
      " contra " + fmt(a.brierMarketIfMarketTrue, 3) + ".";
  }
  ids.forEach((id) => $(id).addEventListener("input", render));
  render();
}
