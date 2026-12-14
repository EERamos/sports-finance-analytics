"use strict";
/* Patrocinio del partido de exalumnos / alumni match
   (ola 70). ILUSTRATIVO etiquetado: fee supuesto
   $0,13 M supuestos, en cuadro supuesto 33 % supuesto,
   logo supuesto legible supuesto 58 % supuesto,
   atencion supuesta 64 % supuesta. Identico a
   crossover/alumni_match_sponsorship.py. */
const ALMS_FEE=0.13,ALMS_IN_FRAME=0.33,ALMS_LEGIBLE=0.58;
const ALMS_ATTENTION=0.64,ALMS_BENCHMARK=25;
const ALMS_LADDER=[20,27,34,44,56];
function almsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=ALMS_IN_FRAME*ALMS_LEGIBLE;
  const attentive=impressions*visibility*ALMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:ALMS_FEE*1000/impressions,
    alumniAttentiveCpm:ALMS_FEE*1000/attentive};}
function analyzeAlumniMatchSponsorship(impressions=34){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=almsImplied(impressions);
  const requiredAttentive=ALMS_FEE*1000/ALMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*ALMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *ALMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*ALMS_ATTENTION),
    breakevenLegible:visBe/ALMS_IN_FRAME,
    ladder:ALMS_LADDER.map(almsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeAlumniMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("alum-impressions").value);
    const a=analyzeAlumniMatchSponsorship(imp);
    $("val-alum-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-alum-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"exalumnos supuesto $"
      +fmt(a.chosen.alumniAttentiveCpm)+" supuesto";
    $("out-alum-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-alum-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-alum-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.alumniAttentiveCpm)+" supuesto").join(" · ");
  }
  $("alum-impressions").addEventListener("input",render);
  render();
}
