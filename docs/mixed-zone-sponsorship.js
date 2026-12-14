"use strict";
/* Patrocinio de la zona mixta / mixed zone (ola 59).
   ILUSTRATIVO etiquetado: fee supuesto $0,26 M
   supuestos, zona supuesta en cuadro supuesto 46 %
   supuesto, logo supuesto legible supuesto 62 %
   supuesto, atencion supuesta 58 % supuesta. Identico
   a crossover/mixed_zone_sponsorship.py. */
const MZS_FEE=0.26,MZS_IN_FRAME=0.46,MZS_LEGIBLE=0.62;
const MZS_ATTENTION=0.58,MZS_BENCHMARK=25;
const MZS_LADDER=[30,55,80,110];
function mzsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=MZS_IN_FRAME*MZS_LEGIBLE;
  const attentive=impressions*visibility*MZS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:MZS_FEE*1000/impressions,
    mixedZoneAttentiveCpm:MZS_FEE*1000/attentive};}
function analyzeMixedZoneSponsorship(impressions=55){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=mzsImplied(impressions);
  const requiredAttentive=MZS_FEE*1000/MZS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*MZS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *MZS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*MZS_ATTENTION),
    breakevenLegible:visBe/MZS_IN_FRAME,
    ladder:MZS_LADDER.map(mzsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeMixedZoneSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("mzs-impressions").value);
    const a=analyzeMixedZoneSponsorship(imp);
    $("val-mzs-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-mzs-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de la "
      +"zona supuesta $"
      +fmt(a.chosen.mixedZoneAttentiveCpm)+" supuesto";
    $("out-mzs-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-mzs-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-mzs-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.mixedZoneAttentiveCpm)+" supuesto").join(" · ");
  }
  $("mzs-impressions").addEventListener("input",render);
  render();
}
