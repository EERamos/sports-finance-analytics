"use strict";
/* Decaimiento del rating por inactividad (ola 16). Datos REALES:
   replay ATP Sackmann CC BY-NC-SA 4.0, caché repo hermano, corte
   2026-05-25, 31.860 partidos, K=24 fijo (ola 15); tabla idéntica
   a crossover/rating_decay.py y docs/data/rating_decay.json.
   Vida media elegida en validación 2018-2021: H=8 años
   (0,21810); test 2022-2026 confirma 0,21771 vs 0,21855 sin
   decaer. H=1 castiga: test 0,22089. */
const RD_ROWS=[
  {halfLife:null,valBrier:0.21848,valLogLoss:0.62488,testBrier:0.21855,testLogLoss:0.62606,testAccuracy:0.6414},
  {halfLife:20,valBrier:0.21823,valLogLoss:0.6243,testBrier:0.21807,testLogLoss:0.62474,testAccuracy:0.641},
  {halfLife:15,valBrier:0.21818,valLogLoss:0.62419,testBrier:0.21796,testLogLoss:0.62444,testAccuracy:0.6411},
  {halfLife:10,valBrier:0.21811,valLogLoss:0.62407,testBrier:0.21779,testLogLoss:0.62401,testAccuracy:0.6425},
  {halfLife:8,valBrier:0.2181,valLogLoss:0.62406,testBrier:0.21771,testLogLoss:0.6238,testAccuracy:0.6419},
  {halfLife:6,valBrier:0.21811,valLogLoss:0.62417,testBrier:0.21764,testLogLoss:0.62363,testAccuracy:0.6426},
  {halfLife:5,valBrier:0.21817,valLogLoss:0.62435,testBrier:0.21763,testLogLoss:0.62362,testAccuracy:0.6426},
  {halfLife:4,valBrier:0.2183,valLogLoss:0.62474,testBrier:0.21768,testLogLoss:0.62376,testAccuracy:0.6428},
  {halfLife:3,valBrier:0.21861,valLogLoss:0.62561,testBrier:0.21787,testLogLoss:0.62427,testAccuracy:0.6426},
  {halfLife:2,valBrier:0.21947,valLogLoss:0.62785,testBrier:0.21849,testLogLoss:0.62588,testAccuracy:0.6445},
  {halfLife:1,valBrier:0.22249,valLogLoss:0.63515,testBrier:0.22089,testLogLoss:0.63173,testAccuracy:0.6418}
];
function analyzeRatingDecay(halfLife=8){
  const row=RD_ROWS.find((r)=>r.halfLife===halfLife);
  if(!row)throw new Error("vida media fuera de la rejilla");
  const noDecay=RD_ROWS[0];
  const bestVal=RD_ROWS.reduce((a,b)=>b.valBrier<a.valBrier?b:a);
  const bestTest=RD_ROWS.reduce((a,b)=>b.testBrier<a.testBrier?b:a);
  return {halfLife,row,noDecay,bestValidation:bestVal,bestTest,
    testGainVsNoDecay:noDecay.testBrier-row.testBrier};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeRatingDecay,RD_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("rd-hl").value);
    const hl=RD_ROWS[idx].halfLife;
    $("val-rd-hl").textContent=hl===null?"sin decaimiento"
      :"vida media "+hl+" años";
    const a=analyzeRatingDecay(hl);
    $("out-rd-val").textContent=fmt(a.row.valBrier,5)
      +" (log-loss "+fmt(a.row.valLogLoss,5)+")";
    $("out-rd-test").textContent=fmt(a.row.testBrier,5)
      +" (log-loss "+fmt(a.row.testLogLoss,5)+")";
    $("out-rd-gain").textContent=(a.testGainVsNoDecay>=0?"+":"")
      +fmt(a.testGainVsNoDecay,5)+" de Brier vs no decaer (test)";
    $("out-rd-acc").textContent=fmt(a.row.testAccuracy*100)
      +" % acierto del favorito (test)";
    $("out-rd-best").textContent="validación H="+a.bestValidation.halfLife
      +" años · test H="+a.bestTest.halfLife
      +" años (el de test es ex post, no se elige así)";
  }
  $("rd-hl").addEventListener("input",render); render();
}
