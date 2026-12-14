"use strict";
/* Capa de calibración Elo (ola 19). Datos REALES: apilado ola 18
   (ATP Sackmann CC BY-NC-SA 4.0, corte 2026-05-25). Platt e
   isotónica ajustadas en validación 2018-2021, confirmadas en
   test 2022-2026: ninguna ayuda fuera de muestra. Tabla
   idéntica a crossover/elo_calibration.py y
   docs/data/elo_calibration.json. */
const CAL_ROWS=[
  {method:"cruda (ola 18)",valBrier:0.21594,valLogLoss:0.61919,valEce:0.00255,testBrier:0.21559,testLogLoss:0.61887,testEce:0.00557,testAccuracy:0.6479},
  {method:"Platt (validación)",valBrier:0.21593,valLogLoss:0.61914,valEce:0.00465,testBrier:0.21565,testLogLoss:0.61902,testEce:0.00927,testAccuracy:0.6479},
  {method:"isotónica (validación)",valBrier:0.21521,valLogLoss:0.61702,valEce:0,testBrier:0.21592,testLogLoss:0.62664,testEce:0.00783,testAccuracy:0.648}
];
function analyzeEloCalibration(index=0){
  if(index<0||index>=CAL_ROWS.length)throw new Error("método");
  const row=CAL_ROWS[index],raw=CAL_ROWS[0];
  return {index,row,raw,plattA:1.03221,isotonicBlocks:51,
    testBrierDelta:row.testBrier-raw.testBrier,
    testLogLossDelta:row.testLogLoss-raw.testLogLoss,
    bestValidation:CAL_ROWS.reduce((a,b)=>b.valBrier<a.valBrier?b:a),
    bestTest:CAL_ROWS.reduce((a,b)=>b.testBrier<a.testBrier?b:a)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEloCalibration,CAL_ROWS};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const idx=Number($("ec-method").value);
    const a=analyzeEloCalibration(idx);
    $("val-ec-method").textContent=a.row.method;
    $("out-ec-val").textContent=fmt(a.row.valBrier,5)
      +" (log-loss "+fmt(a.row.valLogLoss,5)+")";
    $("out-ec-test").textContent=fmt(a.row.testBrier,5)
      +" (log-loss "+fmt(a.row.testLogLoss,5)+")";
    $("out-ec-delta").textContent="Δ test vs cruda: Brier "
      +(a.testBrierDelta>=0?"+":"")+fmt(a.testBrierDelta,5)
      +" · log-loss "+(a.testLogLossDelta>=0?"+":"")
      +fmt(a.testLogLossDelta,5);
    $("out-ec-ece").textContent="ECE test "+fmt(a.row.testEce*100,2)
      +" pp · acierto "+fmt(a.row.testAccuracy*100)
      +" % · Platt a="+fmt(a.plattA,3)+" · isotónica "
      +a.isotonicBlocks+" bloques";
  }
  $("ec-method").addEventListener("input",render); render();
}
