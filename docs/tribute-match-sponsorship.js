"use strict";
/* Patrocinio del partido tributo / tribute match
   (ola 74). ILUSTRATIVO etiquetado: fee supuesto
   $0,10 M supuestos, en cuadro supuesto 30 % supuesto,
   logo supuesto legible supuesto 55 % supuesto,
   atencion supuesta 68 % supuesta; el valor supuesto
   de homenaje supuesto no entra supuesto en el CPM
   supuesto. Identico a
   crossover/tribute_match_sponsorship.py. */
const TMS_FEE=0.10,TMS_IN_FRAME=0.30,TMS_LEGIBLE=0.55;
const TMS_ATTENTION=0.68,TMS_BENCHMARK=25;
const TMS_LADDER=[10,15,22,32,45];
function tmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=TMS_IN_FRAME*TMS_LEGIBLE;
  const attentive=impressions*visibility*TMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:TMS_FEE*1000/impressions,
    tributeAttentiveCpm:TMS_FEE*1000/attentive};}
function analyzeTributeMatchSponsorship(impressions=22){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=tmsImplied(impressions);
  const requiredAttentive=TMS_FEE*1000/TMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*TMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *TMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*TMS_ATTENTION),
    breakevenLegible:visBe/TMS_IN_FRAME,
    ladder:TMS_LADDER.map(tmsImplied)};}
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
