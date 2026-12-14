"use strict";
/* Patrocinio de calcetines (ola 45). ILUSTRATIVO
   etiquetado: fee supuesto $0,25 M supuestos, oclusion
   supuesta 70 % supuesta, legibilidad supuesta 40 %
   supuesta, atencion supuesta 40 % supuesta. Identico a
   crossover/socks_sponsorship.py. */
const SOC_FEE=0.25,SOC_OCCLUSION=0.70,SOC_LEGIBILITY=0.40;
const SOC_ATTENTION=0.40,SOC_BENCHMARK=25;
const SOC_LADDER=[75,150,225,300];
function socImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=(1-SOC_OCCLUSION)*SOC_LEGIBILITY;
  const attentive=impressions*visibility*SOC_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:SOC_FEE*1000/impressions,
    occludedAttentiveCpm:SOC_FEE*1000/attentive};}
function analyzeSocksSponsorship(impressions=150){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=socImplied(impressions);
  const requiredAttentive=SOC_FEE*1000/SOC_BENCHMARK;
  const visBe=requiredAttentive/(impressions*SOC_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *SOC_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*SOC_ATTENTION),
    breakevenOcclusion:1-visBe/SOC_LEGIBILITY,
    ladder:SOC_LADDER.map(socImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSocksSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("soc-impressions").value);
    const a=analyzeSocksSponsorship(imp);
    $("val-soc-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-soc-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento ocluido $"
      +fmt(a.chosen.occludedAttentiveCpm)+" supuesto";
    $("out-soc-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-soc-breakeven").textContent="oclusión supuesta "
      +"de equilibrio "+fmt(a.breakevenOcclusion*100,1)
      +" % supuesta";
    $("out-soc-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.occludedAttentiveCpm)+" supuesto")
      .join(" · ");
  }
  $("soc-impressions").addEventListener("input",render);
  render();
}
