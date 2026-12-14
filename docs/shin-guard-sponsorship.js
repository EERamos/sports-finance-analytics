"use strict";
/* Patrocinio de las espinilleras (ola 50). ILUSTRATIVO
   etiquetado: fee supuesto $0,15 M supuestos,
   espinilleras supuestas en cuadro supuesto 8 %
   supuesto, logo supuesto legible supuesto 30 %
   supuesto, atencion supuesta 40 % supuesta. Identico a
   crossover/shin_guard_sponsorship.py. */
const SGS_FEE=0.15,SGS_IN_FRAME=0.08,SGS_LEGIBLE=0.30;
const SGS_ATTENTION=0.40,SGS_BENCHMARK=25;
const SGS_LADDER=[100,200,400,625];
function sgsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=SGS_IN_FRAME*SGS_LEGIBLE;
  const attentive=impressions*visibility*SGS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:SGS_FEE*1000/impressions,
    shinGuardAttentiveCpm:SGS_FEE*1000/attentive};}
function analyzeShinGuardSponsorship(impressions=200){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=sgsImplied(impressions);
  const requiredAttentive=SGS_FEE*1000/SGS_BENCHMARK;
  const visBe=requiredAttentive/(impressions*SGS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *SGS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*SGS_ATTENTION),
    breakevenLegible:visBe/SGS_IN_FRAME,
    ladder:SGS_LADDER.map(sgsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeShinGuardSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("sgs-impressions").value);
    const a=analyzeShinGuardSponsorship(imp);
    $("val-sgs-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-sgs-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de las "
      +"espinilleras supuestas $"
      +fmt(a.chosen.shinGuardAttentiveCpm)+" supuesto";
    $("out-sgs-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-sgs-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-sgs-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.shinGuardAttentiveCpm)+" supuesto")
      .join(" · ");
  }
  $("sgs-impressions").addEventListener("input",render);
  render();
}
