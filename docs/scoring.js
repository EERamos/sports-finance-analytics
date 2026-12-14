"use strict";
/* Scoring de probabilidades: Brier y log score (matemática pura).
   Cifra real citada: validación Elo ATP del repo hermano sports-analytics
   (en curso, aún no publicado; Sackmann CC BY-NC-SA 4.0, corte 2026-05-25):
   Brier 0,2204, log-loss 0,631, n=3 649. Ver crossover/scoring.py. */
function brier(p, y) { return (p - y) * (p - y); }
function logLoss(p, y) {
  const c = Math.min(Math.max(p, 1e-15), 1 - 1e-15);
  return y ? -Math.log(c) : -Math.log(1 - c);
}
function expectedBrier(q, p) { return q * brier(p, 1) + (1 - q) * brier(p, 0); }
function expectedLogLoss(q, p) { return q * logLoss(p, 1) + (1 - q) * logLoss(p, 0); }
if (typeof module !== "undefined" && module.exports) {
  module.exports = { brier, logLoss, expectedBrier, expectedLogLoss };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 3) => x.toFixed(d).replace(".", ",");
  const pct = (x) => fmt(x * 100, 0) + " %";
  function draw(q, p) {
    const cv = $("chart-scoring"); if (!cv) return;
    const ctx = cv.getContext("2d"), W = cv.width, H = cv.height;
    const padL = 64, padR = 24, padT = 28, padB = 48;
    ctx.clearRect(0, 0, W, H);
    const x = (v) => padL + (v - 0.01) / 0.98 * (W - padL - padR);
    const ymax = Math.max(expectedLogLoss(q, 0.02), expectedLogLoss(q, 0.98)) * 1.05;
    const y = (v) => H - padB - v / ymax * (H - padT - padB);
    ctx.strokeStyle = "#c9bfa6"; ctx.fillStyle = "#6d6655";
    ctx.font = "22px 'IBM Plex Mono', monospace"; ctx.lineWidth = 1;
    [0.1, 0.3, 0.5, 0.7, 0.9].forEach((v) => {
      ctx.beginPath(); ctx.moveTo(x(v), padT); ctx.lineTo(x(v), H - padB); ctx.stroke();
      ctx.textAlign = "center"; ctx.fillText(pct(v), x(v), H - 14);
    });
    ctx.strokeStyle = "#171510"; ctx.lineWidth = 3; ctx.beginPath();
    for (let i = 0; i <= 200; i++) {
      const v = 0.01 + 0.98 * i / 200, yy = y(expectedLogLoss(q, v));
      i ? ctx.lineTo(x(v), yy) : ctx.moveTo(x(v), yy);
    }
    ctx.stroke();
    const mark = (v, color, label, dy) => {
      ctx.strokeStyle = color; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(x(v), padT); ctx.lineTo(x(v), H - padB); ctx.stroke();
      ctx.fillStyle = color; ctx.beginPath();
      ctx.arc(x(v), y(expectedLogLoss(q, v)), 7, 0, 7); ctx.fill();
      ctx.textAlign = "center"; ctx.fillText(label, x(v), padT + dy);
    };
    mark(q, "#1d3fae", "tu creencia", 0);
    if (Math.abs(p - q) > 0.005) mark(p, "#a33327", "declaras", 30);
    ctx.fillStyle = "#6d6655"; ctx.textAlign = "left";
    ctx.fillText("log loss esperado →", padL, padT - 6);
  }
  function render() {
    const q = Number($("sc-q").value) / 100, p = Number($("sc-p").value) / 100;
    $("val-sc-q").textContent = pct(q);
    $("val-sc-p").textContent = pct(p);
    $("out-sc-brier").textContent = fmt(expectedBrier(q, p), 4);
    $("out-sc-brier-best").textContent = fmt(expectedBrier(q, q), 4);
    $("out-sc-log").textContent = fmt(expectedLogLoss(q, p), 4);
    $("out-sc-log-best").textContent = fmt(expectedLogLoss(q, q), 4);
    $("out-sc-penalty").textContent =
      "+" + fmt((expectedLogLoss(q, p) / expectedLogLoss(q, q) - 1) * 100, 1) + " %";
    $("sc-body").innerHTML = [50, 60, 70, 80, 90, 95, 99].map((v) => {
      const s = v / 100;
      return `<tr${v === Math.round(p * 100) ? ' class="total"' : ""}><td>${v} %</td>` +
        `<td>${fmt(brier(s, 1))}</td><td>${fmt(brier(s, 0))}</td>` +
        `<td>${fmt(logLoss(s, 1))}</td><td>${fmt(logLoss(s, 0))}</td></tr>`;
    }).join("");
    draw(q, p);
  }
  ["sc-q", "sc-p"].forEach((id) => $(id).addEventListener("input", render));
  render();
}
