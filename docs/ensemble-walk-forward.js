"use strict";
/* Re-pesar walk-forward (ola 29). DATOS REALES: ventana
   expansiva contra pesos congelados, muestra común ATP.
   Idéntico a crossover/ensemble_walk_forward.py. */
const EWF_ROWS=[{"brier_frozen": 0.21648, "brier_walk_forward": 0.2166, "gain_brier": -0.000115, "gain_log_loss": -0.00022, "n": 2398, "train_n": 2518, "weights": {"elo": 0.5, "rank": 0.1, "serve_return": 0.4}, "year": 2019}, {"brier_frozen": 0.20884, "brier_walk_forward": 0.20884, "gain_brier": 0.0, "gain_log_loss": 0.0, "n": 1194, "train_n": 4916, "weights": {"elo": 0.5, "rank": 0.05, "serve_return": 0.45}, "year": 2020}, {"brier_frozen": 0.2119, "brier_walk_forward": 0.21193, "gain_brier": -2.3e-05, "gain_log_loss": 6e-06, "n": 2335, "train_n": 6110, "weights": {"elo": 0.55, "rank": 0.0, "serve_return": 0.45}, "year": 2021}, {"brier_frozen": 0.21076, "brier_walk_forward": 0.21076, "gain_brier": 0.0, "gain_log_loss": 0.0, "n": 2515, "train_n": 8445, "weights": {"elo": 0.5, "rank": 0.05, "serve_return": 0.45}, "year": 2022}, {"brier_frozen": 0.2154, "brier_walk_forward": 0.21547, "gain_brier": -6.8e-05, "gain_log_loss": -8.1e-05, "n": 2463, "train_n": 10960, "weights": {"elo": 0.55, "rank": 0.0, "serve_return": 0.45}, "year": 2023}, {"brier_frozen": 0.21236, "brier_walk_forward": 0.21236, "gain_brier": 0.0, "gain_log_loss": 0.0, "n": 2662, "train_n": 13423, "weights": {"elo": 0.5, "rank": 0.05, "serve_return": 0.45}, "year": 2024}, {"brier_frozen": 0.21652, "brier_walk_forward": 0.21652, "gain_brier": 0.0, "gain_log_loss": 0.0, "n": 2428, "train_n": 16085, "weights": {"elo": 0.5, "rank": 0.05, "serve_return": 0.45}, "year": 2025}, {"brier_frozen": 0.21502, "brier_walk_forward": 0.21502, "gain_brier": 0.0, "gain_log_loss": 0.0, "n": 1219, "train_n": 18513, "weights": {"elo": 0.5, "rank": 0.05, "serve_return": 0.45}, "year": 2026}];
const EWF_POOLED={"brier_frozen": 0.213604, "brier_walk_forward": 0.213633, "gain_brier": -2.9e-05, "gain_log_loss": -4.1e-05, "log_loss_frozen": 0.614569, "log_loss_walk_forward": 0.614611, "n": 17214, "years": "2019-2026"};
const EWF_CLEAN={"brier_frozen": 0.213849, "brier_walk_forward": 0.213864, "gain_brier": -1.5e-05, "gain_log_loss": -1.8e-05, "log_loss_frozen": 0.615323, "log_loss_walk_forward": 0.615341, "n": 11287, "years": "2022-2026"};
function analyzeEnsembleWalkForward(index=0){
  if(!Number.isInteger(index)||index<0||index>=EWF_ROWS.length)
    throw new Error("año fuera de la tabla");
  return {index,row:EWF_ROWS[index],rows:EWF_ROWS,
    pooled:EWF_POOLED,pooledClean:EWF_CLEAN,
    wins:EWF_ROWS.filter((r)=>r.gain_brier>0).length,
    ties:EWF_ROWS.filter((r)=>r.gain_brier===0).length,
    losses:EWF_ROWS.filter((r)=>r.gain_brier<0).length};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEnsembleWalkForward,EWF_ROWS,
    EWF_POOLED,EWF_CLEAN};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=6)=>(x>0?"+":"")+fmt(x,d);
  function render(){
    const idx=Number($("ewf-year").value);
    const a=analyzeEnsembleWalkForward(idx),r=a.row,w=r.weights;
    $("val-ewf-year").textContent=r.year+(r.year===2026?
      " (parcial, corte 2026-05-25)":"");
    $("out-ewf-main").textContent="pesos entrenados con "
      +r.train_n.toLocaleString("es-MX")+" partidos previos: Elo "
      +fmt(w.elo)+" / ranking "+fmt(w.rank)+" / saque-resto "
      +fmt(w.serve_return)+" (n="+r.n.toLocaleString("es-MX")+")";
    $("out-ewf-brier").textContent="Brier walk-forward "
      +fmt(r.brier_walk_forward,5)+" contra congelados "
      +fmt(r.brier_frozen,5)+": ganancia "+signed(r.gain_brier)
      +" (log-loss "+signed(r.gain_log_loss)+")";
    const p=a.pooled,c=a.pooledClean;
    $("out-ewf-pooled").textContent="2019–2026 (n="
      +p.n.toLocaleString("es-MX")+"): ganancia Brier "
      +signed(p.gain_brier)+", log-loss "+signed(p.gain_log_loss)
      +"; tramo limpio 2022–2026 (n="
      +c.n.toLocaleString("es-MX")+"): "+signed(c.gain_brier)
      +". Años ganados/empatados/perdidos: "+a.wins+"/"+a.ties
      +"/"+a.losses;
    $("out-ewf-ladder").textContent=EWF_ROWS.map((x)=>
      x.year+": "+fmt(x.weights.elo)+"/"+fmt(x.weights.rank)
      +"/"+fmt(x.weights.serve_return)+" ("+signed(x.gain_brier)
      +")").join(" · ");
  }
  $("ewf-year").addEventListener("input",render);
  render();
}
