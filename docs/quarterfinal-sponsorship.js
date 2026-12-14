"use strict";
/* Patrocinio de los cuartos de final / quarterfinal
   (ola 79). ILUSTRATIVO etiquetado: fee supuesto
   $0,24 M supuestos, en cuadro supuesto 44 % supuesto,
   logo supuesto legible supuesto 71 % supuesto,
   atencion supuesta 79 % supuesta; el valor supuesto
   de avanzar supuesto a semifinales supuestas no
   entra supuesto en el CPM supuesto. Identico a
   crossover/quarterfinal_sponsorship.py. */
const QFS_FEE=0.24,QFS_IN_FRAME=0.44,QFS_LEGIBLE=0.71;
const QFS_ATTENTION=0.79,QFS_BENCHMARK=25;
const QFS_LADDER=[19,28.5,38,47.5,57];
function qfsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=QFS_IN_FRAME*QFS_LEGIBLE;
  const attentive=impressions*visibility*QFS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:QFS_FEE*1000/impressions,
    quarterfinalAttentiveCpm:QFS_FEE*1000/attentive};}
function analyzeQuarterfinalSponsorship(impressions=38){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=qfsImplied(impressions);
  const requiredAttentive=QFS_FEE*1000/QFS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*QFS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *QFS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*QFS_ATTENTION),
    breakevenLegible:visBe/QFS_IN_FRAME,
    ladder:QFS_LADDER.map(qfsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeQuarterfinalSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("quarterfinal-impressions").value);
    const a=analyzeQuarterfinalSponsorship(imp);
    $("val-quarterfinal-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-quarterfinal-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"cuartos supuestos $"
      +fmt(a.chosen.quarterfinalAttentiveCpm)+" supuesto";
    $("out-quarterfinal-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-quarterfinal-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-quarterfinal-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.quarterfinalAttentiveCpm)+" supuesto").join(" · ");
  }
  $("quarterfinal-impressions").addEventListener("input",render);
  render();
}
