"use strict";
/* Patrocinio del partido amistoso / friendly match
   (ola 82). ILUSTRATIVO etiquetado: fee supuesto
   $0,12 M supuestos, en cuadro supuesto 34 % supuesto,
   logo supuesto legible supuesto 62 % supuesto,
   atencion supuesta 68 % supuesta; sin valor supuesto
   deportivo supuesto. Identico a
   crossover/friendly_match_sponsorship.py. */
const FMS_FEE=0.12,FMS_IN_FRAME=0.34,FMS_LEGIBLE=0.62;
const FMS_ATTENTION=0.68,FMS_BENCHMARK=25;
const FMS_LADDER=[15,22.5,30,37.5,45];
function fmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=FMS_IN_FRAME*FMS_LEGIBLE;
  const attentive=impressions*visibility*FMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:FMS_FEE*1000/impressions,
    friendlyMatchAttentiveCpm:FMS_FEE*1000/attentive};}
function analyzeFriendlyMatchSponsorship(impressions=30){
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
  module.exports={analyzeFriendlyMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("friendlymatch-impressions").value);
    const a=analyzeFriendlyMatchSponsorship(imp);
    $("val-friendlymatch-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-friendlymatch-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de partido "
      +"supuesto amistoso supuesto $"
      +fmt(a.chosen.friendlyMatchAttentiveCpm)+" supuesto";
    $("out-friendlymatch-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-friendlymatch-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-friendlymatch-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.friendlyMatchAttentiveCpm)+" supuesto").join(" · ");
  }
  $("friendlymatch-impressions").addEventListener("input",render);
  render();
}
