"use strict";
/* Patrocinio del kit arbitral (ola 52). ILUSTRATIVO
   etiquetado: fee supuesto $0,35 M supuestos, kit
   supuesto en cuadro supuesto 18 % supuesto, logo
   supuesto legible supuesto 35 % supuesto, atencion
   supuesta 40 % supuesta. Identico a
   crossover/referee_kit_sponsorship.py. */
const RKS_FEE=0.35,RKS_IN_FRAME=0.18,RKS_LEGIBLE=0.35;
const RKS_ATTENTION=0.40,RKS_BENCHMARK=25;
const RKS_LADDER=[200,400,600,800];
function rksImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=RKS_IN_FRAME*RKS_LEGIBLE;
  const attentive=impressions*visibility*RKS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:RKS_FEE*1000/impressions,
    refereeKitAttentiveCpm:RKS_FEE*1000/attentive};}
function analyzeRefereeKitSponsorship(impressions=400){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=rksImplied(impressions);
  const requiredAttentive=RKS_FEE*1000/RKS_BENCHMARK;
  const visBe=requiredAttentive/(impressions*RKS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *RKS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*RKS_ATTENTION),
    breakevenLegible:visBe/RKS_IN_FRAME,
    ladder:RKS_LADDER.map(rksImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeRefereeKitSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("rks-impressions").value);
    const a=analyzeRefereeKitSponsorship(imp);
    $("val-rks-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-rks-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del kit "
      +"supuesto arbitral supuesto $"
      +fmt(a.chosen.refereeKitAttentiveCpm)+" supuesto";
    $("out-rks-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-rks-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-rks-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.refereeKitAttentiveCpm)+" supuesto")
      .join(" · ");
  }
  $("rks-impressions").addEventListener("input",render);
  render();
}
