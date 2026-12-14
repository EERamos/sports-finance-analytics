"use strict";
/* Patrocinio del partido derbi / derby match
   (ola 75). ILUSTRATIVO etiquetado: fee supuesto
   $0,28 M supuestos, en cuadro supuesto 42 % supuesto,
   logo supuesto legible supuesto 62 % supuesto,
   atencion supuesta 74 % supuesta; el valor supuesto
   de rivalidad supuesta no entra supuesto en el CPM
   supuesto. Identico a
   crossover/derby_match_sponsorship.py. */
const DMS_FEE=0.28,DMS_IN_FRAME=0.42,DMS_LEGIBLE=0.62;
const DMS_ATTENTION=0.74,DMS_BENCHMARK=25;
const DMS_LADDER=[24,36,48,60,80];
function dmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=DMS_IN_FRAME*DMS_LEGIBLE;
  const attentive=impressions*visibility*DMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:DMS_FEE*1000/impressions,
    derbyAttentiveCpm:DMS_FEE*1000/attentive};}
function analyzeDerbyMatchSponsorship(impressions=48){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=dmsImplied(impressions);
  const requiredAttentive=DMS_FEE*1000/DMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*DMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *DMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*DMS_ATTENTION),
    breakevenLegible:visBe/DMS_IN_FRAME,
    ladder:DMS_LADDER.map(dmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeDerbyMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("derby-impressions").value);
    const a=analyzeDerbyMatchSponsorship(imp);
    $("val-derby-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-derby-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"derbi supuesto $"
      +fmt(a.chosen.derbyAttentiveCpm)+" supuesto";
    $("out-derby-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-derby-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-derby-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.derbyAttentiveCpm)+" supuesto").join(" · ");
  }
  $("derby-impressions").addEventListener("input",render);
  render();
}
