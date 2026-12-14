"use strict";
/* Patrocinio del partido centenario / centenary match
   (ola 69). ILUSTRATIVO etiquetado: fee supuesto
   $0,21 M supuestos, en cuadro supuesto 40 % supuesto,
   logo supuesto legible supuesto 66 % supuesto,
   atencion supuesta 78 % supuesta. Identico a
   crossover/centenary_match_sponsorship.py. */
const CENMS_FEE=0.21,CENMS_IN_FRAME=0.40,CENMS_LEGIBLE=0.66;
const CENMS_ATTENTION=0.78,CENMS_BENCHMARK=25;
const CENMS_LADDER=[38,50,62,78,96];
function cenmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=CENMS_IN_FRAME*CENMS_LEGIBLE;
  const attentive=impressions*visibility*CENMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:CENMS_FEE*1000/impressions,
    centenaryAttentiveCpm:CENMS_FEE*1000/attentive};}
function analyzeCentenaryMatchSponsorship(impressions=62){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=cenmsImplied(impressions);
  const requiredAttentive=CENMS_FEE*1000/CENMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*CENMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *CENMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*CENMS_ATTENTION),
    breakevenLegible:visBe/CENMS_IN_FRAME,
    ladder:CENMS_LADDER.map(cenmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCentenaryMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("cent-impressions").value);
    const a=analyzeCentenaryMatchSponsorship(imp);
    $("val-cent-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-cent-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"centenario supuesto $"
      +fmt(a.chosen.centenaryAttentiveCpm)+" supuesto";
    $("out-cent-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-cent-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-cent-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.centenaryAttentiveCpm)+" supuesto").join(" · ");
  }
  $("cent-impressions").addEventListener("input",render);
  render();
}
