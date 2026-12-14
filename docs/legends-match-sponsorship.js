"use strict";
/* Patrocinio del partido de leyendas / legends match
   (ola 65). ILUSTRATIVO etiquetado: fee supuesto
   $0,21 M supuestos, en cuadro supuesto 38 % supuesto,
   logo supuesto legible supuesto 62 % supuesto,
   atencion supuesta 74 % supuesta. Identico a
   crossover/legends_match_sponsorship.py. */
const LMS_FEE=0.21,LMS_IN_FRAME=0.38,LMS_LEGIBLE=0.62;
const LMS_ATTENTION=0.74,LMS_BENCHMARK=25;
const LMS_LADDER=[35,45,62,75,90];
function lmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=LMS_IN_FRAME*LMS_LEGIBLE;
  const attentive=impressions*visibility*LMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:LMS_FEE*1000/impressions,
    legendsAttentiveCpm:LMS_FEE*1000/attentive};}
function analyzeLegendsMatchSponsorship(impressions=62){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=lmsImplied(impressions);
  const requiredAttentive=LMS_FEE*1000/LMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*LMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *LMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*LMS_ATTENTION),
    breakevenLegible:visBe/LMS_IN_FRAME,
    ladder:LMS_LADDER.map(lmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeLegendsMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("lms-impressions").value);
    const a=analyzeLegendsMatchSponsorship(imp);
    $("val-lms-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-lms-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"leyendas supuestas $"
      +fmt(a.chosen.legendsAttentiveCpm)+" supuesto";
    $("out-lms-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-lms-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-lms-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.legendsAttentiveCpm)+" supuesto").join(" · ");
  }
  $("lms-impressions").addEventListener("input",render);
  render();
}
