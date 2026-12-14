"use strict";
/* Patrocinio del equipo de baile / porras (ola 54).
   ILUSTRATIVO etiquetado: fee supuesto $0,30 M
   supuestos, grupo supuesto en cuadro supuesto 20 %
   supuesto, logo supuesto legible supuesto 45 %
   supuesto, atencion supuesta 65 % supuesta. Identico
   a crossover/dance_cheer_sponsorship.py. */
const DCS_FEE=0.30,DCS_IN_FRAME=0.20,DCS_LEGIBLE=0.45;
const DCS_ATTENTION=0.65,DCS_BENCHMARK=25;
const DCS_LADDER=[200,400,600,800];
function dcsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=DCS_IN_FRAME*DCS_LEGIBLE;
  const attentive=impressions*visibility*DCS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:DCS_FEE*1000/impressions,
    danceAttentiveCpm:DCS_FEE*1000/attentive};}
function analyzeDanceCheerSponsorship(impressions=400){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=dcsImplied(impressions);
  const requiredAttentive=DCS_FEE*1000/DCS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*DCS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *DCS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*DCS_ATTENTION),
    breakevenLegible:visBe/DCS_IN_FRAME,
    ladder:DCS_LADDER.map(dcsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeDanceCheerSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("dcs-impressions").value);
    const a=analyzeDanceCheerSponsorship(imp);
    $("val-dcs-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-dcs-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del baile "
      +"supuesto $"+fmt(a.chosen.danceAttentiveCpm)
      +" supuesto";
    $("out-dcs-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-dcs-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-dcs-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.danceAttentiveCpm)+" supuesto").join(" · ");
  }
  $("dcs-impressions").addEventListener("input",render);
  render();
}
