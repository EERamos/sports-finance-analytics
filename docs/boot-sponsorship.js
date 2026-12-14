"use strict";
/* Patrocinio de las botas (ola 49). ILUSTRATIVO
   etiquetado: fee supuesto $0,25 M supuestos, botas
   supuestas en cuadro supuesto 15 % supuesto, logo
   supuesto legible supuesto 40 % supuesto, atencion
   supuesta 50 % supuesta. Identico a
   crossover/boot_sponsorship.py. */
const BOT_FEE=0.25,BOT_IN_FRAME=0.15,BOT_LEGIBLE=0.40;
const BOT_ATTENTION=0.50,BOT_BENCHMARK=25;
const BOT_LADDER=[100,200,333.333333,400];
function botImplied(impressions){
  if(!(impressions>0))
    throw new Error("supuestos positivos");
  const visibility=BOT_IN_FRAME*BOT_LEGIBLE;
  const attentive=impressions*visibility*BOT_ATTENTION;
  return {impressionsMillions:impressions,
    effectiveVisibility:visibility,
    attentiveMillions:attentive,
    rawCpm:BOT_FEE*1000/impressions,
    bootAttentiveCpm:BOT_FEE*1000/attentive};}
function analyzeBootSponsorship(impressions=200){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const chosen=botImplied(impressions);
  const requiredAttentive=BOT_FEE*1000/BOT_BENCHMARK;
  const visBe=requiredAttentive/(impressions*BOT_ATTENTION);
  return {chosen,
    valueAtBenchmark:chosen.attentiveMillions
      *BOT_BENCHMARK/1000,
    requiredRawMillions:requiredAttentive
      /(chosen.effectiveVisibility*BOT_ATTENTION),
    breakevenLegible:visBe/BOT_IN_FRAME,
    ladder:BOT_LADDER.map(botImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeBootSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("bot-impressions").value);
    const a=analyzeBootSponsorship(imp);
    $("val-bot-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-bot-main").textContent="visibilidad supuesta "
      +"efectiva "+fmt(a.chosen.effectiveVisibility*100,1)
      +" % supuesto; CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto, atento de las "
      +"botas supuestas $"+fmt(a.chosen.bootAttentiveCpm)
      +" supuesto";
    $("out-bot-required").textContent="valor supuesto a "
      +"la referencia supuesta $"+fmt(a.valueAtBenchmark)
      +" M supuestos; impresiones supuestas requeridas "
      +fmt(a.requiredRawMillions,1)+" M supuestas";
    $("out-bot-breakeven").textContent="legibilidad "
      +"supuesta de equilibrio "
      +fmt(a.breakevenLegible*100,1)+" % supuesto";
    $("out-bot-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: $"
      +fmt(r.bootAttentiveCpm)+" supuesto")
      .join(" · ");
  }
  $("bot-impressions").addEventListener("input",render);
  render();
}
