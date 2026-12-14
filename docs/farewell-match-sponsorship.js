"use strict";
/* Patrocinio del partido despedida / farewell match
   (ola 67). ILUSTRATIVO etiquetado: fee supuesto
   $0,19 M supuestos, en cuadro supuesto 38 % supuesto,
   logo supuesto legible supuesto 64 % supuesto,
   atencion supuesta 76 % supuesta. Identico a
   crossover/farewell_match_sponsorship.py. */
const FMS_FEE=0.19,FMS_IN_FRAME=0.38,FMS_LEGIBLE=0.64;
const FMS_ATTENTION=0.76,FMS_BENCHMARK=25;
const FMS_LADDER=[32,44,55,68,85];
function fmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=FMS_IN_FRAME*FMS_LEGIBLE;
  const attentive=impressions*visibility*FMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:FMS_FEE*1000/impressions,
    farewellAttentiveCpm:FMS_FEE*1000/attentive};}
function analyzeFarewellMatchSponsorship(impressions=55){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=fmsImplied(impressions);
  const requiredAttentive=FMS_FEE*1000/FMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*FMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *FMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*FMS_ATTENTION),
    breakevenLegible:visBe/FMS_IN_FRAME,
    ladder:FMS_LADDER.map(fmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeFarewellMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("fms-impressions").value);
    const a=analyzeFarewellMatchSponsorship(imp);
    $("val-fms-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-fms-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"despedida supuesta $"
      +fmt(a.chosen.farewellAttentiveCpm)+" supuesto";
    $("out-fms-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-fms-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-fms-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.farewellAttentiveCpm)+" supuesto").join(" · ");
  }
  $("fms-impressions").addEventListener("input",render);
  render();
}
