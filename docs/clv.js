"use strict";
/* Closing line value (ola 5): definición + SIMULACIÓN etiquetada, sin
   cuotas reales (la fuente gratuita excluye productos con bots/IA, ola 2).
   CLV = p_cierre_justa * cuota_tomada - 1. Simulación con mulberry32
   (semilla 42, como el resto del sitio): si el cierre fuera la verdad,
   ¿qué tan seguido el ROI realizado sigue siendo negativo? Educación,
   no consejo de apuesta. Analítico idéntico a crossover/clv.py. */
function clvFairProb(oddsFor, oddsAgainst) {
  const a = 1 / oddsFor, b = 1 / oddsAgainst;
  return a / (a + b);
}
function clvValue(oddsTaken, closingFairProb) { return closingFairProb * oddsTaken - 1; }
function clvMulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function clvSimulate(oddsTaken, trueProb, nBets, nPaths = 4000, seed = 42) {
  const rng = clvMulberry32(seed);
  const rois = [];
  let neg = 0;
  for (let s = 0; s < nPaths; s++) {
    let wins = 0;
    for (let i = 0; i < nBets; i++) if (rng() < trueProb) wins += 1;
    const roi = (wins * (oddsTaken - 1) - (nBets - wins)) / nBets;
    rois.push(roi); if (roi < 0) neg += 1;
  }
  rois.sort((a, b) => a - b);
  return { pNegative: neg / nPaths, p10: rois[Math.floor(0.10 * nPaths)],
           median: rois[Math.floor(nPaths / 2)], p90: rois[Math.floor(0.90 * nPaths)],
           rois };
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { clvFairProb, clvValue, clvSimulate, mulberry32: clvMulberry32 };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 0) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const pct = (x, d = 1) => (x >= 0 ? "+" : "−") + fmt(Math.abs(x * 100), d) + " %";
  function draw(rois, ev) {
    const cv = $("chart-clv"); if (!cv) return;
    const ctx = cv.getContext("2d"), W = cv.width, H = cv.height;
    const padL = 70, padR = 30, padT = 26, padB = 52;
    const lo = Math.min(-0.05, rois[Math.floor(0.005 * rois.length)]);
    const hi = Math.max(0.10, rois[Math.floor(0.995 * rois.length)]);
    const bins = new Array(41).fill(0);
    rois.forEach((r) => {
      const k = Math.max(0, Math.min(40, Math.floor((r - lo) / (hi - lo) * 41)));
      bins[k] += 1;
    });
    const maxBin = Math.max(...bins);
    const x = (v) => padL + (v - lo) / (hi - lo) * (W - padL - padR);
    ctx.clearRect(0, 0, W, H);
    ctx.font = "21px 'IBM Plex Mono', monospace";
    bins.forEach((c, k) => {
      const v0 = lo + k / 41 * (hi - lo), v1 = lo + (k + 1) / 41 * (hi - lo);
      const h = c / maxBin * (H - padT - padB);
      ctx.fillStyle = (v0 + v1) / 2 < 0 ? "#a33327" : "#1d3fae";
      ctx.fillRect(x(v0) + 1, H - padB - h, x(v1) - x(v0) - 2, h);
    });
    ctx.strokeStyle = "#171510"; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x(0), padT); ctx.lineTo(x(0), H - padB); ctx.stroke();
    ctx.strokeStyle = "#454034"; ctx.setLineDash([6, 5]);
    ctx.beginPath(); ctx.moveTo(x(ev), padT); ctx.lineTo(x(ev), H - padB); ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = "#6d6655"; ctx.textAlign = "center";
    [lo, 0, ev, hi].forEach((v) => ctx.fillText(pct(v, 0), x(v), H - 16));
    ctx.textAlign = "left"; ctx.fillStyle = "#a33327";
    ctx.fillText("ROI realizado < 0", padL, padT - 6);
    ctx.fillStyle = "#454034"; ctx.textAlign = "right";
    ctx.fillText("CLV (esperado)", W - padR, padT - 6);
  }
  function render() {
    const taken = Number($("clv-taken").value);
    const closeFor = Number($("clv-close-for").value);
    const closeAgainst = Number($("clv-close-against").value);
    const n = Number($("clv-n").value);
    $("val-clv-taken").textContent = fmt(taken, 2);
    $("val-clv-close-for").textContent = fmt(closeFor, 2);
    $("val-clv-close-against").textContent = fmt(closeAgainst, 2);
    $("val-clv-n").textContent = fmt(n);
    const pFair = clvFairProb(closeFor, closeAgainst);
    const ev = clvValue(taken, pFair);
    const sim = clvSimulate(taken, pFair, n);
    $("out-clv-value").textContent = pct(ev);
    $("out-clv-pfair").textContent = fmt(pFair * 100, 1) + " %";
    $("out-clv-pneg").textContent = fmt(sim.pNegative * 100, 1) + " %";
    $("out-clv-p10").textContent = pct(sim.p10);
    $("out-clv-median").textContent = pct(sim.median);
    $("out-clv-p90").textContent = pct(sim.p90);
    draw(sim.rois, ev);
  }
  ["clv-taken", "clv-close-for", "clv-close-against", "clv-n"]
    .forEach((id) => $(id).addEventListener("input", render));
  render();
}
