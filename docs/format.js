"use strict";
/* Diseño de formatos de torneo (ola 8), simulador etiquetado.
   Mismo cuadro de la ola 5: 6 ratings Elo REALES citados (repo hermano,
   Sackmann CC BY-NC-SA 4.0, corte 2026-05-25, pieza en curso) + 2
   comodines ilustrativos. Monte Carlo mulberry32 semilla 42, idéntico a
   crossover/tournament_format.py. Ningún torneo real. */
const FORMAT_FIELD = [2249.6, 2171.7, 2004.0, 1994.0, 1917.9, 1870.0, 1820.0, 1780.0];
const FORMAT_SEED_ORDER = [0, 7, 3, 4, 1, 6, 2, 5];
const FORMAT_LABELS = {
  single: "Eliminatoria simple", best_of_3: "Eliminatoria Bo3",
  groups: "Grupos + semifinales", round_robin: "Liga (todos contra todos)",
};
function mulberry32Format(seed) {
  let state = seed >>> 0;
  return function () {
    state = (state + 0x6D2B79F5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1) >>> 0;
    t = (t ^ ((t + Math.imul(t ^ (t >>> 7), t | 61)) >>> 0)) >>> 0;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function formatWinProb(ra, rb) { return 1 / (1 + Math.pow(10, -(ra - rb) / 400)); }
function simulateFormats(compression = 1.0, n = 20000, seed = 42) {
  const mean = FORMAT_FIELD.reduce((s, r) => s + r, 0) / 8;
  const ratings = FORMAT_FIELD.map((r) => mean + compression * (r - mean));
  const play = (rng, a, b, bo3) => {
    let p = formatWinProb(ratings[a], ratings[b]);
    if (bo3) p = p * p * (3 - 2 * p);
    return rng() < p ? a : b;
  };
  const knockout = (rng, alive, bo3) => {
    while (alive.length > 1) {
      const next = [];
      for (let k = 0; k < alive.length; k += 2)
        next.push(play(rng, alive[k], alive[k + 1], bo3));
      alive = next;
    }
    return alive[0];
  };
  const league = (rng, members) => {
    const wins = {};
    members.forEach((i) => { wins[i] = 0; });
    for (let x = 0; x < members.length; x++)
      for (let y = x + 1; y < members.length; y++)
        wins[play(rng, members[x], members[y], false)] += 1;
    return members.slice().sort((a, b) =>
      (wins[b] - wins[a]) || (ratings[b] - ratings[a]));
  };
  const out = {};
  for (const fmt of ["single", "best_of_3", "groups", "round_robin"]) {
    const rng = mulberry32Format(seed);
    const titles = new Array(8).fill(0);
    for (let s = 0; s < n; s++) {
      let champ;
      if (fmt === "single") champ = knockout(rng, FORMAT_SEED_ORDER.slice(), false);
      else if (fmt === "best_of_3") champ = knockout(rng, FORMAT_SEED_ORDER.slice(), true);
      else if (fmt === "round_robin") champ = league(rng, [0, 1, 2, 3, 4, 5, 6, 7])[0];
      else {
        const ga = league(rng, [0, 3, 4, 7]);
        const gb = league(rng, [1, 2, 5, 6]);
        champ = knockout(rng, [ga[0], gb[1], gb[0], ga[1]], false);
      }
      titles[champ] += 1;
    }
    const probs = titles.map((t) => t / n);
    out[fmt] = {
      label: FORMAT_LABELS[fmt], titleProbs: probs,
      pBest: probs[0], pTop2: probs[0] + probs[1],
      pOutsideTop4: probs.slice(4).reduce((s, p) => s + p, 0),
      matches: { single: 7, best_of_3: null, groups: 15, round_robin: 28 }[fmt],
      effectiveContenders: 1 / probs.reduce((s, p) => s + p * p, 0),
    };
  }
  return out;
}
if (typeof module !== "undefined" && module.exports) {
  module.exports = { simulateFormats, FORMAT_FIELD };
}
if (typeof document !== "undefined") {
  const $ = (id) => document.getElementById(id);
  const fmt = (x, d = 1) => x.toLocaleString("es-MX",
    { minimumFractionDigits: d, maximumFractionDigits: d });
  function render() {
    const comp = Number($("tf-comp").value) / 100;
    $("val-tf-comp").textContent = fmt(comp, 2) + "×";
    const r = simulateFormats(comp);
    const matchesTxt = { single: "7", best_of_3: "≈16,3 esp.",
                         groups: "15", round_robin: "28" };
    $("tf-body").innerHTML = ["single", "best_of_3", "groups", "round_robin"]
      .map((k) => {
        const v = r[k];
        return "<tr><td>" + v.label + "</td><td>" + matchesTxt[k] +
          "</td><td>" + fmt(v.pBest * 100) + " %</td><td>" +
          fmt(v.pTop2 * 100) + " %</td><td>" +
          fmt(v.pOutsideTop4 * 100) + " %</td><td>" +
          fmt(v.effectiveContenders, 2) + "</td></tr>";
      }).join("");
    $("out-tf-best").textContent =
      "el mejor gana " + fmt(r.single.pBest * 100, 0) + " % en eliminatoria " +
      "simple y " + fmt(r.round_robin.pBest * 100, 0) + " % en liga: " +
      "el formato decide cuánto manda el mérito y cuánto el azar.";
  }
  $("tf-comp").addEventListener("input", render);
  render();
}
