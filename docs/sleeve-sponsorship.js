"use strict";
/* Patrocinio de manga (ola 43). ILUSTRATIVO etiquetado:
   fee supuesto $0,9 M supuestos, visibilidad supuesta
   izquierda 40 % supuesto, derecha 25 % supuesto, ambas
   10 % supuesto, atencion supuesta 65 % supuesta.
   Identico a crossover/sleeve_sponsorship.py. */
const SS_FEE=0.9,SS_LEFT=0.40,SS_RIGHT=0.25,SS_BOTH=0.10;
const SS_ATTENTION=0.65,SS_BENCHMARK=25;
const SS_LADDER=[60,120,180,240];
function ssImplied(impressions){
  if(!(impressions>0))
    throw new Error("impresiones supuestas positivas");
  const union=SS_LEFT+SS_RIGHT-SS_BOTH;
  const attentive=impressions*union*SS_ATTENTION;
  return {fee:SS_FEE,impressionsMillions:impressions,
    unionVisibility:union,
    summedVisibility:SS_LEFT+SS_RIGHT,
    attentiveMillions:attentive,
    rawCpm:SS_FEE*1000/impressions,
    unionAttentiveCpm:SS_FEE*1000/attentive};}
function analyzeSleeveSponsorship(impressions=120){
  const chosen=ssImplied(impressions);
  const requiredRaw=(SS_FEE*1000/SS_BENCHMARK)
    /(chosen.unionVisibility*SS_ATTENTION);
  return {chosen,benchmarkCpm:SS_BENCHMARK,
    valueAtBenchmark:chosen.attentiveMillions
      *SS_BENCHMARK/1000,
    requiredRawMillions:requiredRaw,
    separateOverstatement:(SS_LEFT+SS_RIGHT)
      /chosen.unionVisibility-1,
    ladder:SS_LADDER.map(ssImplied)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSleeveSponsorship};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const imp=Number($("ss-impressions").value);
    const a=analyzeSleeveSponsorship(imp);
    $("val-ss-impressions").textContent=fmt(imp,0)
      +" M de impresiones supuestas";
    $("out-ss-main").textContent="CPM supuesto crudo $"
      +fmt(a.chosen.rawCpm)+" supuesto; union supuesta "
      +fmt(a.chosen.unionVisibility*100,0)+"% supuesto "
      +"(no "+fmt(a.chosen.summedVisibility*100,0)
      +"% supuesto sumando), CPM supuesto union atento $"
      +fmt(a.chosen.unionAttentiveCpm)+" supuesto contra "
      +"referencia supuesta $"+fmt(a.benchmarkCpm,0)
      +" supuesto";
    $("out-ss-required").textContent="valor supuesto a "
      +"la referencia supuesta $"
      +fmt(a.valueAtBenchmark)+" M supuestos; bastarían "
      +fmt(a.requiredRawMillions,1)+" M de impresiones "
      +"supuestas crudas";
    $("out-ss-separate").textContent="vender las mangas "
      +"supuestas por separado sumando visibilidades "
      +"supuestas sobrevalora el inventario supuesto "
      +fmt(a.separateOverstatement*100,1)+"% supuesto";
    $("out-ss-ladder").textContent=a.ladder.map((r)=>
      fmt(r.impressionsMillions,0)+" M supuestas: CPM "
      +"supuesto union atento $"
      +fmt(r.unionAttentiveCpm)+" supuesto").join(" · ");
  }
  $("ss-impressions").addEventListener("input",render);
  render();
}
