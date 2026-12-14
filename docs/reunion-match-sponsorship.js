"use strict";
/* Patrocinio del partido reencuentro / reunion match
   (ola 66). ILUSTRATIVO etiquetado: fee supuesto
   $0,16 M supuestos, en cuadro supuesto 36 % supuesto,
   logo supuesto legible supuesto 60 % supuesto,
   atencion supuesta 72 % supuesta. Identico a
   crossover/reunion_match_sponsorship.py. */
const RMS_FEE=0.16,RMS_IN_FRAME=0.36,RMS_LEGIBLE=0.60;
const RMS_ATTENTION=0.72,RMS_BENCHMARK=25;
const RMS_LADDER=[28,38,48,60,75];
function rmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=RMS_IN_FRAME*RMS_LEGIBLE;
  const attentive=impressions*visibility*RMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:RMS_FEE*1000/impressions,
    reunionAttentiveCpm:RMS_FEE*1000/attentive};}
function analyzeReunionMatchSponsorship(impressions=48){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=rmsImplied(impressions);
  const requiredAttentive=RMS_FEE*1000/RMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*RMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *RMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*RMS_ATTENTION),
    breakevenLegible:visBe/RMS_IN_FRAME,
    ladder:RMS_LADDER.map(rmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeReunionMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("rms-impressions").value);
    const a=analyzeReunionMatchSponsorship(imp);
    $("val-rms-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-rms-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"reencuentro supuesto $"
      +fmt(a.chosen.reunionAttentiveCpm)+" supuesto";
    $("out-rms-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-rms-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-rms-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.reunionAttentiveCpm)+" supuesto").join(" · ");
  }
  $("rms-impressions").addEventListener("input",render);
  render();
}
