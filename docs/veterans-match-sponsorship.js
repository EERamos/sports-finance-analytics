"use strict";
/* Patrocinio del partido de veteranos / veterans match
   (ola 71). ILUSTRATIVO etiquetado: fee supuesto
   $0,11 M supuestos, en cuadro supuesto 31 % supuesto,
   logo supuesto legible supuesto 55 % supuesto,
   atencion supuesta 62 % supuesta. Identico a
   crossover/veterans_match_sponsorship.py. */
const VMS_FEE=0.11,VMS_IN_FRAME=0.31,VMS_LEGIBLE=0.55;
const VMS_ATTENTION=0.62,VMS_BENCHMARK=25;
const VMS_LADDER=[16,22,29,38,48];
function vmsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=VMS_IN_FRAME*VMS_LEGIBLE;
  const attentive=impressions*visibility*VMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:VMS_FEE*1000/impressions,
    veteransAttentiveCpm:VMS_FEE*1000/attentive};}
function analyzeVeteransMatchSponsorship(impressions=29){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=vmsImplied(impressions);
  const requiredAttentive=VMS_FEE*1000/VMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*VMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *VMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*VMS_ATTENTION),
    breakevenLegible:visBe/VMS_IN_FRAME,
    ladder:VMS_LADDER.map(vmsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeVeteransMatchSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("vet-impressions").value);
    const a=analyzeVeteransMatchSponsorship(imp);
    $("val-vet-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-vet-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"veteranos supuesto $"
      +fmt(a.chosen.veteransAttentiveCpm)+" supuesto";
    $("out-vet-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-vet-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-vet-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.veteransAttentiveCpm)+" supuesto").join(" · ");
  }
  $("vet-impressions").addEventListener("input",render);
  render();
}
