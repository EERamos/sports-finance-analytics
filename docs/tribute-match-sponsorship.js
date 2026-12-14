"use strict";
/* Patrocinio del partido tributo / tribute match
   (ola 74). ILUSTRATIVO etiquetado: fee supuesto
   $0,10 M supuestos, en cuadro supuesto 30 % supuesto,
   logo supuesto legible supuesto 55 % supuesto,
   atencion supuesta 68 % supuesta; el valor supuesto
   de homenaje supuesto no entra supuesto en el CPM
   supuesto. Identico a
   crossover/tribute_match_sponsorship.py. */
const TRMS_FEE=0.10,TRMS_IN_FRAME=0.30,TRMS_LEGIBLE=0.55;
const TRMS_ATTENTION=0.68,TRMS_BENCHMARK=25;
const TRMS_LADDER=[10,15,22,32,45];
function trmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=TRMS_IN_FRAME*TRMS_LEGIBLE;
  const attentive=impressions*visibility*TRMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:TRMS_FEE*1000/impressions,
    tributeAttentiveCpm:TRMS_FEE*1000/attentive};}
function analyzeTributeMatchSponsorship(impressions=22){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=trmsImplied(impressions);
  const requiredAttentive=TRMS_FEE*1000/TRMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*TRMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *TRMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*TRMS_ATTENTION),
    breakevenLegible:visBe/TRMS_IN_FRAME,
    ladder:TRMS_LADDER.map(trmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeTributeMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("tribute-impressions").value);
    const a=analyzeTributeMatchSponsorship(imp);
    $("val-tribute-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-tribute-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"tributo supuesto $"
      +fmt(a.chosen.tributeAttentiveCpm)+" supuesto";
    $("out-tribute-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-tribute-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-tribute-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.tributeAttentiveCpm)+" supuesto").join(" · ");
  }
  $("tribute-impressions").addEventListener("input",render);
  render();
}
