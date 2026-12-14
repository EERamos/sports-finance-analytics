"use strict";
/* Patrocinio del banquillo / dugout (ola 56). ILUSTRATIVO
   etiquetado: fee supuesto $0,85 M supuestos, banquillo
   supuesto en cuadro supuesto 18 % supuesto, logo
   supuesto legible supuesto 55 % supuesto, atencion
   supuesta 40 % supuesta. Identico a
   crossover/dugout_bench_sponsorship.py. */
const DBS_FEE=0.85,DBS_IN_FRAME=0.18,DBS_LEGIBLE=0.55;
const DBS_ATTENTION=0.40,DBS_BENCHMARK=25;
const DBS_LADDER=[300,600,900,1200];
function dbsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=DBS_IN_FRAME*DBS_LEGIBLE;
  const attentive=impressions*visibility*DBS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:DBS_FEE*1000/impressions,
    dugoutAttentiveCpm:DBS_FEE*1000/attentive};}
function analyzeDugoutBenchSponsorship(impressions=600){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=dbsImplied(impressions);
  const requiredAttentive=DBS_FEE*1000/DBS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*DBS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *DBS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*DBS_ATTENTION),
    breakevenLegible:visBe/DBS_IN_FRAME,
    ladder:DBS_LADDER.map(dbsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeDugoutBenchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("dbs-impressions").value);
    const a=analyzeDugoutBenchSponsorship(imp);
    $("val-dbs-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-dbs-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del "
      +"banquillo supuesto $"
      +fmt(a.chosen.dugoutAttentiveCpm)+" supuesto";
    $("out-dbs-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-dbs-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-dbs-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.dugoutAttentiveCpm)+" supuesto").join(" · ");
  }
  $("dbs-impressions").addEventListener("input",render);
  render();
}
