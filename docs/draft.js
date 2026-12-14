"use strict";
/* Draft como opción real.
   PARTE REAL: buckets históricos 1980–2015 (nflverse draft_picks, datos de
   Pro Football Reference vía nflverse, CC-BY 4.0; corte 2026-12-13).
   Estos valores son idénticos a docs/data/draft.json, generado por
   `python3 -m draft --export docs/data/draft.json`.
   PARTE ILUSTRATIVA: el simulador de opción usa supuestos del lector;
   ningún número suyo es un dato. Educación únicamente. */

const DRAFT_BUCKETS = [
  { lo: 1, hi: 1, n: 36, mean: 73.08, median: 64.5, dr: 45.56, pb: 0.6944, bust: 0.0278 },
  { lo: 2, hi: 5, n: 144, mean: 57.02, median: 52, dr: 42.37, pb: 0.5694, bust: 0.0694 },
  { lo: 6, hi: 10, n: 180, mean: 48.52, median: 44, dr: 36.48, pb: 0.4722, bust: 0.0833 },
  { lo: 11, hi: 20, n: 360, mean: 43.34, median: 40, dr: 33.24, pb: 0.3833, bust: 0.0889 },
  { lo: 21, hi: 32, n: 432, mean: 35.33, median: 31, dr: 26.87, pb: 0.294, bust: 0.1944 },
  { lo: 33, hi: 64, n: 1152, mean: 27.94, median: 22, dr: 20.13, pb: 0.1927, bust: 0.2969 },
  { lo: 65, hi: 100, n: 1296, mean: 18.44, median: 10, dr: 12.28, pb: 0.1119, bust: 0.4985 },
  { lo: 101, hi: 150, n: 1800, mean: 12.26, median: 5, dr: 7.92, pb: 0.0611, bust: 0.6189 },
  { lo: 151, hi: 200, n: 1800, mean: 8.17, median: 2, dr: 4.86, pb: 0.0456, bust: 0.7611 },
  { lo: 201, hi: 256, n: 1879, mean: 6.45, median: 1, dr: 3.6, pb: 0.0303, bust: 0.8084 },
];
const DRAFT_FIT = { a: 77.2212, b: -13.2226 }; // w_av ≈ a + b·ln(pick), OLS picks 1–256

function fittedWav(pick) { return DRAFT_FIT.a + DRAFT_FIT.b * Math.log(pick); }

/* Modelo ilustrativo: EV = p·payoff/(1+r)^t − cost (unidades del lector). */
function optionValue(pHit, payoff, cost, discountRate, years) {
  const pvPayoff = payoff / Math.pow(1 + discountRate, years);
  return { pvPayoff, ev: pHit * pvPayoff - cost,
           breakevenP: pvPayoff > 0 ? cost / pvPayoff : null };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { DRAFT_BUCKETS, DRAFT_FIT, fittedWav, optionValue };
}

if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x === null || !isFinite(x) ? "-"
    : x.toFixed(d).replace(".", ",");
  const pct = (x, d = 1) => fmt(x * 100, d) + " %";

  /* --- tabla real --- */
  $("draft-body").innerHTML = DRAFT_BUCKETS.map((b) =>
    `<tr><td>${b.lo === b.hi ? b.lo : b.lo + "–" + b.hi}</td><td>${b.n}</td>` +
    `<td>${fmt(b.mean)}</td><td>${fmt(b.median, b.median % 1 ? 1 : 0)}</td>` +
    `<td>${fmt(b.dr)}</td><td>${pct(b.pb, 0)}</td>` +
    `<td class="${b.bust >= 0.5 ? "neg" : ""}">${pct(b.bust, 0)}</td></tr>`).join("");

  /* --- curva real en canvas: media y mediana por bucket + ajuste log --- */
  function drawCurve() {
    const canvas = $("chart-draft");
    const ctx = canvas.getContext("2d");
    const W = canvas.width, H = canvas.height;
    const padL = 52, padR = 16, padT = 18, padB = 42;
    const xMax = Math.log(256), yMax = 85;
    const X = (pick) => padL + (Math.log(pick) / xMax) * (W - padL - padR);
    const Y = (v) => H - padB - (v / yMax) * (H - padT - padB);
    ctx.clearRect(0, 0, W, H);
    ctx.font = "11px 'IBM Plex Mono', monospace";
    for (let v = 0; v <= 80; v += 20) {
      ctx.strokeStyle = "#ddd5c2"; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(padL, Y(v)); ctx.lineTo(W - padR, Y(v)); ctx.stroke();
      ctx.fillStyle = "#5c5648"; ctx.textAlign = "right";
      ctx.fillText(String(v), padL - 8, Y(v) + 4);
    }
    [1, 5, 10, 32, 64, 100, 200, 256].forEach((p) => {
      ctx.fillStyle = "#5c5648"; ctx.textAlign = "center";
      ctx.fillText(String(p), X(p), H - padB + 18);
    });
    ctx.fillText("pick (escala logarítmica)", (padL + W - padR) / 2, H - 6);
    // ajuste log
    ctx.strokeStyle = "#171510"; ctx.lineWidth = 1.4; ctx.setLineDash([5, 4]);
    ctx.beginPath();
    for (let p = 1; p <= 256; p += 2) {
      const x = X(p), y = Y(Math.max(0, fittedWav(p)));
      p === 1 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
    }
    ctx.stroke(); ctx.setLineDash([]);
    // series por bucket (centro geométrico)
    const series = [
      { key: "mean", color: "#1d3fae", label: "media w_av" },
      { key: "median", color: "#a33327", label: "mediana w_av" },
      { key: "dr", color: "#5c5648", label: "media con el equipo que drafteó" },
    ];
    series.forEach((s, si) => {
      ctx.strokeStyle = s.color; ctx.lineWidth = 2;
      ctx.beginPath();
      DRAFT_BUCKETS.forEach((b, i) => {
        const c = Math.sqrt(b.lo * b.hi);
        i === 0 ? ctx.moveTo(X(c), Y(b[s.key])) : ctx.lineTo(X(c), Y(b[s.key]));
      });
      ctx.stroke();
      ctx.fillStyle = s.color;
      DRAFT_BUCKETS.forEach((b) => {
        const c = Math.sqrt(b.lo * b.hi);
        ctx.beginPath(); ctx.arc(X(c), Y(b[s.key]), 3.2, 0, 7); ctx.fill();
      });
      ctx.textAlign = "left";
      ctx.fillText(s.label, padL + 10, padT + 14 + si * 16);
    });
    ctx.fillStyle = "#171510"; ctx.textAlign = "left";
    ctx.fillText("ajuste 77,2 − 13,2·ln(pick)", padL + 10, padT + 14 + 3 * 16);
  }
  drawCurve();

  /* --- simulador ilustrativo de opción --- */
  const ids = ["opt-p", "opt-payoff", "opt-cost", "opt-rate", "opt-years"];
  function renderOption() {
    const [p, payoff, cost, rate, years] = ids.map((id) => Number($(id).value));
    $("val-opt-p").textContent = p + " %";
    $("val-opt-payoff").textContent = "$" + payoff + " M";
    $("val-opt-cost").textContent = "$" + cost + " M";
    $("val-opt-rate").textContent = fmt(rate) + " %";
    $("val-opt-years").textContent = years;
    const r = optionValue(p / 100, payoff, cost, rate / 100, years);
    $("out-opt-ev").textContent = (r.ev >= 0 ? "+$" : "−$") + fmt(Math.abs(r.ev)) + " M";
    $("out-opt-ev").className = r.ev < 0 ? "neg" : "";
    $("out-opt-pv").textContent = "$" + fmt(r.pvPayoff) + " M";
    $("out-opt-breakeven").textContent =
      r.breakevenP === null ? "-" : pct(r.breakevenP);
  }
  ids.forEach((id) => $(id).addEventListener("input", renderOption));
  renderOption();
}
