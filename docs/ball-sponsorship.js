"use strict";
/* Patrocinio del balon (ola 47). ILUSTRATIVO etiquetado:
   fee supuesto $0,45 M supuestos, balon supuesto en
   cuadro supuesto 30 % supuesto, logo supuesto legible
   supuesto 40 % supuesto, atencion supuesta 50 %
   supuesta. Identico a crossover/ball_sponsorship.py. */
const BAL_FEE=0.45,BAL_IN_FRAME=0.30,BAL_LEGIBLE=0.40;
const BAL_ATTENTION=0.50,BAL_BENCHMARK=25;
const BAL_LADDER=[100,200,300,400];
function balImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=BAL_IN_FRAME*BAL_LEGIBLE;
  const attentive=impressions*visibility*BAL_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:BAL_FEE*1000/impressions,
    ballAttentiveCpm:BAL_FEE*1000/attentive};}
function analyzeBallSponsorship(impressions=200){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=balImplied(impressions);
  const requiredAttentive=BAL_FEE*1000/BAL_BENCHMARK;
  const visBe=requiredAttentive/(impressions*BAL_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *BAL_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*BAL_ATTENTION),
    breakevenLegible:visBe/BAL_IN_FRAME,
    ladder:BAL_LADDER.map(balImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeBallSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("bal-impressions").value);
    const a=analyzeBallSponsorship(imp);
    $("val-bal-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-bal-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del balon "
      +"supuesto $"+fmt(a.chosen.ballAttentiveCpm)
      +" supuesto";
    $("out-bal-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-bal-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-bal-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.ballAttentiveCpm)+" supuesto")
      .join(" · ");
  }
  $("bal-impressions").addEventListener("input",render);
  render();
}
