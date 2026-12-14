"use strict";
/* Patrocinio del brazalete de capitan (ola 51).
   ILUSTRATIVO etiquetado: fee supuesto $0,60 M
   supuestos, brazalete supuesto en cuadro supuesto
   25 % supuesto, logo supuesto legible supuesto 50 %
   supuesto, atencion supuesta 45 % supuesta. Identico
   a crossover/captain_armband_sponsorship.py. */
const CAS_FEE=0.60,CAS_IN_FRAME=0.25,CAS_LEGIBLE=0.50;
const CAS_ATTENTION=0.45,CAS_BENCHMARK=25;
const CAS_LADDER=[150,300,450,600];
function casImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=CAS_IN_FRAME*CAS_LEGIBLE;
  const attentive=impressions*visibility*CAS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:CAS_FEE*1000/impressions,
    armbandAttentiveCpm:CAS_FEE*1000/attentive};}
function analyzeCaptainArmbandSponsorship(impressions=300){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=casImplied(impressions);
  const requiredAttentive=CAS_FEE*1000/CAS_BENCHMARK;
  const visBe=requiredAttentive/(impressions*CAS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *CAS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*CAS_ATTENTION),
    breakevenLegible:visBe/CAS_IN_FRAME,
    ladder:CAS_LADDER.map(casImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCaptainArmbandSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("cas-impressions").value);
    const a=analyzeCaptainArmbandSponsorship(imp);
    $("val-cas-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-cas-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del "
      +"brazalete supuesto $"
      +fmt(a.chosen.armbandAttentiveCpm)+" supuesto";
    $("out-cas-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-cas-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-cas-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.armbandAttentiveCpm)+" supuesto")
      .join(" · ");
  }
  $("cas-impressions").addEventListener("input",render);
  render();
}
