"use strict";
/* Patrocinio de la mascota (ola 53). ILUSTRATIVO
   etiquetado: fee supuesto $0,45 M supuestos, mascota
   supuesta en cuadro supuesto 12 % supuesto, logo
   supuesto legible supuesto 60 % supuesto, atencion
   supuesta 55 % supuesta. Identico a
   crossover/mascot_sponsorship.py. */
const MAS_FEE=0.45,MAS_IN_FRAME=0.12,MAS_LEGIBLE=0.60;
const MAS_ATTENTION=0.55,MAS_BENCHMARK=25;
const MAS_LADDER=[250,500,750,1000];
function masImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=MAS_IN_FRAME*MAS_LEGIBLE;
  const attentive=impressions*visibility*MAS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:MAS_FEE*1000/impressions,
    mascotAttentiveCpm:MAS_FEE*1000/attentive};}
function analyzeMascotSponsorship(impressions=500){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=masImplied(impressions);
  const requiredAttentive=MAS_FEE*1000/MAS_BENCHMARK;
  const visBe=requiredAttentive/(impressions*MAS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *MAS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*MAS_ATTENTION),
    breakevenLegible:visBe/MAS_IN_FRAME,
    ladder:MAS_LADDER.map(masImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeMascotSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("mas-impressions").value);
    const a=analyzeMascotSponsorship(imp);
    $("val-mas-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-mas-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de la "
      +"mascota supuesta $"
      +fmt(a.chosen.mascotAttentiveCpm)+" supuesto";
    $("out-mas-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-mas-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-mas-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.mascotAttentiveCpm)+" supuesto")
      .join(" · ");
  }
  $("mas-impressions").addEventListener("input",render);
  render();
}
