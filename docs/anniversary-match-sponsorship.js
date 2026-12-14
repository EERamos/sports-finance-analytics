"use strict";
/* Patrocinio del partido aniversario / anniversary match
   (ola 68). ILUSTRATIVO etiquetado: fee supuesto
   $0,17 M supuestos, en cuadro supuesto 35 % supuesto,
   logo supuesto legible supuesto 60 % supuesto,
   atencion supuesta 72 % supuesta. Identico a
   crossover/anniversary_match_sponsorship.py. */
const AMS_FEE=0.17,AMS_IN_FRAME=0.35,AMS_LEGIBLE=0.60;
const AMS_ATTENTION=0.72,AMS_BENCHMARK=25;
const AMS_LADDER=[28,38,48,60,76];
function amsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=AMS_IN_FRAME*AMS_LEGIBLE;
  const attentive=impressions*visibility*AMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:AMS_FEE*1000/impressions,
    anniversaryAttentiveCpm:AMS_FEE*1000/attentive};}
function analyzeAnniversaryMatchSponsorship(impressions=48){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=amsImplied(impressions);
  const requiredAttentive=AMS_FEE*1000/AMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*AMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *AMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*AMS_ATTENTION),
    breakevenLegible:visBe/AMS_IN_FRAME,
    ladder:AMS_LADDER.map(amsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeAnniversaryMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("ams-impressions").value);
    const a=analyzeAnniversaryMatchSponsorship(imp);
    $("val-ams-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-ams-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"aniversario supuesto $"
      +fmt(a.chosen.anniversaryAttentiveCpm)+" supuesto";
    $("out-ams-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-ams-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-ams-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.anniversaryAttentiveCpm)+" supuesto").join(" · ");
  }
  $("ams-impressions").addEventListener("input",render);
  render();
}
