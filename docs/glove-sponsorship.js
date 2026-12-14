"use strict";
/* Patrocinio del guante (ola 48). ILUSTRATIVO etiquetado:
   fee supuesto $0,30 M supuestos, guante supuesto en
   cuadro supuesto 20 % supuesto, logo supuesto legible
   supuesto 50 % supuesto, atencion supuesta 50 %
   supuesta. Identico a crossover/glove_sponsorship.py. */
const GLO_FEE=0.30,GLO_IN_FRAME=0.20,GLO_LEGIBLE=0.50;
const GLO_ATTENTION=0.50,GLO_BENCHMARK=25;
const GLO_LADDER=[75,150,240,300];
function gloImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=GLO_IN_FRAME*GLO_LEGIBLE;
  const attentive=impressions*visibility*GLO_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:GLO_FEE*1000/impressions,
    gloveAttentiveCpm:GLO_FEE*1000/attentive};}
function analyzeGloveSponsorship(impressions=150){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=gloImplied(impressions);
  const requiredAttentive=GLO_FEE*1000/GLO_BENCHMARK;
  const visBe=requiredAttentive/(impressions*GLO_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *GLO_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*GLO_ATTENTION),
    breakevenLegible:visBe/GLO_IN_FRAME,
    ladder:GLO_LADDER.map(gloImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeGloveSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("glo-impressions").value);
    const a=analyzeGloveSponsorship(imp);
    $("val-glo-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-glo-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento del guante "
      +"supuesto $"+fmt(a.chosen.gloveAttentiveCpm)
      +" supuesto";
    $("out-glo-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-glo-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-glo-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.gloveAttentiveCpm)+" supuesto")
      .join(" · ");
  }
  $("glo-impressions").addEventListener("input",render);
  render();
}
