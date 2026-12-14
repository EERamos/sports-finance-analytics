"use strict";
/* Patrocinio de la gala benefica / charity gala match
   (ola 73). ILUSTRATIVO etiquetado: fee supuesto
   $0,14 M supuestos, en cuadro supuesto 34 % supuesto,
   logo supuesto legible supuesto 58 % supuesto,
   atencion supuesta 71 % supuesta; el valor supuesto
   filantropico supuesto no entra supuesto en el CPM
   supuesto. Identico a
   crossover/charity_gala_sponsorship.py. */
const CGS_FEE=0.14,CGS_IN_FRAME=0.34,CGS_LEGIBLE=0.58;
const CGS_ATTENTION=0.71,CGS_BENCHMARK=25;
const CGS_LADDER=[15,22,30,40,55];
function cgsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=CGS_IN_FRAME*CGS_LEGIBLE;
  const attentive=impressions*visibility*CGS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:CGS_FEE*1000/impressions,
    galaAttentiveCpm:CGS_FEE*1000/attentive};}
function analyzeCharityGalaSponsorship(impressions=30){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=cgsImplied(impressions);
  const requiredAttentive=CGS_FEE*1000/CGS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*CGS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *CGS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*CGS_ATTENTION),
    breakevenLegible:visBe/CGS_IN_FRAME,
    ladder:CGS_LADDER.map(cgsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCharityGalaSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("gala-impressions").value);
    const a=analyzeCharityGalaSponsorship(imp);
    $("val-gala-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-gala-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"gala supuesta $"
      +fmt(a.chosen.galaAttentiveCpm)+" supuesto";
    $("out-gala-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-gala-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-gala-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.galaAttentiveCpm)+" supuesto").join(" · ");
  }
  $("gala-impressions").addEventListener("input",render);
  render();
}
