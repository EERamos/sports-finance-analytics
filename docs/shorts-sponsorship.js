"use strict";
/* Patrocinio de shorts (ola 44). ILUSTRATIVO etiquetado:
   fee supuesto $0,6 M supuestos, plano abierto supuesto
   70 % supuesto con visibilidad supuesta 15 % supuesto,
   primer plano supuesto 30 % supuesto con 60 %
   supuesto, atencion supuesta 55 % supuesta. Identico a
   crossover/shorts_sponsorship.py. */
const SH_FEE=0.6,SH_WIDE_SHARE=0.70,SH_WIDE_VIS=0.15;
const SH_CLOSE_VIS=0.60,SH_ATTENTION=0.55;
const SH_BENCHMARK=25,SH_LADDER=[75,150,225,300];
function shBlended(){
  return SH_WIDE_SHARE*SH_WIDE_VIS
    +(1-SH_WIDE_SHARE)*SH_CLOSE_VIS;}
function shImplied(impressions){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const blended=shBlended();
  const attentive=impressions*blended*SH_ATTENTION;
  return {fee:SH_FEE,impressionsMillions:impressions,
    blendedVisibility:blended,
    attentiveMillions:attentive,
    rawCpm:SH_FEE*1000/impressions,
    stateAttentiveCpm:SH_FEE*1000/attentive};}
function analyzeShortsSponsorship(impressions=150){
  const chosen=shImplied(impressions);
  const requiredAttentive=SH_FEE*1000/SH_BENCHMARK;
  const requiredRaw=requiredAttentive
    /(chosen.blendedVisibility*SH_ATTENTION);
  const visBe=requiredAttentive
    /(impressions*SH_ATTENTION);
  return {chosen,benchmarkCpm:SH_BENCHMARK,
    valueAtBenchmark:chosen.attentiveMillions
      *SH_BENCHMARK/1000,
    requiredRawMillions:requiredRaw,
    breakevenVisibility:visBe,
    breakevenCloseShare:(visBe-SH_WIDE_VIS)
      /(SH_CLOSE_VIS-SH_WIDE_VIS),
    ladder:SH_LADDER.map(shImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeShortsSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("sh-impressions").value);
    const a=analyzeShortsSponsorship(imp);
    $("val-sh-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-sh-main").textContent="CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto; visibilidad "
      +"supuesta mezclada por estado supuesto "
      +fmt(a.chosen.blendedVisibility*100,1)+"% supuesto, "
      +"CPM supuesto atento por estado supuesto $"
      +fmt(a.chosen.stateAttentiveCpm)+" supuesto contra "
      +"referencia supuesta $"+fmt(a.benchmarkCpm,0)
      +" supuesto";
    $("out-sh-required").textContent="valor supuesto a "
      +"la referencia supuesta $"
      +fmt(a.valueAtBenchmark)+" M supuestos; harían "
      +"falta "+fmt(a.requiredRawMillions,1)+" M de "
      +"impresiones supuestas crudas";
    $("out-sh-breakeven").textContent="el primer plano "
      +"supuesto de equilibrio es "
      +fmt(a.breakevenCloseShare*100,1)+"% supuesto del "
      +"tiempo supuesto";
    $("out-sh-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: CPM "
      +"supuesto atento $"+fmt(r.stateAttentiveCpm)
      +" supuesto").join(" · ");
  }
  $("sh-impressions").addEventListener("input",render);
  render();
}
