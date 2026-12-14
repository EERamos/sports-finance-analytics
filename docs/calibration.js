"use strict";
/* Calibration of implied probabilities, SIMULATION with known ground truth.
   Same algorithm and seeded RNG (mulberry32) as calibration/calibration.py.
   No real odds are used anywhere on this page: the free historical-odds
   source restricts its data to private individuals and excludes AI-built
   products, so we simulate instead and label it as such.
   Education only, not betting advice. */

const BUCKET_EDGES = [0, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 1.01];
const MAX_IMPLIED = 0.99;

function mulberry32Cal(seed) {
  let state = seed >>> 0;
  return function () {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function trueProbabilities(d) {
  const logits = [0.30 + 0.90 * d, -0.90 - 0.30 * Math.abs(d), -0.90 * d];
  const exps = logits.map(Math.exp);
  const total = exps.reduce((a, b) => a + b, 0);
  return exps.map((e) => e / total);
}

function bookmakerImplied(p, alpha, margin) {
  const powered = p.map((x) => Math.pow(x, alpha));
  const total = powered.reduce((a, b) => a + b, 0);
  return powered.map((x) => Math.min(MAX_IMPLIED, (1 + margin) * x / total));
}

function bucketize(rows) {
  const buckets = [];
  for (let k = 0; k < BUCKET_EDGES.length - 1; k++) {
    const lo = BUCKET_EDGES[k], hi = BUCKET_EDGES[k + 1];
    const sel = rows.filter((r) => r[0] >= lo && r[0] < hi);
    if (!sel.length) continue;
    const n = sel.length;
    buckets.push({
      lo, hi: Math.min(hi, 1), n,
      meanPred: sel.reduce((a, r) => a + r[0], 0) / n,
      realized: sel.reduce((a, r) => a + r[2], 0) / n,
      roiFlat: sel.reduce((a, r) => a + r[2] * r[1] - 1, 0) / n,
      meanOdds: sel.reduce((a, r) => a + r[1], 0) / n,
    });
  }
  return buckets;
}

/* rows are [predicted, odds, happened]; fairRows use margin-removed probs. */
function simulateCalibration(nMatches, alpha, margin, seed) {
  const rng = mulberry32Cal(seed);
  const rawRows = [], fairRows = [];
  let overroundSum = 0, brierRaw = 0, brierFair = 0, roiSum = 0;
  for (let m = 0; m < nMatches; m++) {
    let d = -6;
    for (let i = 0; i < 12; i++) d += rng();  // Irwin-Hall approx N(0,1)
    const p = trueProbabilities(d);
    const implied = bookmakerImplied(p, alpha, margin);
    const total = implied.reduce((a, b) => a + b, 0);
    overroundSum += total - 1;
    const u = rng();
    const winner = u < p[0] ? 0 : (u < p[0] + p[1] ? 1 : 2);
    implied.forEach((q, i) => {
      const happened = i === winner ? 1 : 0;
      const odds = 1 / q, fair = q / total;
      rawRows.push([q, odds, happened]);
      fairRows.push([fair, odds, happened]);
      brierRaw += (q - happened) ** 2;
      brierFair += (fair - happened) ** 2;
      roiSum += happened * odds - 1;
    });
  }
  const nRows = rawRows.length;
  const aggregate = (rows, test) => {
    const sel = rows.filter(test);
    if (!sel.length) return null;
    return {
      n: sel.length,
      meanPred: sel.reduce((a, r) => a + r[0], 0) / sel.length,
      realized: sel.reduce((a, r) => a + r[2], 0) / sel.length,
      roiFlat: sel.reduce((a, r) => a + r[2] * r[1] - 1, 0) / sel.length,
    };
  };
  return {
    nMatches, nRows,
    meanOverround: overroundSum / nMatches,
    brierRaw: brierRaw / nRows, brierFair: brierFair / nRows,
    roiFlatAll: roiSum / nRows,
    bucketsRaw: bucketize(rawRows), bucketsFair: bucketize(fairRows),
    longshots: aggregate(fairRows, (r) => r[0] < 0.10),
    favourites: aggregate(fairRows, (r) => r[0] >= 0.60),
  };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { trueProbabilities, bookmakerImplied, simulateCalibration };
}

/* ------------------------------------------------------------ UI */
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmtPct = (x, d = 1) => (x * 100).toFixed(d).replace(".", ",") + " %";
  const fmtSigned = (x, d = 1) => (x >= 0 ? "+" : "−") + fmtPct(Math.abs(x), d);
  const state = { n: 20000 };

  function drawChart(canvas, result) {
    const ctx = canvas.getContext("2d");
    const W = canvas.width, H = canvas.height;
    const padL = 56, padR = 16, padT = 18, padB = 38;
    const x = (v) => padL + v * (W - padL - padR);
    const y = (v) => padT + (1 - v) * (H - padT - padB);
    ctx.clearRect(0, 0, W, H);
    ctx.font = "11px 'IBM Plex Mono', monospace";
    for (const g of [0, 0.25, 0.5, 0.75, 1]) {
      ctx.strokeStyle = "#ddd5c2"; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(x(g), y(0)); ctx.lineTo(x(g), y(1)); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(x(0), y(g)); ctx.lineTo(x(1), y(g)); ctx.stroke();
      ctx.fillStyle = "#5c5648"; ctx.textAlign = "center";
      ctx.fillText(Math.round(g * 100) + " %", x(g), H - 22);
      ctx.textAlign = "right";
      ctx.fillText(Math.round(g * 100) + " %", x(0) - 7, y(g) + 4);
    }
    // perfect-calibration diagonal
    ctx.strokeStyle = "#171510"; ctx.lineWidth = 1.6; ctx.setLineDash([5, 4]);
    ctx.beginPath(); ctx.moveTo(x(0), y(0)); ctx.lineTo(x(1), y(1)); ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = "#171510"; ctx.textAlign = "left";
    ctx.fillText("calibración perfecta", x(0.56), y(0.60));
    ctx.fillStyle = "#5c5648"; ctx.textAlign = "center";
    ctx.fillText("probabilidad predicha por la cuota →", (x(0) + x(1)) / 2, H - 6);
    ctx.save();
    ctx.translate(14, (y(0) + y(1)) / 2); ctx.rotate(-Math.PI / 2);
    ctx.fillText("frecuencia realizada →", 0, 0);
    ctx.restore();
    const series = [
      { buckets: result.bucketsRaw, color: "rgba(163,51,39,0.85)", label: "implícita cruda (con margen)" },
      { buckets: result.bucketsFair, color: "rgba(29,63,174,0.9)", label: "justa (margen quitado)" },
    ];
    series.forEach((s, si) => {
      ctx.strokeStyle = s.color; ctx.lineWidth = 2;
      ctx.beginPath();
      s.buckets.forEach((b, i) =>
        i === 0 ? ctx.moveTo(x(b.meanPred), y(b.realized))
                : ctx.lineTo(x(b.meanPred), y(b.realized)));
      ctx.stroke();
      for (const b of s.buckets) {
        ctx.fillStyle = s.color;
        ctx.beginPath();
        ctx.arc(x(b.meanPred), y(b.realized),
                Math.max(3, Math.min(9, Math.sqrt(b.n) / 9)), 0, 2 * Math.PI);
        ctx.fill();
      }
      ctx.fillStyle = s.color; ctx.textAlign = "left";
      ctx.fillText("● " + s.label, x(0.03), y(0.97) + si * 16);
    });
    ctx.fillStyle = "#a33327";
    ctx.fillText("bajo la diagonal: la cuota promete más de lo que ocurre",
                 x(0.03), y(0.80));
  }

  function render() {
    const alpha = Number($("cal-alpha").value);
    const margin = Number($("cal-margin").value) / 100;
    const r = simulateCalibration(state.n, alpha, margin, 42);
    $("val-cal-alpha").textContent = alpha.toFixed(2).replace(".", ",");
    $("val-cal-margin").textContent = fmtPct(margin, 0);
    $("val-cal-n").textContent = state.n.toLocaleString("es-MX");

    $("out-cal-overround").textContent = fmtPct(r.meanOverround);
    $("out-cal-brier").textContent =
      r.brierFair.toFixed(4).replace(".", ",");
    $("out-cal-roi").textContent = fmtSigned(r.roiFlatAll);
    if (r.longshots) {
      $("out-cal-longshot").textContent =
        fmtPct(r.longshots.meanPred) + " → " + fmtPct(r.longshots.realized);
      $("out-cal-longshot-roi").textContent = fmtSigned(r.longshots.roiFlat, 0);
    }
    if (r.favourites) {
      $("out-cal-fav").textContent =
        fmtPct(r.favourites.meanPred) + " → " + fmtPct(r.favourites.realized);
      $("out-cal-fav-roi").textContent = fmtSigned(r.favourites.roiFlat, 0);
    }
    $("cal-body").innerHTML = r.bucketsFair.map((b) =>
      "<tr><td>" + fmtPct(b.lo, 0) + "–" + fmtPct(b.hi, 0) + "</td><td>" +
      b.n.toLocaleString("es-MX") + "</td><td>" + fmtPct(b.meanPred) +
      "</td><td>" + fmtPct(b.realized) + "</td><td class=\"" +
      (b.roiFlat < 0 ? "neg" : "") + "\">" + fmtSigned(b.roiFlat) +
      "</td></tr>").join("");
    drawChart($("chart-calibration"), r);
  }

  $("cal-alpha").addEventListener("input", render);
  $("cal-margin").addEventListener("input", render);
  for (const btn of document.querySelectorAll("[data-cal-n]")) {
    btn.addEventListener("click", () => { state.n = Number(btn.dataset.calN); render(); });
  }
  render();
}
