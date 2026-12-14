"use strict";
/* Patrocinio de la final de copa / cup final
   (ola 76). ILUSTRATIVO etiquetado: fee supuesto
   $0,42 M supuestos, en cuadro supuesto 48 % supuesto,
   logo supuesto legible supuesto 68 % supuesto,
   atencion supuesta 81 % supuesta; el valor supuesto
   de trofeo supuesto no entra supuesto en el CPM
   supuesto. Identico a
   crossover/cup_final_sponsorship.py. */
const CFS_FEE=0.42,CFS_IN_FRAME=0.48,CFS_LEGIBLE=0.68;
const CFS_ATTENTION=0.81,CFS_BENCHMARK=25;
const CFS_LADDER=[32,48,64,80,96];
function cfsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=CFS_IN_FRAME*CFS_LEGIBLE;
  const attentive=impressions*visibility*CFS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:CFS_FEE*1000/impressions,
    cupFinalAttentiveCpm:CFS_FEE*1000/attentive};}
function analyzeCupFinalSponsorship(impressions=64){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=cfsImplied(impressions);
  const requiredAttentive=CFS_FEE*1000/CFS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*CFS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *CFS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*CFS_ATTENTION),
    breakevenLegible:visBe/CFS_IN_FRAME,
    ladder:CFS_LADDER.map(cfsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCupFinalSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("cup-impressions").value);
    const a=analyzeCupFinalSponsorship(imp);
    $("val-cup-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-cup-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"derbi supuesto $"
      +fmt(a.chosen.cupFinalAttentiveCpm)+" supuesto";
    $("out-cup-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-cup-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-cup-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.cupFinalAttentiveCpm)+" supuesto").join(" · ");
  }
  $("cup-impressions").addEventListener("input",render);
  render();
}
