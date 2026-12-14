"use strict";
/* Patrocinio del partido inaugural / opening match
   (ola 84). ILUSTRATIVO etiquetado: fee supuesto
   $0,22 M supuestos, en cuadro supuesto 38 %
   supuesto, logo supuesto legible supuesto 66 %
   supuesto, atencion supuesta 74 % supuesta;
   distinto del partido supuesto de liga supuesta
   (ola 81) y del amistoso supuesto (ola 82);
   ceremonia supuesta fuera del CPM supuesto.
   Identico a crossover/opening_match_sponsorship.py. */
const OMS_FEE=0.22,OMS_IN_FRAME=0.38,OMS_LEGIBLE=0.66;
const OMS_ATTENTION=0.74,OMS_BENCHMARK=25;
const OMS_LADDER=[28,42,56,70,84];
function omsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=OMS_IN_FRAME*OMS_LEGIBLE;
  const attentive=impressions*visibility*OMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:OMS_FEE*1000/impressions,
    openingMatchAttentiveCpm:OMS_FEE*1000/attentive};}
function analyzeOpeningMatchSponsorship(impressions=56){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=omsImplied(impressions);
  const requiredAttentive=OMS_FEE*1000/OMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*OMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *OMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*OMS_ATTENTION),
    breakevenLegible:visBe/OMS_IN_FRAME,
    ladder:OMS_LADDER.map(omsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeOpeningMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("openingmatch-impressions").value);
    const a=analyzeOpeningMatchSponsorship(imp);
    $("val-openingmatch-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-openingmatch-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de partido "
      +"supuesto inaugural supuesto $"
      +fmt(a.chosen.openingMatchAttentiveCpm)+" supuesto";
    $("out-openingmatch-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-openingmatch-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-openingmatch-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.openingMatchAttentiveCpm)+" supuesto").join(" · ");
  }
  $("openingmatch-impressions").addEventListener("input",render);
  render();
}
