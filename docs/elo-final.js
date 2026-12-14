"use strict";
/* Modelo Elo final apilado (ola 18). Datos REALES: replay ATP
   Sackmann CC BY-NC-SA 4.0, caché repo hermano, corte
   2026-05-25, 31.860 partidos. K=24 (ola 15) + decaimiento
   H=8 (ola 16) + margen alfa=0,4 (ola 17) + mezcla de
   superficie diff=(1-w)general+w superficie; w=0,4 elegido en
   validación 2018-2021 (0,21594), test 2022-2026 confirma
   0,21559 vs 0,21717 sin superficie. Sin localía: la caché no
   trae país del torneo (bloqueado, declarado). Tabla idéntica
   a crossover/elo_final.py y docs/data/elo_final.json. */
const FINAL_ROWS=[
  {w:0,valBrier:0.21757,valLogLoss:0.62276,testBrier:0.21717,testLogLoss:0.62261,testAccuracy:0.6456},
  {w:0.1,valBrier:0.21673,valLogLoss:0.62085,testBrier:0.21623,testLogLoss:0.62036,testAccuracy:0.6455},
  {w:0.2,valBrier:0.21622,valLogLoss:0.61973,testBrier:0.21575,testLogLoss:0.61922,testAccuracy:0.6495},
  {w:0.3,valBrier:0.21597,valLogLoss:0.61922,testBrier:0.21556,testLogLoss:0.61879,testAccuracy:0.649},
  {w:0.4,valBrier:0.21594,valLogLoss:0.61919,testBrier:0.21559,testLogLoss:0.61887,testAccuracy:0.6479},
  {w:0.5,valBrier:0.21609,valLogLoss:0.6196,testBrier:0.21581,testLogLoss:0.61936,testAccuracy:0.648},
  {w:0.6,valBrier:0.21641,valLogLoss:0.6204,testBrier:0.21619,testLogLoss:0.62023,testAccuracy:0.6455}
];
const FINAL_LADDER=[
  {label:"K=32 pelado",valBrier:0.21879,testBrier:0.21927,testAccuracy:0.641},
  {label:"K=24 (ola 15)",valBrier:0.21848,testBrier:0.21855,testAccuracy:0.6414},
  {label:"+ decaimiento H=8 (ola 16)",valBrier:0.2181,testBrier:0.21771,testAccuracy:0.6419},
  {label:"+ margen α=0,4 (ola 17)",valBrier:0.21757,testBrier:0.21717,testAccuracy:0.6456},
  {label:"+ superficie w=0,4 (ola 18)",valBrier:0.21594,testBrier:0.21559,testAccuracy:0.6479}
];
function analyzeEloFinal(w=0.4){
  const row=FINAL_ROWS.find((r)=>r.w===w);
  if(!row)throw new Error("w fuera de la rejilla");
  const noSurface=FINAL_ROWS[0];
  const bestVal=FINAL_ROWS.reduce((a,b)=>b.valBrier<a.valBrier?b:a);
  const bestTest=FINAL_ROWS.reduce((a,b)=>b.testBrier<a.testBrier?b:a);
  return {w,row,noSurface,bestValidation:bestVal,bestTest,
    testGainVsNoSurface:noSurface.testBrier-row.testBrier,
    ladder:FINAL_LADDER,
    ladderTotalGain:FINAL_LADDER[0].testBrier
      -FINAL_LADDER[FINAL_LADDER.length-1].testBrier};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEloFinal,FINAL_ROWS,FINAL_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("ef-w").value);
    const w=FINAL_ROWS[idx].w;
    $("val-ef-w").textContent="w = "+fmt(w,1)
      +(w===0?" (sin superficie)":"");
    const a=analyzeEloFinal(w);
    $("out-ef-val").textContent=fmt(a.row.valBrier,5)
      +" (log-loss "+fmt(a.row.valLogLoss,5)+")";
    $("out-ef-test").textContent=fmt(a.row.testBrier,5)
      +" (log-loss "+fmt(a.row.testLogLoss,5)+")";
    $("out-ef-gain").textContent=(a.testGainVsNoSurface>=0?"+":"")
      +fmt(a.testGainVsNoSurface,5)
      +" de Brier vs sin superficie (test)";
    $("out-ef-ladder").textContent=a.ladder.map((r)=>
      r.label+" "+fmt(r.testBrier,5)).join(" → ");
    $("out-ef-acc").textContent=fmt(a.row.testAccuracy*100)
      +" % acierto del favorito (test) · óptimo validación w="
      +fmt(a.bestValidation.w,1);
  }
  $("ef-w").addEventListener("input",render); render();
}
