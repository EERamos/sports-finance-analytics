"use strict";
/* Multiplicador por margen de victoria del Elo (ola 17). Datos
   REALES: replay ATP Sackmann CC BY-NC-SA 4.0, caché repo
   hermano, corte 2026-05-25, 31.860 partidos, K=24 (ola 15) +
   decaimiento H=8 años (ola 16); tabla idéntica a
   crossover/elo_mov.py y docs/data/elo_mov.json. Multiplicador
   centrado m = 1 + alfa*(d - 1,80), d = margen de sets;
   alfa=0,4 elegido en validación 2018-2021 (0,21757), test
   2022-2026 confirma 0,21717 vs 0,21771 sin margen. */
const MOV_ROWS=[
  {alpha:0,valBrier:0.2181,valLogLoss:0.62406,testBrier:0.21771,testLogLoss:0.6238,testAccuracy:0.6419},
  {alpha:0.1,valBrier:0.21786,valLogLoss:0.6235,testBrier:0.21749,testLogLoss:0.6233,testAccuracy:0.6431},
  {alpha:0.2,valBrier:0.2177,valLogLoss:0.62309,testBrier:0.21732,testLogLoss:0.62293,testAccuracy:0.6432},
  {alpha:0.3,valBrier:0.2176,valLogLoss:0.62285,testBrier:0.21722,testLogLoss:0.6227,testAccuracy:0.6441},
  {alpha:0.4,valBrier:0.21757,valLogLoss:0.62276,testBrier:0.21717,testLogLoss:0.62261,testAccuracy:0.6456},
  {alpha:0.5,valBrier:0.21761,valLogLoss:0.62284,testBrier:0.21717,testLogLoss:0.62267,testAccuracy:0.6464},
  {alpha:0.6,valBrier:0.21771,valLogLoss:0.62309,testBrier:0.21724,testLogLoss:0.62287,testAccuracy:0.6468},
  {alpha:0.8,valBrier:0.21812,valLogLoss:0.6241,testBrier:0.21756,testLogLoss:0.62373,testAccuracy:0.6456}
];
function analyzeEloMov(alpha=0.4){
  const row=MOV_ROWS.find((r)=>r.alpha===alpha);
  if(!row)throw new Error("alfa fuera de la rejilla");
  const plain=MOV_ROWS[0];
  const bestVal=MOV_ROWS.reduce((a,b)=>b.valBrier<a.valBrier?b:a);
  const bestTest=MOV_ROWS.reduce((a,b)=>b.testBrier<a.testBrier?b:a);
  const multipliers={};
  [1,2,3].forEach((d)=>{multipliers[d]=1+alpha*(d-1.8);});
  return {alpha,row,plain,bestValidation:bestVal,bestTest,
    testGainVsPlain:plain.testBrier-row.testBrier,multipliers};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEloMov,MOV_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("mv-alpha").value);
    const alpha=MOV_ROWS[idx].alpha;
    $("val-mv-alpha").textContent="α = "+fmt(alpha,1)
      +(alpha===0?" (sin margen)":"");
    const a=analyzeEloMov(alpha);
    $("out-mv-val").textContent=fmt(a.row.valBrier,5)
      +" (log-loss "+fmt(a.row.valLogLoss,5)+")";
    $("out-mv-test").textContent=fmt(a.row.testBrier,5)
      +" (log-loss "+fmt(a.row.testLogLoss,5)+")";
    $("out-mv-gain").textContent=(a.testGainVsPlain>=0?"+":"")
      +fmt(a.testGainVsPlain,5)+" de Brier vs sin margen (test)";
    $("out-mv-mult").textContent="d=1 → "+fmt(a.multipliers[1],2)
      +" · d=2 → "+fmt(a.multipliers[2],2)
      +" · d=3 → "+fmt(a.multipliers[3],2);
    $("out-mv-acc").textContent=fmt(a.row.testAccuracy*100)
      +" % acierto del favorito (test) · óptimo validación α="
      +fmt(a.bestValidation.alpha,1);
  }
  $("mv-alpha").addEventListener("input",render); render();
}
