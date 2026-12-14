"use strict";
/* Patrocinio de ropa de entrenamiento (ola 42).
   ILUSTRATIVO etiquetado: fee supuesto $1,8 M supuestos,
   solape supuesto 20 % supuesto, atencion supuesta
   50 % supuesta, referencia supuesta $25 supuesto.
   Identico a crossover/training_kit_sponsorship.py. */
const TKS_FEE=1.8,TKS_ATTENTION=0.5,TKS_OVERLAP=0.2;
const TKS_BENCH=25,TKS_LADDER=[75,150,225,300];
function tksImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const raw=TKS_FEE*1e6/(impressions*1e6/1000);
  const incremental=impressions*(1-TKS_OVERLAP);
  const attentive=incremental*TKS_ATTENTION;
  return {impressions,rawCpm:raw,
    incrementalMillions:incremental,
    attentiveMillions:attentive,
    incrementalAttentiveCpm:
      TKS_FEE*1e6/(attentive*1e6/1000)};}
function analyzeTrainingKit(impressions=150){
  const chosen=tksImplied(impressions);
  const requiredAttentive=
    TKS_FEE*1e6/(TKS_BENCH/1000)/1e6;
  const requiredRaw=requiredAttentive
    /((1-TKS_OVERLAP)*TKS_ATTENTION);
  return {chosen,benchmarkCpm:TKS_BENCH,
    valueAtBenchmark:chosen.attentiveMillions*1e6/1000
      *TKS_BENCH/1e6,
    requiredAttentive,requiredRaw,
    shortfallPct:requiredRaw/impressions-1,
    ladder:TKS_LADDER.map(tksImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeTrainingKit};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("tks-impressions").value);
    const a=analyzeTrainingKit(imp);
    $("val-tks-impressions").textContent=
      "impresiones supuestas "+fmt(imp,0)+" M supuestas";
    $("out-tks-main").textContent="CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto; por impresion "
      +"supuesta incremental atenta $"
      +fmt(a.chosen.incrementalAttentiveCpm)
      +" supuesto (referencia supuesta $"
      +fmt(a.benchmarkCpm)+" supuesto)";
    $("out-tks-required").textContent="a la referencia "
      +"supuesta el inventario supuesto vale $"
      +fmt(a.valueAtBenchmark,1)+" M supuestos; hacen "
      +"falta "+fmt(a.requiredRaw,0)+" M de impresiones "
      +"supuestas crudas ("
      +(a.shortfallPct>=0?"+":"")
      +fmt(a.shortfallPct*100,1)+"% supuesto)";
    $("out-tks-incremental").textContent="impresiones "
      +"supuestas incrementales atentas: "
      +fmt(a.chosen.attentiveMillions,0)+" M supuestas "
      +"de "+fmt(imp,0)+" M supuestas";
    $("out-tks-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressions,0)+" M supuestas: CPM supuesto "
      +"incremental atento $"
      +fmt(r.incrementalAttentiveCpm)
      +" supuesto").join(" · ");
  }
  $("tks-impressions").addEventListener("input",render);
  render();
}
