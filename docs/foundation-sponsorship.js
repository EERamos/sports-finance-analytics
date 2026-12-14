"use strict";
/* Patrocinio de la fundacion / foundation sponsorship
   (ola 62). ILUSTRATIVO etiquetado: fee supuesto
   $0,15 M supuestos, en cuadro supuesto 30 % supuesto,
   logo supuesto legible supuesto 55 % supuesto,
   atencion supuesta 68 % supuesta. Identico a
   crossover/foundation_sponsorship.py. */
const FDS_FEE=0.15,FDS_IN_FRAME=0.30,FDS_LEGIBLE=0.55;
const FDS_ATTENTION=0.68,FDS_BENCHMARK=25;
const FDS_LADDER=[25,35,45,55,65];
function fdsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=FDS_IN_FRAME*FDS_LEGIBLE;
  const attentive=impressions*visibility*FDS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:FDS_FEE*1000/impressions,
    foundationAttentiveCpm:FDS_FEE*1000/attentive};}
function analyzeFoundationSponsorship(impressions=45){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=fdsImplied(impressions);
  const requiredAttentive=FDS_FEE*1000/FDS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*FDS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *FDS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*FDS_ATTENTION),
    breakevenLegible:visBe/FDS_IN_FRAME,
    ladder:FDS_LADDER.map(fdsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeFoundationSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("fds-impressions").value);
    const a=analyzeFoundationSponsorship(imp);
    $("val-fds-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-fds-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de la "
      +"fundacion supuesta $"
      +fmt(a.chosen.foundationAttentiveCpm)+" supuesto";
    $("out-fds-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-fds-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-fds-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.foundationAttentiveCpm)+" supuesto").join(" · ");
  }
  $("fds-impressions").addEventListener("input",render);
  render();
}
