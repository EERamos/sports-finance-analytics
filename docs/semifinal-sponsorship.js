"use strict";
/* Patrocinio de la semifinal / semifinal (ola 78).
   ILUSTRATIVO etiquetado: fee supuesto $0,28 M
   supuestos, en cuadro supuesto 46 % supuesto, logo
   supuesto legible supuesto 73 % supuesto, atencion
   supuesta 80 % supuesta; el valor supuesto de llegar
   supuesto a la final supuesta no entra supuesto en
   el CPM supuesto. Identico a
   crossover/semifinal_sponsorship.py. */
const SMS_FEE=0.28,SMS_IN_FRAME=0.46,SMS_LEGIBLE=0.73;
const SMS_ATTENTION=0.80,SMS_BENCHMARK=25;
const SMS_LADDER=[22,33,44,55,66];
function smsImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=SMS_IN_FRAME*SMS_LEGIBLE;
  const attentive=impressions*visibility*SMS_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:SMS_FEE*1000/impressions,
    semifinalAttentiveCpm:SMS_FEE*1000/attentive};}
function analyzeSemifinalSponsorship(impressions=44){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=smsImplied(impressions);
  const requiredAttentive=SMS_FEE*1000/SMS_BENCHMARK;
  const visBe=requiredAttentive
    /(impressions*SMS_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *SMS_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*SMS_ATTENTION),
    breakevenLegible:visBe/SMS_IN_FRAME,
    ladder:SMS_LADDER.map(smsImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSemifinalSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("semifinal-impressions").value);
    const a=analyzeSemifinalSponsorship(imp);
    $("val-semifinal-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-semifinal-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de "
      +"semifinal supuesta $"
      +fmt(a.chosen.semifinalAttentiveCpm)+" supuesto";
    $("out-semifinal-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-semifinal-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-semifinal-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.semifinalAttentiveCpm)+" supuesto").join(" · ");
  }
  $("semifinal-impressions").addEventListener("input",render);
  render();
}
