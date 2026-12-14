"use strict";
/* Elo como precio. PARTE REAL: historia mensual y volatilidad derivadas del
   repo hermano sports-analytics (Elo propio K=32 sobre datos Jeff Sackmann /
   Tennis Abstract, CC BY-NC-SA 4.0, corte 2026-05-25; pieza hermana EN
   CURSO, aún no publicada). Agregados idénticos a docs/data/elo_volatility.json
   (python3 -m crossover --export-elo). PARTE MATEMÁTICA: p = 1/(1+10^(-d/400)).
   Educación únicamente. */
const ELO_VOLATILITY = [{"name": "Jannik Sinner", "months": 68, "first": "2019-04", "last": "2026-05", "current": 2249.6, "monthly_peak": 2271.7, "sd_monthly_change": 31.4, "max_abs_monthly_change": 99.2, "max_drawdown_monthly": 99.7, "below_peak": 22.1}, {"name": "Carlos Alcaraz", "months": 55, "first": "2020-02", "last": "2026-04", "current": 2171.7, "monthly_peak": 2219.6, "sd_monthly_change": 40.9, "max_abs_monthly_change": 106.7, "max_drawdown_monthly": 163.8, "below_peak": 47.9}, {"name": "Alexander Zverev", "months": 71, "first": "2019-01", "last": "2026-05", "current": 2004.0, "monthly_peak": 2066.6, "sd_monthly_change": 37.9, "max_abs_monthly_change": 95.5, "max_drawdown_monthly": 249.7, "below_peak": 62.6}, {"name": "Novak Djokovic", "months": 60, "first": "2019-01", "last": "2026-05", "current": 1994.0, "monthly_peak": 2203.4, "sd_monthly_change": 32.0, "max_abs_monthly_change": 86.9, "max_drawdown_monthly": 245.1, "below_peak": 209.4}, {"name": "Arthur Fils", "months": 30, "first": "2022-10", "last": "2026-05", "current": 1917.9, "monthly_peak": 1947.2, "sd_monthly_change": 42.2, "max_abs_monthly_change": 109.5, "max_drawdown_monthly": 84.4, "below_peak": 29.3}, {"name": "Jack Draper", "months": 36, "first": "2021-03", "last": "2026-04", "current": 1870.0, "monthly_peak": 1955.7, "sd_monthly_change": 33.3, "max_abs_monthly_change": 90.8, "max_drawdown_monthly": 85.7, "below_peak": 85.7}];
const ELO_SERIES = {"Jannik Sinner": [["2019-04", 1500.9], ["2019-05", 1496.2], ["2019-06", 1485.1], ["2019-07", 1486.2], ["2019-08", 1479.8], ["2019-09", 1468.3], ["2019-10", 1537.5], ["2019-11", 1598.2], ["2020-01", 1580.2], ["2020-02", 1583.0], ["2020-08", 1572.7], ["2020-09", 1671.9], ["2020-10", 1706.7], ["2020-11", 1774.3], ["2021-02", 1774.4], ["2021-03", 1816.9], ["2021-04", 1854.3], ["2021-05", 1832.7], ["2021-06", 1782.4], ["2021-07", 1754.6], ["2021-08", 1789.4], ["2021-09", 1824.5], ["2021-10", 1857.0], ["2021-11", 1853.6], ["2022-01", 1870.6], ["2022-02", 1864.1], ["2022-03", 1880.0], ["2022-04", 1897.9], ["2022-05", 1893.3], ["2022-06", 1907.8], ["2022-07", 1938.5], ["2022-08", 1914.0], ["2022-09", 1874.1], ["2022-10", 1845.7], ["2023-01", 1843.3], ["2023-02", 1889.7], ["2023-03", 1955.7], ["2023-04", 1960.7], ["2023-05", 1913.7], ["2023-06", 1880.3], ["2023-07", 1895.2], ["2023-08", 1914.0], ["2023-09", 1980.8], ["2023-10", 2013.3], ["2023-11", 2087.1], ["2024-01", 2136.8], ["2024-02", 2153.6], ["2024-03", 2167.4], ["2024-04", 2155.3], ["2024-05", 2145.2], ["2024-06", 2162.3], ["2024-07", 2146.3], ["2024-08", 2166.9], ["2024-09", 2153.5], ["2024-10", 2182.3], ["2024-11", 2211.8], ["2025-01", 2233.0], ["2025-05", 2213.9], ["2025-06", 2215.3], ["2025-08", 2199.6], ["2025-09", 2209.1], ["2025-10", 2211.9], ["2025-11", 2242.4], ["2026-01", 2223.8], ["2026-02", 2196.9], ["2026-03", 2230.9], ["2026-04", 2271.7], ["2026-05", 2249.6]], "Carlos Alcaraz": [["2020-02", 1505.4], ["2021-02", 1531.2], ["2021-03", 1512.4], ["2021-04", 1529.0], ["2021-05", 1564.8], ["2021-06", 1572.6], ["2021-07", 1629.4], ["2021-08", 1707.9], ["2021-10", 1745.0], ["2021-11", 1797.7], ["2022-01", 1795.2], ["2022-02", 1848.9], ["2022-03", 1955.6], ["2022-04", 1971.3], ["2022-05", 2034.1], ["2022-06", 2019.0], ["2022-07", 1990.8], ["2022-08", 2011.2], ["2022-09", 1988.1], ["2022-10", 1949.1], ["2023-02", 1957.4], ["2023-03", 2020.9], ["2023-04", 2075.8], ["2023-05", 2053.9], ["2023-06", 2077.0], ["2023-07", 2129.1], ["2023-08", 2096.5], ["2023-09", 2082.8], ["2023-10", 2032.6], ["2023-11", 2027.6], ["2024-01", 2018.1], ["2024-02", 1965.3], ["2024-03", 2023.9], ["2024-04", 2011.0], ["2024-05", 2071.9], ["2024-06", 2047.7], ["2024-07", 2097.4], ["2024-08", 2039.2], ["2024-09", 2100.0], ["2024-10", 2054.8], ["2024-11", 2017.4], ["2025-01", 2022.8], ["2025-02", 2027.1], ["2025-03", 2000.1], ["2025-04", 2029.9], ["2025-05", 2135.7], ["2025-06", 2147.9], ["2025-08", 2216.9], ["2025-09", 2205.2], ["2025-10", 2175.0], ["2025-11", 2179.9], ["2026-01", 2209.8], ["2026-02", 2219.6], ["2026-03", 2173.0], ["2026-04", 2171.7]], "Novak Djokovic": [["2019-01", 2077.6], ["2019-03", 2026.9], ["2019-04", 2010.1], ["2019-05", 2035.8], ["2019-07", 2075.7], ["2019-08", 2038.1], ["2019-09", 2053.5], ["2019-10", 2057.9], ["2019-11", 2036.5], ["2020-01", 2123.4], ["2020-02", 2140.4], ["2020-08", 2159.6], ["2020-09", 2164.3], ["2020-10", 2137.9], ["2020-11", 2100.5], ["2021-02", 2143.8], ["2021-04", 2092.7], ["2021-05", 2139.2], ["2021-06", 2159.6], ["2021-07", 2114.0], ["2021-08", 2119.5], ["2021-11", 2136.8], ["2021-12", 2141.4], ["2022-02", 2114.7], ["2022-04", 2068.7], ["2022-05", 2086.2], ["2022-06", 2116.5], ["2022-09", 2104.2], ["2022-10", 2119.2], ["2022-11", 2149.7], ["2023-01", 2188.1], ["2023-02", 2169.8], ["2023-04", 2110.2], ["2023-05", 2128.0], ["2023-07", 2131.6], ["2023-08", 2183.6], ["2023-09", 2185.8], ["2023-10", 2203.4], ["2023-11", 2185.0], ["2024-01", 2150.6], ["2024-03", 2120.0], ["2024-04", 2105.2], ["2024-05", 2064.5], ["2024-07", 2105.9], ["2024-08", 2079.7], ["2024-09", 2080.9], ["2024-10", 2088.8], ["2024-12", 2064.8], ["2025-01", 2073.1], ["2025-02", 2045.6], ["2025-03", 2016.0], ["2025-04", 1958.3], ["2025-05", 2004.5], ["2025-06", 2019.6], ["2025-08", 2034.3], ["2025-10", 2018.4], ["2025-11", 2036.6], ["2026-01", 2065.0], ["2026-03", 2046.3], ["2026-05", 1994.0]]};
function eloWinProb(ra, rb) { return 1 / (1 + Math.pow(10, -(ra - rb) / 400)); }
function eloUpdate(rating, expected, score, k) { return rating + k * (score - expected); }
if (typeof module !== "undefined" && module.exports) {
  module.exports = { ELO_VOLATILITY, ELO_SERIES, eloWinProb, eloUpdate };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 0) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const COLORS = { "Jannik Sinner": "#1d3fae", "Carlos Alcaraz": "#a33327",
                   "Novak Djokovic": "#454034" };
  function draw() {
    const cv = $("chart-elo"); if (!cv) return;
    const ctx = cv.getContext("2d"), W = cv.width, H = cv.height;
    const padL = 76, padR = 190, padT = 30, padB = 52;
    const all = Object.values(ELO_SERIES).flat();
    const dates = all.map((p) => p[0]).sort();
    const t0 = dates[0], t1 = dates[dates.length - 1];
    const toT = (s) => { const [y, m] = s.split("-").map(Number); return y * 12 + m; };
    const vals = all.map((p) => p[1]);
    const lo = Math.floor((Math.min(...vals) - 40) / 100) * 100;
    const hi = Math.ceil((Math.max(...vals) + 40) / 100) * 100;
    const x = (s) => padL + (toT(s) - toT(t0)) / (toT(t1) - toT(t0)) * (W - padL - padR);
    const y = (v) => H - padB - (v - lo) / (hi - lo) * (H - padT - padB);
    ctx.clearRect(0, 0, W, H);
    ctx.font = "21px 'IBM Plex Mono', monospace";
    for (let v = lo; v <= hi; v += 200) {
      ctx.strokeStyle = "#c9bfa6"; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(padL, y(v)); ctx.lineTo(W - padR, y(v)); ctx.stroke();
      ctx.fillStyle = "#6d6655"; ctx.textAlign = "right";
      ctx.fillText(fmt(v), padL - 10, y(v) + 7);
    }
    for (let yr = 2019; yr <= 2026; yr++) {
      ctx.fillStyle = "#6d6655"; ctx.textAlign = "center";
      ctx.fillText(String(yr), x(yr + "-01"), H - 16);
    }
    Object.entries(ELO_SERIES).forEach(([name, pts]) => {
      ctx.strokeStyle = COLORS[name]; ctx.lineWidth = 3.5; ctx.beginPath();
      pts.forEach(([d, v], i) => i ? ctx.lineTo(x(d), y(v)) : ctx.moveTo(x(d), y(v)));
      ctx.stroke();
      const last = pts[pts.length - 1];
      ctx.fillStyle = COLORS[name]; ctx.textAlign = "left";
      ctx.font = "700 22px 'IBM Plex Mono', monospace";
      ctx.fillText(name.split(" ")[1] + " " + fmt(last[1]), x(last[0]) + 12, y(last[1]) + 7);
      ctx.font = "21px 'IBM Plex Mono', monospace";
    });
  }
  function render() {
    const diff = Number($("elo-diff").value), k = Number($("elo-k").value);
    $("val-elo-diff").textContent = (diff >= 0 ? "+" : "−") + fmt(Math.abs(diff));
    $("val-elo-k").textContent = k;
    const p = eloWinProb(1500 + diff, 1500);
    $("out-elo-p").textContent = fmt(p * 100, 1) + " %";
    $("out-elo-win").textContent = "+" + fmt(eloUpdate(0, p, 1, k), 1);
    $("out-elo-loss").textContent = "−" + fmt(Math.abs(eloUpdate(0, p, 0, k)), 1);
    $("out-elo-odds").textContent = fmt(1 / p, 2);
  }
  $("elo-body").innerHTML = ELO_VOLATILITY.map((r) =>
    `<tr><td>${r.name}</td><td>${fmt(r.current)}</td><td>${fmt(r.sd_monthly_change, 1)}</td>` +
    `<td>${fmt(r.max_abs_monthly_change, 1)}</td><td>−${fmt(r.max_drawdown_monthly, 1)}</td>` +
    `<td>−${fmt(r.below_peak, 1)}</td><td>${r.months}</td></tr>`).join("");
  ["elo-diff", "elo-k"].forEach((id) => $(id).addEventListener("input", render));
  render(); draw();
}
