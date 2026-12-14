"use strict";
/* Patrocinio de ropa de calentamiento (ola 46).
   ILUSTRATIVO etiquetado: fee supuesto $0,40 M supuestos,
   tune-in supuesto 35 % supuesto, visibilidad supuesta
   60 % supuesta, atencion supuesta 50 % supuesta.
   Identico a crossover/warmup_kit_sponsorship.py. */
const WKS_FEE=0.40,WKS_TUNE_IN=0.35,WKS_VISIBILITY=0.60;
const WKS_ATTENTION=0.50,WKS_BENCHMARK=25;
const WKS_LADDER=[40,80,120,160];
function wksImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=WKS_TUNE_IN*WKS_VISIBILITY;
  const attentive=impressions*visibility*WKS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:WKS_FEE*1000/impressions,
    warmupAttentiveCpm:WKS_FEE*1000/attentive};}
function analyzeWarmupKitSponsorship(impressions=80){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=wksImplied(impressions);
  const requiredAttentive=WKS_FEE*1000/WKS_BENCHMARK;
  const visBe=requiredAttentive/(impressions*WKS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *WKS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*WKS_ATTENTION),
    breakevenTuneIn:visBe/WKS_VISIBILITY,
    ladder:WKS_LADDER.map(wksImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeWarmupKitSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("wks-impressions").value);
    const a=analyzeWarmupKitSponsorship(imp);
    $("val-wks-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-wks-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+ " supuesto, atento de "
      +"calentamiento supuesto $"
      +fmt(a.chosen.warmupAttentiveCpm)+" supuesto";
    $("out-wks-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-wks-breakeven").textContent="tune-in supuesto "
      +"de equilibrio "+fmt(a.breakevenTuneIn*100,1)
      +" % supuesto";
    $("out-wks-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.warmupAttentiveCpm)+" supuesto")
      .join(" · ");
  }
  $("wks-impressions").addEventListener("input",render);
  render();
}
