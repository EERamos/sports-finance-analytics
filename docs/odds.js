"use strict";
/* Implied probability & overround, same formulas as kelly/odds.py.
   Education only, not betting advice. */

function impliedProbabilities(odds) { return odds.map((o) => 1 / o); }
function overround(odds) {
  return impliedProbabilities(odds).reduce((a, b) => a + b, 0) - 1;
}
function bookmakerMargin(odds) {
  const ov = overround(odds);
  return ov / (1 + ov);
}
function fairProbabilities(odds) {
  const implied = impliedProbabilities(odds);
  const total = implied.reduce((a, b) => a + b, 0);
  return implied.map((p) => p / total);
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { impliedProbabilities, overround, bookmakerMargin,
                     fairProbabilities };
}

if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const labels = ["Local", "Empate", "Visitante"];
  const inputs = [$("odds-home"), $("odds-draw"), $("odds-away")];
  const outputs = [$("val-odds-home"), $("val-odds-draw"), $("val-odds-away")];
  const fmtPct = (x) => (x * 100).toFixed(1).replace(".", ",") + " %";

  function render() {
    const odds = inputs.map((el) => Number(el.value));
    odds.forEach((o, i) => { outputs[i].textContent = o.toFixed(2).replace(".", ","); });
    const implied = impliedProbabilities(odds);
    const fair = fairProbabilities(odds);
    $("out-overround").textContent = fmtPct(overround(odds));
    $("out-margin").textContent = fmtPct(bookmakerMargin(odds));
    $("odds-body").innerHTML = odds.map((o, i) =>
      "<tr><td>" + labels[i] + "</td><td>" + o.toFixed(2).replace(".", ",") +
      "</td><td>" + fmtPct(implied[i]) + "</td><td>" + fmtPct(fair[i]) +
      "</td></tr>").join("") +
      "<tr class=\"total\"><td>Suma</td><td></td><td>" +
      fmtPct(implied.reduce((a, b) => a + b, 0)) + "</td><td>100,0 %</td></tr>";
  }
  inputs.forEach((el) => el.addEventListener("input", render));
  render();
}
