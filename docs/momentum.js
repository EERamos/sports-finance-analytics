"use strict";
/* Momentum vs reversión Elo (ola 7). REAL derivado: historia mensual Elo
   del repo hermano (Sackmann CC BY-NC-SA 4.0, corte 2026-05-25; pieza
   hermana en curso). Mismos valores que docs/data/elo_momentum.json,
   generados por crossover/elo_momentum.py. 6 jugadores ex post, ventanas
   solapadas: descriptivo, no señal operable. */
const MOM_WINDOWS = { "1": { n: 197, corr: -0.017, slope: -0.017, intercept: 8.324 },
                      "3": { n: 75, corr: -0.263, slope: -0.261, intercept: 27.905 } };
const MOM_BUCKETS = [
  { label: "Subió > +50 en 3 meses", n: 18, meanNext: -10.0 },
  { label: "Entre −50 y +50", n: 44, meanNext: 33.3 },
  { label: "Bajó < −50 en 3 meses", n: 13, meanNext: 49.3 },
];
function predictNext3m(past) {
  return MOM_WINDOWS["3"].intercept + MOM_WINDOWS["3"].slope * past;
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { MOM_WINDOWS, MOM_BUCKETS, predictNext3m };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  const signed = (x, d = 1) => (x >= 0 ? "+" : "−") + fmt(Math.abs(x), d);
  $("mo-body").innerHTML = MOM_BUCKETS.map((b) =>
    `<tr><td>${b.label}</td><td>${b.n}</td>` +
    `<td class="${b.meanNext < 0 ? "neg" : ""}">${signed(b.meanNext)}</td></tr>`
  ).join("");
  function render() {
    const past = Number($("mo-past").value);
    $("val-mo-past").textContent = signed(past, 0) + " pts";
    $("out-mo-pred").textContent = signed(predictNext3m(past)) + " pts";
    $("out-mo-corr1").textContent = fmt(MOM_WINDOWS["1"].corr, 2);
    $("out-mo-corr3").textContent = fmt(MOM_WINDOWS["3"].corr, 2);
  }
  $("mo-past").addEventListener("input", render);
  render();
}
