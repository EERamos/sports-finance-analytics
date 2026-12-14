"use strict";
/* Clausula de recompra / buyback (ola 37).
   ILUSTRATIVO etiquetado: traspaso, strike, escenarios
   y descuento supuestos. Identico a
   crossover/buyback_clause.py. */
const BBC_SCENARIOS=[["fracaso",8,0.40],["sólido",25,0.40],
  ["estrella",60,0.20]];
function bbcOption(strike,rate=0.08){
  const expected=BBC_SCENARIOS.reduce((s,[,v,p])=>
    s+p*Math.max(v-strike,0),0);
  return {expectedIntrinsic:expected,
    presentValue:expected/Math.pow(1+rate,2),
    exerciseProb:BBC_SCENARIOS.reduce((s,[,v,p])=>
      s+(v>strike?p:0),0)};}
function analyzeBuybackClause(strike=30){
  if(!(strike>0))throw new Error("strike supuesto > 0");
  const option=bbcOption(strike);
  const feeWith=20-3;
  return {strike,feeNoClause:20,feeCut:3,feeWithClause:feeWith,
    option,totalWithClause:feeWith+option.presentValue,
    gainVsNoClause:feeWith+option.presentValue-20,
    fairFeeCut:option.presentValue,
    breakevenStarProb:strike<60
      ?3*Math.pow(1.08,2)/(60-strike):Infinity,
    ladder:[25,30,35,40].map((s)=>{
      const r=bbcOption(s);
      return {strike:s,presentValue:r.presentValue,
        exerciseProb:r.exerciseProb};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeBuybackClause};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const strike=Number($("bbc-strike").value);
    const a=analyzeBuybackClause(strike);
    $("val-bbc-strike").textContent="strike supuesto $"
      +fmt(strike,0)+" M supuestos (traspaso supuesto "
      +"$20 M, recorte supuesto $3 M)";
    $("out-bbc-main").textContent="opcion supuesta: valor "
      +"esperado supuesto $"
      +fmt(a.option.expectedIntrinsic)+" M supuestos, PV "
      +"supuesto $"+fmt(a.option.presentValue)
      +" M supuestos, ejercicio supuesto "
      +fmt(a.option.exerciseProb*100,0)+" %";
    $("out-bbc-total").textContent="con clausula supuesta: "
      +"$"+fmt(a.feeWithClause,0)+" M supuestos hoy + opcion "
      +"supuesta = $"+fmt(a.totalWithClause)
      +" M supuestos contra $20 M supuestos sin clausula "
      +"(ganancia supuesta $"+fmt(a.gainVsNoClause)
      +" M supuestos)";
    $("out-bbc-breakeven").textContent="recorte justo "
      +"supuesto $"+fmt(a.fairFeeCut)+" M supuestos; "
      +"equilibrio supuesto: prob. estrella supuesta "
      +fmt(a.breakevenStarProb*100,1)+" %";
    $("out-bbc-ladder").textContent=a.ladder.map((r)=>
      "strike supuesto $"+fmt(r.strike,0)+" M: PV supuesto $"
      +fmt(r.presentValue)+" M supuestos").join(" · ");
  }
  $("bbc-strike").addEventListener("input",render);
  render();
}
