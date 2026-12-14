"use strict";
/* Kelly criterion simulator, same formulas and same seeded RNG
   (mulberry32) as kelly/kelly.py, so site and module agree.
   Education only: not betting or investment advice. */

function mulberry32(seed) {
  let state = seed >>> 0;
  return function () {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function impliedProbability(odds) { return 1 / odds; }
function edge(p, odds) { return p * odds - 1; }
function kellyRaw(p, odds) { const b = odds - 1; return (b * p - (1 - p)) / b; }
function kellyFraction(p, odds) { return Math.max(0, kellyRaw(p, odds)); }
function growthRate(f, p, odds) {
  if (f >= 1) return -Infinity;
  const b = odds - 1;
  return p * Math.log1p(b * f) + (1 - p) * Math.log1p(-f);
}

/* Proportional-staking Monte Carlo. Ruin = bankroll ever <= 10% of initial
   (proportional staking never hits exactly zero). */
function simulate(p, odds, fraction, bankroll, nBets, nPaths, seed) {
  const b = odds - 1;
  const winMult = 1 + b * fraction;
  const loseMult = 1 - fraction;
  const ruinLevel = 0.1 * bankroll;
  const rng = mulberry32(seed);
  const paths = [];
  const finals = [];
  let ruined = 0;
  const drawdowns = [];
  for (let i = 0; i < nPaths; i++) {
    let bal = bankroll, peak = bankroll, maxDd = 0, hitRuin = false;
    const path = [bal];
    for (let j = 0; j < nBets; j++) {
      bal *= rng() < p ? winMult : loseMult;
      if (bal > peak) peak = bal;
      const dd = 1 - bal / peak;
      if (dd > maxDd) maxDd = dd;
      if (bal <= ruinLevel) hitRuin = true;
      path.push(bal);
    }
    paths.push(path);
    finals.push(bal);
    drawdowns.push(maxDd);
    if (hitRuin) ruined++;
  }
  const sorted = [...finals].sort((a, b2) => a - b2);
  const ddSorted = [...drawdowns].sort((a, b2) => a - b2);
  const median = (arr) => arr.length % 2 ? arr[(arr.length - 1) / 2]
    : (arr[arr.length / 2 - 1] + arr[arr.length / 2]) / 2;
  return {
    paths, finals,
    medianFinal: median(sorted),
    p5Final: sorted[Math.floor(0.05 * sorted.length)],
    p95Final: sorted[Math.floor(0.95 * sorted.length)],
    probProfit: finals.filter((x) => x > bankroll).length / nPaths,
    ruinProbability: ruined / nPaths,
    medianMaxDrawdown: median(ddSorted),
  };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { mulberry32, impliedProbability, edge, kellyRaw,
                     kellyFraction, growthRate, simulate };
}

/* ------------------------------------------------------------ UI */
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const N_BETS = 250, N_PATHS = 240, SEED = 42;
  const fmtPct = (x, d = 1) => (x * 100).toFixed(d).replace(".", ",") + " %";
  const fmtMoney = (x) => "$" + Math.round(x).toLocaleString("es-MX");

  const inputs = { p: $("in-p"), odds: $("in-odds"),
                   bankroll: $("in-bankroll"), mult: $("in-mult") };

  function readState() {
    return {
      p: Number(inputs.p.value) / 100,
      odds: Number(inputs.odds.value),
      bankroll: Number(inputs.bankroll.value),
      mult: Number(inputs.mult.value),
    };
  }

  function drawPaths(canvas, sim, bankroll) {
    const ctx = canvas.getContext("2d");
    const W = canvas.width, H = canvas.height;
    const padL = 64, padR = 14, padT = 16, padB = 30;
    ctx.clearRect(0, 0, W, H);
    // log-scale y from 5% to max(p95, 2x) of initial
    const yMin = Math.log(0.05 * bankroll);
    const yMax = Math.log(Math.max(sim.p95Final, 2 * bankroll));
    const x = (j) => padL + (j / N_BETS) * (W - padL - padR);
    const y = (v) => padT + (1 - (Math.log(Math.max(v, 0.05 * bankroll)) - yMin) / (yMax - yMin)) * (H - padT - padB);

    ctx.font = "11px 'IBM Plex Mono', monospace";
    // gridlines at 0.1x, 0.5x, 1x, 2x, 5x, 10x initial
    for (const m of [0.1, 0.5, 1, 2, 5, 10, 20]) {
      const v = m * bankroll;
      if (Math.log(v) < yMin || Math.log(v) > yMax) continue;
      ctx.strokeStyle = m === 1 ? "#8a8271" : "#ddd5c2";
      ctx.lineWidth = m === 1 ? 1.4 : 1;
      ctx.beginPath(); ctx.moveTo(padL, y(v)); ctx.lineTo(W - padR, y(v)); ctx.stroke();
      ctx.fillStyle = "#5c5648";
      ctx.textAlign = "right";
      ctx.fillText(m + "×", padL - 8, y(v) + 4);
    }
    // ruin line label
    ctx.fillStyle = "#a33327"; ctx.textAlign = "left";
    ctx.fillText("ruina práctica (0,1×)", padL + 6, y(0.1 * bankroll) - 6);
    ctx.fillStyle = "#5c5648";
    ctx.fillText("0", padL, H - 10);
    ctx.textAlign = "right";
    ctx.fillText(N_BETS + " apuestas", W - padR, H - 10);

    // paths: ruined in red, rest cobalt, low alpha
    for (const path of sim.paths) {
      const ruinedPath = path.some((v) => v <= 0.1 * bankroll);
      ctx.strokeStyle = ruinedPath ? "rgba(163,51,39,0.35)" : "rgba(29,63,174,0.16)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      path.forEach((v, j) => (j === 0 ? ctx.moveTo(x(j), y(v)) : ctx.lineTo(x(j), y(v))));
      ctx.stroke();
    }
    // median path (pointwise median across paths)
    ctx.strokeStyle = "#14130f"; ctx.lineWidth = 2.2;
    ctx.beginPath();
    for (let j = 0; j <= N_BETS; j++) {
      const col = sim.paths.map((path) => path[j]).sort((a, b) => a - b);
      const med = col[Math.floor(col.length / 2)];
      if (j === 0) ctx.moveTo(x(j), y(med)); else ctx.lineTo(x(j), y(med));
    }
    ctx.stroke();
    ctx.fillStyle = "#14130f"; ctx.textAlign = "left";
    ctx.fillText("mediana", x(N_BETS) - 52, y(sim.medianFinal) - 8);
  }

  function drawGrowth(canvas, p, odds, fStar, fUsed) {
    const ctx = canvas.getContext("2d");
    const W = canvas.width, H = canvas.height;
    const padL = 52, padR = 14, padT = 16, padB = 30;
    ctx.clearRect(0, 0, W, H);
    // g(f) = -inf at f >= 1: keep the axis below 100 % of the bankroll
    const fMax = Math.min(0.99, Math.max(0.25, 2.2 * fStar));
    let gMax = 0.001;
    for (let i = 0; i <= 100; i++) gMax = Math.max(gMax, growthRate((i / 100) * fMax, p, odds));
    const gMin = Math.min(0, growthRate(fMax, p, odds));
    const x = (f) => padL + (f / fMax) * (W - padL - padR);
    const y = (g) => padT + (1 - (g - gMin) / (gMax - gMin)) * (H - padT - padB);
    ctx.font = "11px 'IBM Plex Mono', monospace";
    ctx.strokeStyle = "#8a8271"; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(padL, y(0)); ctx.lineTo(W - padR, y(0)); ctx.stroke();
    ctx.fillStyle = "#5c5648"; ctx.textAlign = "right";
    ctx.fillText("g=0", padL - 6, y(0) + 4);
    ctx.textAlign = "left";
    ctx.fillText("fracción apostada f →", padL, H - 10);
    // curve
    ctx.strokeStyle = "#1d3fae"; ctx.lineWidth = 2.4;
    ctx.beginPath();
    for (let i = 0; i <= 200; i++) {
      const f = (i / 200) * fMax;
      const g = growthRate(f, p, odds);
      if (i === 0) ctx.moveTo(x(f), y(g)); else ctx.lineTo(x(f), y(g));
    }
    ctx.stroke();
    // f* marker
    if (fStar > 0) {
      ctx.strokeStyle = "#14130f"; ctx.lineWidth = 1;
      ctx.setLineDash([4, 4]);
      ctx.beginPath(); ctx.moveTo(x(fStar), padT); ctx.lineTo(x(fStar), y(0)); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = "#14130f";
      ctx.fillText("f* = " + fmtPct(fStar), x(fStar) + 6, padT + 12);
    }
    // f used marker
    ctx.fillStyle = "#a33327";
    ctx.beginPath();
    ctx.arc(x(Math.min(fUsed, fMax)), y(growthRate(Math.min(fUsed, fMax), p, odds)), 5, 0, 2 * Math.PI);
    ctx.fill();
    ctx.fillText("tu f", x(Math.min(fUsed, fMax)) + 9, y(growthRate(Math.min(fUsed, fMax), p, odds)) + 4);
  }

  function render() {
    const { p, odds, bankroll, mult } = readState();
    const fStar = kellyFraction(p, odds);
    // no se puede arriesgar más que la banca: tope en 100 % (una pérdida = cero)
    const fUsed = Math.min(1, mult * fStar);
    const sim = simulate(p, odds, fUsed, bankroll, N_BETS, N_PATHS, SEED);
    const fmtG = (g) => Number.isFinite(g) ? g.toFixed(5).replace(".", ",") : "−∞";

    $("val-p").textContent = fmtPct(p, 0);
    $("val-odds").textContent = odds.toFixed(2).replace(".", ",");
    $("val-bankroll").textContent = fmtMoney(bankroll);
    $("val-mult").textContent = mult.toFixed(2).replace(".", ",") + "× Kelly";

    $("out-fstar").textContent = fmtPct(fStar);
    $("out-fused").textContent = fmtPct(fUsed);
    $("out-stake").textContent = fmtMoney(fUsed * bankroll);
    $("out-edge").textContent = (edge(p, odds) >= 0 ? "+" : "") + fmtPct(edge(p, odds));
    $("out-implied").textContent = fmtPct(impliedProbability(odds));
    $("out-growth").textContent = fmtG(growthRate(fUsed, p, odds));
    $("out-median").textContent = fmtMoney(sim.medianFinal);
    $("out-ruin").textContent = fmtPct(sim.ruinProbability);
    $("out-dd").textContent = fmtPct(sim.medianMaxDrawdown, 0);
    $("out-profit").textContent = fmtPct(sim.probProfit, 0);

    const warn = $("kelly-warning");
    if (edge(p, odds) <= 0) {
      warn.hidden = false;
      warn.textContent = "Sin ventaja: la probabilidad implícita de la cuota (" +
        fmtPct(impliedProbability(odds)) + ") es mayor o igual que tu p. " +
        "Kelly dice f* = 0, no apostar. Sube p o busca una cuota mayor para ver el mecanismo.";
    } else if (mult * fStar >= 1) {
      warn.hidden = false;
      warn.textContent = "Esa fracción pide arriesgar toda la banca o más; el simulador la topa " +
        "en 100 %. Con f = 100 % una sola pérdida te deja en cero: g(f) = −∞.";
    } else if (mult > 1) {
      warn.hidden = false;
      warn.textContent = "Estás por encima de Kelly completo: el crecimiento esperado g(f) ya baja " +
        "y la ruina sube rápido. A 2× Kelly, g ≈ 0 aunque exista ventaja.";
    } else {
      warn.hidden = true;
    }

    // estimation-error sensitivity: you sized for p, truth is lower
    const rows = [0, -0.01, -0.02, -0.03, -0.05].map((d) => {
      const pTrue = p + d;
      if (pTrue <= 0.01) return "";
      const g = growthRate(fUsed, pTrue, odds);
      return "<tr><td>" + fmtPct(pTrue, 0) + "</td><td>" +
        (edge(pTrue, odds) >= 0 ? "+" : "") + fmtPct(edge(pTrue, odds)) +
        "</td><td class=\"" + (g < 0 ? "neg" : "") + "\">" +
        fmtG(g) + "</td></tr>";
    }).join("");
    $("sens-body").innerHTML = rows;

    drawPaths($("chart-paths"), sim, bankroll);
    drawGrowth($("chart-growth"), p, odds, fStar, fUsed);
  }

  for (const el of Object.values(inputs)) el.addEventListener("input", render);
  for (const btn of document.querySelectorAll("[data-mult]")) {
    btn.addEventListener("click", () => {
      inputs.mult.value = btn.dataset.mult;
      render();
    });
  }
  render();
}
