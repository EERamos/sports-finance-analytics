"use strict";
/* Patrocinio del partido de pretemporada /
   preseason match (ola 86). ILUSTRATIVO etiquetado:
   fee supuesto $0,14 M supuestos, en cuadro supuesto
   34 % supuesto, logo supuesto legible supuesto
   60 % supuesto, atencion supuesta 64 % supuesta;
   distinto del partido supuesto de clausura
   supuesta (ola 85) y del amistoso supuesto (ola
   82); preparacion supuesta fuera del CPM supuesto.
   Identico a
   crossover/preseason_match_sponsorship.py. */
const PRMS_FEE=0.14,PRMS_IN_FRAME=0.34,PRMS_LEGIBLE=0.60;
const PRMS_ATTENTION=0.64,PRMS_BENCHMARK=25;
const PRMS_LADDER=[19,28.5,38,47.5,57];
function prmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=PRMS_IN_FRAME*PRMS_LEGIBLE;
  const attentive=impressions*visibility*PRMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:PRMS_FEE*1000/impressions,
    preseasonMatchAttentiveCpm:PRMS_FEE*1000/attentive};}
function analyzePreseasonMatchSponsorship(impressions=38){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=prmsImplied(impressions);
  const requiredAttentive=PRMS_FEE*1000/PRMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*PRMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *PRMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*PRMS_ATTENTION),
    breakevenLegible:visBe/PRMS_IN_FRAME,
    ladder:PRMS_LADDER.map(prmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePreseasonMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("preseasonmatch-impressions").value);
    const a=analyzePreseasonMatchSponsorship(imp);
    $("val-preseasonmatch-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-preseasonmatch-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de partido "
      +"supuesto de pretemporada supuesta $"
      +fmt(a.chosen.preseasonMatchAttentiveCpm)+" supuesto";
    $("out-preseasonmatch-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-preseasonmatch-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-preseasonmatch-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.preseasonMatchAttentiveCpm)+" supuesto").join(" · ");
  }
  $("preseasonmatch-impressions").addEventListener("input",render);
  render();
}
