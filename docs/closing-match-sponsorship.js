"use strict";
/* Patrocinio del partido de clausura / closing match
   (ola 85). ILUSTRATIVO etiquetado: fee supuesto
   $0,20 M supuestos, en cuadro supuesto 37 %
   supuesto, logo supuesto legible supuesto 65 %
   supuesto, atencion supuesta 72 % supuesta;
   distinto del partido supuesto inaugural supuesto
   (ola 84) y del de liga supuesta (ola 81);
   ceremonia supuesta fuera del CPM supuesto.
   Identico a crossover/closing_match_sponsorship.py. */
const CLMS_FEE=0.20,CLMS_IN_FRAME=0.37,CLMS_LEGIBLE=0.65;
const CLMS_ATTENTION=0.72,CLMS_BENCHMARK=25;
const CLMS_LADDER=[26,39,52,65,78];
function clmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=CLMS_IN_FRAME*CLMS_LEGIBLE;
  const attentive=impressions*visibility*CLMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:CLMS_FEE*1000/impressions,
    closingMatchAttentiveCpm:CLMS_FEE*1000/attentive};}
function analyzeClosingMatchSponsorship(impressions=52){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=clmsImplied(impressions);
  const requiredAttentive=CLMS_FEE*1000/CLMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*CLMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *CLMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*CLMS_ATTENTION),
    breakevenLegible:visBe/CLMS_IN_FRAME,
    ladder:CLMS_LADDER.map(clmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeClosingMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("closingmatch-impressions").value);
    const a=analyzeClosingMatchSponsorship(imp);
    $("val-closingmatch-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-closingmatch-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de partido "
      +"supuesto de clausura supuesta $"
      +fmt(a.chosen.closingMatchAttentiveCpm)+" supuesto";
    $("out-closingmatch-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-closingmatch-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-closingmatch-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.closingMatchAttentiveCpm)+" supuesto").join(" · ");
  }
  $("closingmatch-impressions").addEventListener("input",render);
  render();
}
