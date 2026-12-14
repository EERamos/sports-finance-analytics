"use strict";
/* Patrocinio frontal de camiseta: CPM implicito
   (ola 41). ILUSTRATIVO etiquetado: fee supuesto $8 M
   supuestos, atencion supuesta 65 % supuesta, CPM de
   referencia supuesto $25 supuesto. Inverso del parche
   (ola 22). Identico a
   crossover/jersey_sponsorship_cpm.py. */
const JSC_FEE=8,JSC_ATTENTION=0.65,JSC_BENCH=25;
const JSC_LADDER=[200,400,600,800];
function jscImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const raw=JSC_FEE*1e6/(impressions*1e6/1000);
  return {impressions,rawCpm:raw,
    attentiveCpm:raw/JSC_ATTENTION,
    attentiveImpressions:impressions*JSC_ATTENTION};}
function analyzeJerseyCpm(impressions=400){
  const chosen=jscImplied(impressions);
  const requiredAttentive=JSC_FEE*1e6/(JSC_BENCH/1000)/1e6;
  return {chosen,benchmarkCpm:JSC_BENCH,
    requiredAttentive,
    requiredRaw:requiredAttentive/JSC_ATTENTION,
    shortfallPct:requiredAttentive/JSC_ATTENTION
      /impressions-1,
    ladder:JSC_LADDER.map(jscImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeJerseyCpm};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("jsc-impressions").value);
    const a=analyzeJerseyCpm(imp);
    $("val-jsc-impressions").textContent=
      "impresiones supuestas "+fmt(imp,0)
      +" M supuestas";
    $("out-jsc-main").textContent="CPM implicito "
      +"supuesto crudo $"+fmt(a.chosen.rawCpm)
      +" supuesto; por impresion supuesta atenta $"
      +fmt(a.chosen.attentiveCpm)+" supuesto "
      +"(referencia supuesta $"+fmt(a.benchmarkCpm)
      +" supuesto)";
    $("out-jsc-required").textContent="para justificar "
      +"el fee supuesto a la referencia supuesta: "
      +fmt(a.requiredAttentive,0)+" M de impresiones "
      +"supuestas atentas, "+fmt(a.requiredRaw,0)
      +" M crudas supuestas ("
      +(a.shortfallPct>=0?"+":"")
      +fmt(a.shortfallPct*100,1)+"% supuesto)";
    $("out-jsc-attentive").textContent="impresiones "
      +"supuestas atentas: "
      +fmt(a.chosen.attentiveImpressions,0)
      +" M supuestas de "+fmt(imp,0)+" M supuestas";
    $("out-jsc-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressions,0)+" M supuestas: CPM supuesto "
      +"atento $"+fmt(r.attentiveCpm)
      +" supuesto").join(" · ");
  }
  $("jsc-impressions").addEventListener("input",render);
  render();
}
