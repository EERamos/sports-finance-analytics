"use strict";
/* Patrocinio del tour del estadio / stadium tour (ola 60).
   ILUSTRATIVO etiquetado: fee supuesto $0,08 M
   supuestos, ruta supuesta en cuadro supuesto 35 %
   supuesto, logo supuesto legible supuesto 74 %
   supuesto, atencion supuesta 68 % supuesta. Identico
   a crossover/stadium_tour_sponsorship.py. */
const STS_FEE=0.08,STS_IN_FRAME=0.35,STS_LEGIBLE=0.74;
const STS_ATTENTION=0.68,STS_BENCHMARK=25;
const STS_LADDER=[8,15,22,32];
function stsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=STS_IN_FRAME*STS_LEGIBLE;
  const attentive=impressions*visibility*STS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:STS_FEE*1000/impressions,
    stadiumTourAttentiveCpm:STS_FEE*1000/attentive};}
function analyzeStadiumTourSponsorship(impressions=15){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=stsImplied(impressions);
  const requiredAttentive=STS_FEE*1000/STS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*STS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *STS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*STS_ATTENTION),
    breakevenLegible:visBe/STS_IN_FRAME,
    ladder:STS_LADDER.map(stsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeStadiumTourSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("stt-impressions").value);
    const a=analyzeStadiumTourSponsorship(imp);
    $("val-stt-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-stt-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del "
      +"tour supuesto $"
      +fmt(a.chosen.stadiumTourAttentiveCpm)+" supuesto";
    $("out-stt-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-stt-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-stt-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.stadiumTourAttentiveCpm)+" supuesto").join(" · ");
  }
  $("stt-impressions").addEventListener("input",render);
  render();
}
