"use strict";
/* Patrocinio del partido homenaje / testimonial
   (ola 64). ILUSTRATIVO etiquetado: fee supuesto
   $0,18 M supuestos, en cuadro supuesto 34 % supuesto,
   logo supuesto legible supuesto 58 % supuesto,
   atencion supuesta 76 % supuesta. Identico a
   crossover/testimonial_sponsorship.py. */
const TMS_FEE=0.18,TMS_IN_FRAME=0.34,TMS_LEGIBLE=0.58;
const TMS_ATTENTION=0.76,TMS_BENCHMARK=25;
const TMS_LADDER=[25,35,45,55,65];
function tmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=TMS_IN_FRAME*TMS_LEGIBLE;
  const attentive=impressions*visibility*TMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:TMS_FEE*1000/impressions,
    testimonialAttentiveCpm:TMS_FEE*1000/attentive};}
function analyzeTestimonialSponsorship(impressions=45){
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
  module.exports={analyzeTestimonialSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("tms-impressions").value);
    const a=analyzeTestimonialSponsorship(imp);
    $("val-tms-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-tms-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del "
      +"homenaje supuesto $"
      +fmt(a.chosen.testimonialAttentiveCpm)+" supuesto";
    $("out-tms-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-tms-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-tms-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.testimonialAttentiveCpm)+" supuesto").join(" · ");
  }
  $("tms-impressions").addEventListener("input",render);
  render();
}
