"use strict";
/* Ensamble Elo + ranking (ola 20). Datos REALES: apilado ola 18
   + ranking oficial (ATP Sackmann CC BY-NC-SA 4.0, corte
   2026-05-25). beta=0,50 y w=0,15 elegidos en validación
   2018-2021, confirmados en test 2022-2026. Tabla idéntica a
   crossover/elo_ensemble.py y docs/data/elo_ensemble.json. */
const ENS_ROWS=[
  {method:"Elo final solo (ola 18)",valBrier:0.216,valLogLoss:0.61934,testBrier:0.21555,testLogLoss:0.6188,testAccuracy:0.6481},
  {method:"ranking solo (beta=0,50)",valBrier:0.2231,valLogLoss:0.63547,testBrier:0.22222,testLogLoss:0.63437,testAccuracy:0.6351},
  {method:"ensamble w=0,15 (validación)",valBrier:0.21584,valLogLoss:0.61904,testBrier:0.21513,testLogLoss:0.61795,testAccuracy:0.6508}
];
function analyzeEloEnsemble(index=2){
  if(index<0||index>=ENS_ROWS.length)throw new Error("método");
  const row=ENS_ROWS[index],elo=ENS_ROWS[0],ens=ENS_ROWS[2];
  return {index,row,elo,ensemble:ens,beta:0.5,weight:0.15,
    pCorrelationTest:0.8054,testGain:elo.testBrier-ens.testBrier,
    bestValidation:ENS_ROWS.reduce((a,b)=>b.valBrier<a.valBrier?b:a),
    bestTest:ENS_ROWS.reduce((a,b)=>b.testBrier<a.testBrier?b:a)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEloEnsemble,ENS_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("ee-method").value);
    const a=analyzeEloEnsemble(idx);
    $("val-ee-method").textContent=a.row.method;
    $("out-ee-val").textContent=fmt(a.row.valBrier,5)
      +" (log-loss "+fmt(a.row.valLogLoss,5)+")";
    $("out-ee-test").textContent=fmt(a.row.testBrier,5)
      +" (log-loss "+fmt(a.row.testLogLoss,5)+")";
    $("out-ee-gain").textContent="ensamble vs Elo solo en test: +"
      +fmt(a.testGain,5)+" Brier · acierto "
      +fmt(a.ensemble.testAccuracy*100)+" % vs "
      +fmt(a.elo.testAccuracy*100)+" %";
    $("out-ee-corr").textContent="beta="+fmt(a.beta,2)
      +" · w="+fmt(a.weight,2)+" (validación) · corr(p_elo, p_rank)="
      +fmt(a.pCorrelationTest,2)+" en test";
  }
  $("ee-method").addEventListener("input",render); render();
}
