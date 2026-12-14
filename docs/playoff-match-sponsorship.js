"use strict";
/* Patrocinio del partido de playoff / playoff match
   (ola 77). ILUSTRATIVO etiquetado: fee supuesto
   $0,32 M supuestos, en cuadro supuesto 44 % supuesto,
   logo supuesto legible supuesto 71 % supuesto,
   atencion supuesta 78 % supuesta; el valor supuesto
   de avance supuesto no entra supuesto en el CPM
   supuesto. Identico a
   crossover/playoff_match_sponsorship.py. */
const PMS_FEE=0.32,PMS_IN_FRAME=0.44,PMS_LEGIBLE=0.71;
const PMS_ATTENTION=0.78,PMS_BENCHMARK=25;
const PMS_LADDER=[26,39,52,65,78];
function pmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=PMS_IN_FRAME*PMS_LEGIBLE;
  const attentive=impressions*visibility*PMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:PMS_FEE*1000/impressions,
    playoffMatchAttentiveCpm:PMS_FEE*1000/attentive};}
function analyzePlayoffMatchSponsorship(impressions=52){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=pmsImplied(impressions);
  const requiredAttentive=PMS_FEE*1000/PMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*PMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *PMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*PMS_ATTENTION),
    breakevenLegible:visBe/PMS_IN_FRAME,
    ladder:PMS_LADDER.map(pmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePlayoffMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("playoff-impressions").value);
    const a=analyzePlayoffMatchSponsorship(imp);
    $("val-playoff-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-playoff-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"playoff supuesto $"
      +fmt(a.chosen.playoffMatchAttentiveCpm)+" supuesto";
    $("out-playoff-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-playoff-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-playoff-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.playoffMatchAttentiveCpm)+" supuesto").join(" · ");
  }
  $("playoff-impressions").addEventListener("input",render);
  render();
}
