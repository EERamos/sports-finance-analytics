"use strict";
/* Patrocinio del fondo de medios/backdrop (ola 58).
   ILUSTRATIVO etiquetado: fee supuesto $0,42 M
   supuestos, fondo supuesto en cuadro supuesto 68 %
   supuesto, logo supuesto legible supuesto 55 %
   supuesto, atencion supuesta 50 % supuesta. Identico
   a crossover/media_backdrop_sponsorship.py. */
const MBS_FEE=0.42,MBS_IN_FRAME=0.68,MBS_LEGIBLE=0.55;
const MBS_ATTENTION=0.50,MBS_BENCHMARK=25;
const MBS_LADDER=[45,90,135,180];
function mbsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=MBS_IN_FRAME*MBS_LEGIBLE;
  const attentive=impressions*visibility*MBS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:MBS_FEE*1000/impressions,
    backdropAttentiveCpm:MBS_FEE*1000/attentive};}
function analyzeMediaBackdropSponsorship(impressions=90){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=mbsImplied(impressions);
  const requiredAttentive=MBS_FEE*1000/MBS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*MBS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *MBS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*MBS_ATTENTION),
    breakevenLegible:visBe/MBS_IN_FRAME,
    ladder:MBS_LADDER.map(mbsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeMediaBackdropSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("mbs-impressions").value);
    const a=analyzeMediaBackdropSponsorship(imp);
    $("val-mbs-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-mbs-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del "
      +"fondo supuesto $"
      +fmt(a.chosen.backdropAttentiveCpm)+" supuesto";
    $("out-mbs-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-mbs-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-mbs-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.backdropAttentiveCpm)+" supuesto").join(" · ");
  }
  $("mbs-impressions").addEventListener("input",render);
  render();
}
