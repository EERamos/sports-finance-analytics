"use strict";
/* Factor K óptimo (ola 15). Datos REALES: replay walk-forward ATP
   Sackmann CC BY-NC-SA 4.0, caché repo hermano, corte 2026-05-25,
   31.860 partidos; tabla idéntica a crossover/k_factor.py y a
   docs/data/k_factor.json. K se elige en validación 2018-2021
   (n=8.465): óptimo K=24, Brier 0,21848; test 2022-2026
   (n=11.305) confirma 0,21855 vs 0,21927 de K=32. */
const KF_ROWS=[
  {k:8,valBrier:0.22224,valLogLoss:0.63385,valAccuracy:0.6308,testBrier:0.22087,testLogLoss:0.63107,testAccuracy:0.6349},
  {k:12,valBrier:0.22009,valLogLoss:0.62871,valAccuracy:0.6338,testBrier:0.21914,testLogLoss:0.62707,testAccuracy:0.6372},
  {k:16,valBrier:0.21907,valLogLoss:0.62625,valAccuracy:0.6383,testBrier:0.21852,testLogLoss:0.62569,testAccuracy:0.6385},
  {k:18,valBrier:0.21879,valLogLoss:0.62558,valAccuracy:0.6398,testBrier:0.21842,testLogLoss:0.62551,testAccuracy:0.6392},
  {k:20,valBrier:0.21861,valLogLoss:0.62516,valAccuracy:0.6406,testBrier:0.2184,testLogLoss:0.62554,testAccuracy:0.6405},
  {k:22,valBrier:0.21851,valLogLoss:0.62494,valAccuracy:0.6415,testBrier:0.21845,testLogLoss:0.62574,testAccuracy:0.6407},
  {k:24,valBrier:0.21848,valLogLoss:0.62488,valAccuracy:0.6425,testBrier:0.21855,testLogLoss:0.62606,testAccuracy:0.6414},
  {k:26,valBrier:0.2185,valLogLoss:0.62496,valAccuracy:0.6415,testBrier:0.21869,testLogLoss:0.62649,testAccuracy:0.6413},
  {k:28,valBrier:0.21856,valLogLoss:0.62516,valAccuracy:0.6409,testBrier:0.21886,testLogLoss:0.627,testAccuracy:0.6418},
  {k:32,valBrier:0.21879,valLogLoss:0.62583,valAccuracy:0.6412,testBrier:0.21927,testLogLoss:0.6282,testAccuracy:0.641},
  {k:40,valBrier:0.21958,valLogLoss:0.62802,valAccuracy:0.6429,testBrier:0.22029,testLogLoss:0.63118,testAccuracy:0.6413},
  {k:48,valBrier:0.22066,valLogLoss:0.63102,valAccuracy:0.6405,testBrier:0.22147,testLogLoss:0.63468,testAccuracy:0.642},
  {k:64,valBrier:0.22334,valLogLoss:0.63868,valAccuracy:0.635,testBrier:0.22413,testLogLoss:0.64282,testAccuracy:0.6447}
];
function analyzeKFactor(k=24){
  const row=KF_ROWS.find((r)=>r.k===k);
  if(!row)throw new Error("K fuera de la rejilla");
  const k32=KF_ROWS.find((r)=>r.k===32);
  const bestVal=KF_ROWS.reduce((a,b)=>b.valBrier<a.valBrier?b:a);
  const bestTest=KF_ROWS.reduce((a,b)=>b.testBrier<a.testBrier?b:a);
  return {k,row,k32,bestValidation:bestVal,bestTest,
    testGainVsK32:k32.testBrier-row.testBrier};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKFactor,KF_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("kf-k").value);
    const k=KF_ROWS[idx].k;
    $("val-kf-k").textContent="K = "+k;
    const a=analyzeKFactor(k);
    $("out-kf-val").textContent=fmt(a.row.valBrier,5)
      +" (log-loss "+fmt(a.row.valLogLoss,5)+")";
    $("out-kf-test").textContent=fmt(a.row.testBrier,5)
      +" (log-loss "+fmt(a.row.testLogLoss,5)+")";
    $("out-kf-acc").textContent=fmt(a.row.testAccuracy*100)
      +" % acierto del favorito (test)";
    $("out-kf-vs32").textContent=(a.testGainVsK32>=0?"+":"")
      +fmt(a.testGainVsK32,5)+" de Brier vs K=32";
    $("out-kf-best").textContent="validación K="
      +a.bestValidation.k+" · test K="+a.bestTest.k
      +" (el de test es ex post, no se elige así)";
  }
  $("kf-k").addEventListener("input",render); render();
}
