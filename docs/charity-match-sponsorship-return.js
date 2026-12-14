"use strict";
/* Patrocinio del partido benefico de vuelta / charity
   match return fixture (ola 83). ILUSTRATIVO
   etiquetado: fee supuesto $0,18 M supuestos, en
   cuadro supuesto 36 % supuesto, logo supuesto
   legible supuesto 64 % supuesto, atencion supuesta
   70 % supuesta; distinto de la gala supuesta
   benefica supuesta (ola 73) y del partido supuesto
   benefico supuesto (ola 63); recaudacion supuesta
   fuera del CPM supuesto. Identico a
   crossover/charity_match_sponsorship_return.py. */
const CMSR_FEE=0.18,CMSR_IN_FRAME=0.36,CMSR_LEGIBLE=0.64;
const CMSR_ATTENTION=0.70,CMSR_BENCHMARK=25;
const CMSR_LADDER=[24,36,48,60,72];
function cmsrImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=CMSR_IN_FRAME*CMSR_LEGIBLE;
  const attentive=impressions*visibility*CMSR_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:CMSR_FEE*1000/impressions,
    charityMatchReturnAttentiveCpm:CMSR_FEE*1000/attentive};}
function analyzeCharityMatchSponsorshipReturn(impressions=48){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=cmsrImplied(impressions);
  const requiredAttentive=CMSR_FEE*1000/CMSR_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*CMSR_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *CMSR_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*CMSR_ATTENTION),
    breakevenLegible:visBe/CMSR_IN_FRAME,
    ladder:CMSR_LADDER.map(cmsrImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCharityMatchSponsorshipReturn};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("charityreturn-impressions").value);
    const a=analyzeCharityMatchSponsorshipReturn(imp);
    $("val-charityreturn-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-charityreturn-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de partido "
      +"supuesto benefico supuesto de vuelta supuesta $"
      +fmt(a.chosen.charityMatchReturnAttentiveCpm)+" supuesto";
    $("out-charityreturn-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-charityreturn-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-charityreturn-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.charityMatchReturnAttentiveCpm)+" supuesto").join(" · ");
  }
  $("charityreturn-impressions").addEventListener("input",render);
  render();
}
