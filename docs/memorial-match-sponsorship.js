"use strict";
/* Patrocinio del partido memorial / memorial match
   (ola 72). ILUSTRATIVO etiquetado: fee supuesto
   $0,09 M supuestos, en cuadro supuesto 28 % supuesto,
   logo supuesto legible supuesto 52 % supuesto,
   atencion supuesta 66 % supuesta; el valor supuesto
   conmemorativo supuesto no entra supuesto en el CPM
   supuesto. Identico a
   crossover/memorial_match_sponsorship.py. */
const MMS_FEE=0.09,MMS_IN_FRAME=0.28,MMS_LEGIBLE=0.52;
const MMS_ATTENTION=0.66,MMS_BENCHMARK=25;
const MMS_LADDER=[12,18,24,32,42];
function mmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=MMS_IN_FRAME*MMS_LEGIBLE;
  const attentive=impressions*visibility*MMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:MMS_FEE*1000/impressions,
    memorialAttentiveCpm:MMS_FEE*1000/attentive};}
function analyzeMemorialMatchSponsorship(impressions=24){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=mmsImplied(impressions);
  const requiredAttentive=MMS_FEE*1000/MMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*MMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *MMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*MMS_ATTENTION),
    breakevenLegible:visBe/MMS_IN_FRAME,
    ladder:MMS_LADDER.map(mmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeMemorialMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("mem-impressions").value);
    const a=analyzeMemorialMatchSponsorship(imp);
    $("val-mem-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-mem-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"memorial supuesto $"
      +fmt(a.chosen.memorialAttentiveCpm)+" supuesto";
    $("out-mem-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-mem-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-mem-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.memorialAttentiveCpm)+" supuesto").join(" · ");
  }
  $("mem-impressions").addEventListener("input",render);
  render();
}
