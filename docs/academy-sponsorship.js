"use strict";
/* Patrocinio de la academia / academy sponsorship
   (ola 61). ILUSTRATIVO etiquetado: fee supuesto
   $0,05 M supuestos, en cuadro supuesto 38 % supuesto,
   logo supuesto legible supuesto 58 % supuesto,
   atencion supuesta 60 % supuesta. Identico a
   crossover/academy_sponsorship.py. */
const ACS_FEE=0.05,ACS_IN_FRAME=0.38,ACS_LEGIBLE=0.58;
const ACS_ATTENTION=0.60,ACS_BENCHMARK=25;
const ACS_LADDER=[10,18,26,36];
function acsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=ACS_IN_FRAME*ACS_LEGIBLE;
  const attentive=impressions*visibility*ACS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:ACS_FEE*1000/impressions,
    academyAttentiveCpm:ACS_FEE*1000/attentive};}
function analyzeAcademySponsorship(impressions=18){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=acsImplied(impressions);
  const requiredAttentive=ACS_FEE*1000/ACS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*ACS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *ACS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*ACS_ATTENTION),
    breakevenLegible:visBe/ACS_IN_FRAME,
    ladder:ACS_LADDER.map(acsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeAcademySponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("acs-impressions").value);
    const a=analyzeAcademySponsorship(imp);
    $("val-acs-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-acs-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de la "
      +"academia supuesta $"
      +fmt(a.chosen.academyAttentiveCpm)+" supuesto";
    $("out-acs-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-acs-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-acs-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.academyAttentiveCpm)+" supuesto").join(" · ");
  }
  $("acs-impressions").addEventListener("input",render);
  render();
}
