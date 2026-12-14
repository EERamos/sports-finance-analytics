"use strict";
/* Payroll-efficiency calculator, formulas only, on numbers the reader
   types in. No team data is bundled or implied; defaults are round
   illustrative values, not any real club. Education only. */

function payrollMetrics(payroll, wins, baselineWins, avgPayroll, avgWins) {
  const winsAboveBaseline = wins - baselineWins;
  return {
    winsAboveBaseline,
    // Cost per win above the baseline (e.g. a replacement-level team).
    costPerWinAbove: winsAboveBaseline > 0 ? payroll / winsAboveBaseline : null,
    winsPer10m: payroll > 0 ? wins / (payroll / 10) : null,  // payroll in $M
    payrollVsAvg: avgPayroll > 0 ? payroll / avgPayroll : null,
    winsVsAvg: wins - avgWins,
    // Wins expected if this payroll bought wins at the league-average rate
    // above the same baseline: baseline + (payroll/avgPayroll)*(avgWins-baseline).
    expectedWinsAtAvgRate: avgPayroll > 0
      ? baselineWins + (payroll / avgPayroll) * (avgWins - baselineWins)
      : null,
  };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { payrollMetrics };
}

if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x === null || !isFinite(x) ? "-"
    : x.toFixed(d).replace(".", ",");
  const ids = ["pay-payroll", "pay-wins", "pay-baseline", "pay-avg-payroll", "pay-avg-wins"];

  function render() {
    const [payroll, wins, baseline, avgPayroll, avgWins] =
      ids.map((id) => Number($(id).value));
    $("val-pay-payroll").textContent = "$" + payroll + " M";
    $("val-pay-wins").textContent = wins;
    $("val-pay-baseline").textContent = baseline;
    $("val-pay-avg-payroll").textContent = "$" + avgPayroll + " M";
    $("val-pay-avg-wins").textContent = avgWins;
    const m = payrollMetrics(payroll, wins, baseline, avgPayroll, avgWins);
    $("out-pay-cpw").textContent =
      m.costPerWinAbove === null ? "-" : "$" + fmt(m.costPerWinAbove) + " M";
    $("out-pay-w10").textContent = fmt(m.winsPer10m, 2);
    $("out-pay-expected").textContent = fmt(m.expectedWinsAtAvgRate, 0);
    const diff = m.expectedWinsAtAvgRate === null ? null
      : wins - m.expectedWinsAtAvgRate;
    $("out-pay-diff").textContent = diff === null ? "-"
      : (diff >= 0 ? "+" : "−") + fmt(Math.abs(diff), 0) + " victorias";
    $("out-pay-diff").className = diff !== null && diff < 0 ? "neg" : "";
    $("out-pay-vsavg").textContent =
      m.payrollVsAvg === null ? "-" : fmt(m.payrollVsAvg, 2) + "× la media";
  }
  ids.forEach((id) => $(id).addEventListener("input", render));
  render();
}
