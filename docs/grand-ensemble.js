"use strict";
/* Gran ensamble Elo+ranking+saque/resto (ola 22). Datos REALES:
   parámetros heredados de las olas 20/21, pesos del simplex
   elegidos en validación 2018-2021, test 2022-2026 intacto.
   Tabla idéntica a crossover/grand_ensemble.py y
   docs/data/grand_ensemble.json. */
const GE_ROWS=[
  {method:"Elo final solo (ola 18)",weights:[1,0,0],valBrier:0.216,valLogLoss:0.61934,testBrier:0.21555,testLogLoss:0.6188,testAccuracy:0.6481},
  {method:"Elo + ranking w=0,15 (ola 20)",weights:[0.85,0.15,0],valBrier:0.21584,valLogLoss:0.61904,testBrier:0.21513,testLogLoss:0.61795,testAccuracy:0.6508},
  {method:"Elo + saque/resto w=0,45 (ola 21)",weights:[0.55,0,0.45],valBrier:0.21402,valLogLoss:0.61509,testBrier:0.21393,testLogLoss:0.61543,testAccuracy:0.6523},
  {method:"gran ensamble (validación)",weights:[0.5,0.05,0.45],valBrier:0.21402,valLogLoss:0.61513,testBrier:0.21385,testLogLoss:0.61532,testAccuracy:0.6522}
];
function analyzeGrandEnsemble(index=3){
  if(index<0||index>=GE_ROWS.length)throw new Error("método");
  const row=GE_ROWS[index],elo=GE_ROWS[0],grand=GE_ROWS[3];
  return {index,row,elo,rankEnsemble:GE_ROWS[1],
    srEnsemble:GE_ROWS[2],grand,weights:grand.weights,
    pCorrelationsTest:{eloRank:0.8054,eloSr:0.8364,rankSr:0.7019},
    missingServeStats:1424,
    testGainVsElo:elo.testBrier-grand.testBrier,
    testGainVsSr:GE_ROWS[2].testBrier-grand.testBrier,
    bestValidation:GE_ROWS.reduce((a,b)=>b.valBrier<a.valBrier?b:a),
    bestTest:GE_ROWS.reduce((a,b)=>b.testBrier<a.testBrier?b:a)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeGrandEnsemble,GE_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("ge-method").value);
    const a=analyzeGrandEnsemble(idx);
    $("val-ge-method").textContent=a.row.method;
    $("out-ge-val").textContent=fmt(a.row.valBrier,5)
      +" (log-loss "+fmt(a.row.valLogLoss,5)+")";
    $("out-ge-test").textContent=fmt(a.row.testBrier,5)
      +" (log-loss "+fmt(a.row.testLogLoss,5)+")";
    $("out-ge-gain").textContent="gran ensamble vs Elo solo: +"
      +fmt(a.testGainVsElo,5)+" Brier · vs Elo+saque/resto: +"
      +fmt(a.testGainVsSr,5)+" · acierto "
      +fmt(a.grand.testAccuracy*100)+" %";
    $("out-ge-weights").textContent="pesos validación: Elo "
      +fmt(a.weights[0],2)+" · ranking "+fmt(a.weights[1],2)
      +" · saque/resto "+fmt(a.weights[2],2)
      +" · corr(ranking, saque/resto)="
      +fmt(a.pCorrelationsTest.rankSr,2)+" en test";
  }
  $("ge-method").addEventListener("input",render); render();
}
