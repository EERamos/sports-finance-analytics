"use strict";
/* Ensamble Elo + saque/resto (ola 21). Datos REALES: apilado
   ola 18 + ratings de punto S/R de la caché ATP (Sackmann
   CC BY-NC-SA 4.0, corte 2026-05-25). k=0,4, beta=21,5 y
   w=0,45 elegidos en validación 2018-2021, confirmados en
   test 2022-2026. Tabla idéntica a crossover/serve_return.py
   y docs/data/serve_return.json. */
const SR_ROWS=[
  {method:"Elo final solo (ola 18)",valBrier:0.21594,valLogLoss:0.61919,testBrier:0.21559,testLogLoss:0.61887,testAccuracy:0.6479},
  {method:"saque/resto solo (k=0,4)",valBrier:0.21663,valLogLoss:0.62094,testBrier:0.21727,testLogLoss:0.62327,testAccuracy:0.6489},
  {method:"ensamble w=0,45 (validación)",valBrier:0.21395,valLogLoss:0.61494,testBrier:0.21395,testLogLoss:0.61546,testAccuracy:0.6522}
];
function analyzeServeReturn(index=2){
  if(index<0||index>=SR_ROWS.length)throw new Error("método");
  const row=SR_ROWS[index],elo=SR_ROWS[0],ens=SR_ROWS[2];
  return {index,row,elo,sr:SR_ROWS[1],ensemble:ens,k:0.4,
    beta:21.5,weight:0.45,pCorrelationTest:0.8364,
    missingServeStats:1424,
    testGain:elo.testBrier-ens.testBrier,
    bestValidation:SR_ROWS.reduce((a,b)=>b.valBrier<a.valBrier?b:a),
    bestTest:SR_ROWS.reduce((a,b)=>b.testBrier<a.testBrier?b:a)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeServeReturn,SR_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("sr-method").value);
    const a=analyzeServeReturn(idx);
    $("val-sr-method").textContent=a.row.method;
    $("out-sr-val").textContent=fmt(a.row.valBrier,5)
      +" (log-loss "+fmt(a.row.valLogLoss,5)+")";
    $("out-sr-test").textContent=fmt(a.row.testBrier,5)
      +" (log-loss "+fmt(a.row.testLogLoss,5)+")";
    $("out-sr-gain").textContent="ensamble vs Elo solo en test: +"
      +fmt(a.testGain,5)+" Brier · acierto "
      +fmt(a.ensemble.testAccuracy*100)+" % vs "
      +fmt(a.elo.testAccuracy*100)+" %";
    $("out-sr-corr").textContent="k="+fmt(a.k,1)
      +" · beta="+fmt(a.beta,1)+" · w="+fmt(a.weight,2)
      +" (validación) · corr(p_elo, p_saque/resto)="
      +fmt(a.pCorrelationTest,2)+" en test";
  }
  $("sr-method").addEventListener("input",render); render();
}
