"use strict";
/* Patrocinio del partido benefico / charity match
   (ola 63). ILUSTRATIVO etiquetado: fee supuesto
   $0,22 M supuestos, en cuadro supuesto 38 % supuesto,
   logo supuesto legible supuesto 62 % supuesto,
   atencion supuesta 72 % supuesta. Identico a
   crossover/charity_match_sponsorship.py. */
const CMS_FEE=0.22,CMS_IN_FRAME=0.38,CMS_LEGIBLE=0.62;
const CMS_ATTENTION=0.72,CMS_BENCHMARK=25;
const CMS_LADDER=[30,45,60,75,90];
function cmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=CMS_IN_FRAME*CMS_LEGIBLE;
  const attentive=impressions*visibility*CMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:CMS_FEE*1000/impressions,
    charityAttentiveCpm:CMS_FEE*1000/attentive};}
function analyzeCharityMatchSponsorship(impressions=60){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=cmsImplied(impressions);
  const requiredAttentive=CMS_FEE*1000/CMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*CMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *CMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*CMS_ATTENTION),
    breakevenLegible:visBe/CMS_IN_FRAME,
    ladder:CMS_LADDER.map(cmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCharityMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("cms-impressions").value);
    const a=analyzeCharityMatchSponsorship(imp);
    $("val-cms-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-cms-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del "
      +"partido supuesto benefico supuesto $"
      +fmt(a.chosen.charityAttentiveCpm)+" supuesto";
    $("out-cms-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-cms-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-cms-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.charityAttentiveCpm)+" supuesto").join(" · ");
  }
  $("cms-impressions").addEventListener("input",render);
  render();
}
