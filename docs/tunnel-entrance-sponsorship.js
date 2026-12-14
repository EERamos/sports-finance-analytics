"use strict";
/* Patrocinio del tunel / entrada (ola 55). ILUSTRATIVO
   etiquetado: fee supuesto $0,60 M supuestos, arco
   supuesto en cuadro supuesto 12 % supuesto, logo
   supuesto legible supuesto 70 % supuesto, atencion
   supuesta 55 % supuesta. Identico a
   crossover/tunnel_entrance_sponsorship.py. */
const TES_FEE=0.60,TES_IN_FRAME=0.12,TES_LEGIBLE=0.70;
const TES_ATTENTION=0.55,TES_BENCHMARK=25;
const TES_LADDER=[250,500,750,1000];
function tesImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=TES_IN_FRAME*TES_LEGIBLE;
  const attentive=impressions*visibility*TES_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:TES_FEE*1000/impressions,
    tunnelAttentiveCpm:TES_FEE*1000/attentive};}
function analyzeTunnelEntranceSponsorship(impressions=500){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=tesImplied(impressions);
  const requiredAttentive=TES_FEE*1000/TES_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*TES_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *TES_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*TES_ATTENTION),
    breakevenLegible:visBe/TES_IN_FRAME,
    ladder:TES_LADDER.map(tesImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeTunnelEntranceSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("tes-impressions").value);
    const a=analyzeTunnelEntranceSponsorship(imp);
    $("val-tes-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-tes-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del tunel "
      +"supuesto $"+fmt(a.chosen.tunnelAttentiveCpm)
      +" supuesto";
    $("out-tes-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-tes-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-tes-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.tunnelAttentiveCpm)+" supuesto").join(" · ");
  }
  $("tes-impressions").addEventListener("input",render);
  render();
}
