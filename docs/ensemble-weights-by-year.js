"use strict";
/* Estabilidad de pesos por año (ola 28). DATOS REALES:
   óptimo in-sample anual en rejilla 0,05, muestra común ATP.
   Idéntico a crossover/ensemble_weights_by_year.py. */
const EWY_ROWS=[{"brier_frozen": 0.21608, "brier_optimal": 0.21603, "gain_in_sample": 4.7e-05, "l1_distance": 0.1, "n": 2518, "weights": {"elo": 0.5, "rank": 0.1, "serve_return": 0.4}, "year": 2018}, {"brier_frozen": 0.21648, "brier_optimal": 0.21645, "gain_in_sample": 3.7e-05, "l1_distance": 0.1, "n": 2398, "weights": {"elo": 0.5, "rank": 0.0, "serve_return": 0.5}, "year": 2019}, {"brier_frozen": 0.20884, "brier_optimal": 0.20871, "gain_in_sample": 0.000132, "l1_distance": 0.2, "n": 1194, "weights": {"elo": 0.45, "rank": 0.0, "serve_return": 0.55}, "year": 2020}, {"brier_frozen": 0.2119, "brier_optimal": 0.2119, "gain_in_sample": 0.0, "l1_distance": 0.0, "n": 2335, "weights": {"elo": 0.5, "rank": 0.05, "serve_return": 0.45}, "year": 2021}, {"brier_frozen": 0.21076, "brier_optimal": 0.21068, "gain_in_sample": 7.9e-05, "l1_distance": 0.1, "n": 2515, "weights": {"elo": 0.55, "rank": 0.0, "serve_return": 0.45}, "year": 2022}, {"brier_frozen": 0.2154, "brier_optimal": 0.21537, "gain_in_sample": 3.3e-05, "l1_distance": 0.2, "n": 2463, "weights": {"elo": 0.4, "rank": 0.1, "serve_return": 0.5}, "year": 2023}, {"brier_frozen": 0.21236, "brier_optimal": 0.21214, "gain_in_sample": 0.00022, "l1_distance": 0.3, "n": 2662, "weights": {"elo": 0.6, "rank": 0.1, "serve_return": 0.3}, "year": 2024}, {"brier_frozen": 0.21652, "brier_optimal": 0.21627, "gain_in_sample": 0.000255, "l1_distance": 0.3, "n": 2428, "weights": {"elo": 0.45, "rank": 0.2, "serve_return": 0.35}, "year": 2025}, {"brier_frozen": 0.21502, "brier_optimal": 0.21393, "gain_in_sample": 0.00109, "l1_distance": 0.6, "n": 1219, "weights": {"elo": 0.45, "rank": 0.35, "serve_return": 0.2}, "year": 2026}];
const EWY_STABILITY={"elo": {"max": 0.6, "mean": 0.4889, "min": 0.4, "sd": 0.0567}, "rank": {"max": 0.35, "mean": 0.1, "min": 0.0, "sd": 0.108}, "serve_return": {"max": 0.55, "mean": 0.4111, "min": 0.2, "sd": 0.1048}};
function analyzeEnsembleWeightsByYear(index=8){
  if(!Number.isInteger(index)||index<0||index>=EWY_ROWS.length)
    throw new Error("año fuera de la tabla");
  return {index,row:EWY_ROWS[index],rows:EWY_ROWS,
    stability:EWY_STABILITY,
    totalN:EWY_ROWS.reduce((s,r)=>s+r.n,0)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleWeightsByYear,EWY_ROWS,
    EWY_STABILITY};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("ewy-year").value);
    const a=analyzeEnsembleWeightsByYear(idx),r=a.row,w=r.weights;
    $("val-ewy-year").textContent=r.year+(r.year===2026?
      " (parcial, corte 2026-05-25)":"");
    $("out-ewy-main").textContent="óptimo in-sample Elo "
      +fmt(w.elo)+" / ranking "+fmt(w.rank)+" / saque-resto "
      +fmt(w.serve_return)+" (n="+r.n.toLocaleString("es-MX")+")";
    $("out-ewy-brier").textContent="Brier óptimo "
      +fmt(r.brier_optimal,5)+" contra congelados "
      +fmt(r.brier_frozen,5)+": ganancia in-sample +"
      +fmt(r.gain_in_sample,6)+" (optimista por construcción)";
    const s=a.stability;
    $("out-ewy-stability").textContent="9 años: Elo "
      +fmt(s.elo.min)+"–"+fmt(s.elo.max)+" (SD "+fmt(s.elo.sd,3)
      +"), ranking "+fmt(s.rank.min)+"–"+fmt(s.rank.max)
      +" (SD "+fmt(s.rank.sd,3)+"), saque-resto "
      +fmt(s.serve_return.min)+"–"+fmt(s.serve_return.max)
      +" (SD "+fmt(s.serve_return.sd,3)+")";
    $("out-ewy-ladder").textContent=EWY_ROWS.map((x)=>
      x.year+": "+fmt(x.weights.elo)+"/"+fmt(x.weights.rank)
      +"/"+fmt(x.weights.serve_return)+" (+"+fmt(x.gain_in_sample,6)
      +")").join(" · ");
  }
  $("ewy-year").addEventListener("input",render);
  render();
}
