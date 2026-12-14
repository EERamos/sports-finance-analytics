"use strict";
/* Patrocinio de la fase de grupos / group stage
   (ola 80). ILUSTRATIVO etiquetado: fee supuesto
   $0,26 M supuestos, en cuadro supuesto 41 % supuesto,
   logo supuesto legible supuesto 70 % supuesto,
   atencion supuesta 77 % supuesta; el valor supuesto
   de clasificar supuesto no entra supuesto en el CPM
   supuesto. Identico a
   crossover/group_stage_sponsorship.py. */
const GSS_FEE=0.26,GSS_IN_FRAME=0.41,GSS_LEGIBLE=0.70;
const GSS_ATTENTION=0.77,GSS_BENCHMARK=25;
const GSS_LADDER=[29,43.5,58,72.5,87];
function gssImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=GSS_IN_FRAME*GSS_LEGIBLE;
  const attentive=impressions*visibility*GSS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:GSS_FEE*1000/impressions,
    groupStageAttentiveCpm:GSS_FEE*1000/attentive};}
function analyzeGroupStageSponsorship(impressions=58){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=gssImplied(impressions);
  const requiredAttentive=GSS_FEE*1000/GSS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*GSS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *GSS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*GSS_ATTENTION),
    breakevenLegible:visBe/GSS_IN_FRAME,
    ladder:GSS_LADDER.map(gssImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeGroupStageSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("groupstage-impressions").value);
    const a=analyzeGroupStageSponsorship(imp);
    $("val-groupstage-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-groupstage-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de fase "
      +"supuesta de grupos supuestos $"
      +fmt(a.chosen.groupStageAttentiveCpm)+" supuesto";
    $("out-groupstage-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-groupstage-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-groupstage-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.groupStageAttentiveCpm)+" supuesto").join(" · ");
  }
  $("groupstage-impressions").addEventListener("input",render);
  render();
}
