"use strict";
/* Kelly con odds boost (ola 48). SIMULADOR etiquetado:
   probabilidad supuesta 55 % supuesta, cuota supuesta
   2,0 supuesta, boost supuesto sobre la ganancia
   supuesta neta supuesta sin tope supuesto. Identico a
   crossover/kelly_odds_boost.py. */
const KOB_PROB=0.55,KOB_ODDS=2,KOB_TARGET=0.20;
const KOB_LADDER=[0,0.10,0.25,0.50,1.0];
function kobTerms(boost){
  if(!(boost>=0))
    throw new Error("supuestos fuera de rango");
  const b=(KOB_ODDS-1)*(1+boost);
  const ev=KOB_PROB*b-(1-KOB_PROB);
  return {boost,boostedOdds:1+b,evPerUnit:ev,
    kelly:Math.max(0,ev/b),
    breakevenProb:1/(1+b)};}
function analyzeKellyOddsBoost(boost=0.25){
  const chosen=kobTerms(boost);
  const bNeeded=(1-KOB_PROB)/(KOB_PROB-KOB_TARGET);
  return {chosen,plain:kobTerms(0),
    breakevenBoostForTarget:bNeeded/(KOB_ODDS-1)-1,
    ladder:KOB_LADDER.map(kobTerms)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyOddsBoost};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const r=Number($("kob-boost").value)/100;
    const a=analyzeKellyOddsBoost(r);
    $("val-kob-boost").textContent="boost supuesto "
      +fmt(r*100,0)+" % supuesto sobre ganancia supuesta";
    $("out-kob-main").textContent="cuota supuesta "
      +"mejorada supuesta "+fmt(a.chosen.boostedOdds)
      +" supuesta; Kelly supuesto "
      +fmt(a.chosen.kelly*100,2)+" % supuesto contra "
      +fmt(a.plain.kelly*100,2)+" % supuesto sin boost "
      +"supuesto; valor supuesto esperado supuesto "
      +fmt(a.chosen.evPerUnit,3)+" supuesto por unidad "
      +"supuesta";
    $("out-kob-breakeven").textContent="probabilidad "
      +"supuesta de equilibrio supuesto "
      +fmt(a.chosen.breakevenProb*100,2)+" % supuesta "
      +"contra "+fmt(a.plain.breakevenProb*100,2)
      +" % supuesta sin boost supuesto";
    $("out-kob-share").textContent="boost supuesto de "
      +"equilibrio para Kelly supuesto 20 % supuesto: "
      +fmt(a.breakevenBoostForTarget*100,2)
      +" % supuesto";
    $("out-kob-ladder").textContent=a.ladder.map((x)=>
      fmt(x.boost*100,0)+" % supuesto: Kelly supuesto "
      +fmt(x.kelly*100,2)+" % supuesto").join(" · ");
  }
  $("kob-boost").addEventListener("input",render);
  render();
}
