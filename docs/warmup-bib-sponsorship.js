"use strict";
/* Patrocinio del peto de calentamiento (ola 57).
   ILUSTRATIVO etiquetado: fee supuesto $0,18 M
   supuestos, peto supuesto en cuadro supuesto 22 %
   supuesto, logo supuesto legible supuesto 48 %
   supuesto, atencion supuesta 45 % supuesta. Identico
   a crossover/warmup_bib_sponsorship.py. */
const WBS_FEE=0.18,WBS_IN_FRAME=0.22,WBS_LEGIBLE=0.48;
const WBS_ATTENTION=0.45,WBS_BENCHMARK=25;
const WBS_LADDER=[60,120,180,240];
function wbsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=WBS_IN_FRAME*WBS_LEGIBLE;
  const attentive=impressions*visibility*WBS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:WBS_FEE*1000/impressions,
    bibAttentiveCpm:WBS_FEE*1000/attentive};}
function analyzeWarmupBibSponsorship(impressions=120){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=wbsImplied(impressions);
  const requiredAttentive=WBS_FEE*1000/WBS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*WBS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *WBS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*WBS_ATTENTION),
    breakevenLegible:visBe/WBS_IN_FRAME,
    ladder:WBS_LADDER.map(wbsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeWarmupBibSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("wbs-impressions").value);
    const a=analyzeWarmupBibSponsorship(imp);
    $("val-wbs-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-wbs-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del "
      +"peto supuesto $"
      +fmt(a.chosen.bibAttentiveCpm)+" supuesto";
    $("out-wbs-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-wbs-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-wbs-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.bibAttentiveCpm)+" supuesto").join(" · ");
  }
  $("wbs-impressions").addEventListener("input",render);
  render();
}
