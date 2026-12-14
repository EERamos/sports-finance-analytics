"use strict";
/* Patrocinio del partido de liga / league match
   (ola 81). ILUSTRATIVO etiquetado: fee supuesto
   $0,18 M supuestos, en cuadro supuesto 38 % supuesto,
   logo supuesto legible supuesto 66 % supuesto,
   atencion supuesta 74 % supuesta; el valor supuesto
   de la tabla supuesta no entra supuesto en el CPM
   supuesto. Identico a
   crossover/league_match_sponsorship.py. */
const LMS_FEE=0.18,LMS_IN_FRAME=0.38,LMS_LEGIBLE=0.66;
const LMS_ATTENTION=0.74,LMS_BENCHMARK=25;
const LMS_LADDER=[22,33,44,55,66];
function lmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=LMS_IN_FRAME*LMS_LEGIBLE;
  const attentive=impressions*visibility*LMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:LMS_FEE*1000/impressions,
    leagueMatchAttentiveCpm:LMS_FEE*1000/attentive};}
function analyzeLeagueMatchSponsorship(impressions=44){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=lmsImplied(impressions);
  const requiredAttentive=LMS_FEE*1000/LMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*LMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *LMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*LMS_ATTENTION),
    breakevenLegible:visBe/LMS_IN_FRAME,
    ladder:LMS_LADDER.map(lmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeLeagueMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("leaguematch-impressions").value);
    const a=analyzeLeagueMatchSponsorship(imp);
    $("val-leaguematch-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-leaguematch-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de partido "
      +"supuesto de liga supuesta $"
      +fmt(a.chosen.leagueMatchAttentiveCpm)+" supuesto";
    $("out-leaguematch-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-leaguematch-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-leaguematch-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.leagueMatchAttentiveCpm)+" supuesto").join(" · ");
  }
  $("leaguematch-impressions").addEventListener("input",render);
  render();
}
