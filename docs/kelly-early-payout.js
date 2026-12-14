"use strict";
/* Kelly con pago anticipado (ola 49). SIMULADOR
   etiquetado: probabilidad supuesta 55 % supuesta, cuota
   supuesta 2,0 supuesta, rescate supuesto aditivo
   supuesto. Identico a crossover/kelly_early_payout.py. */
const KEP_PROB=0.55,KEP_ODDS=2,KEP_TARGET=0.25;
const KEP_LADDER=[0,0.025,0.05,0.075,0.10];
function kepTerms(rescue){
  if(!(rescue>=0)||KEP_PROB+rescue>1)
    throw new Error("supuestos fuera de rango");
  const pEff=KEP_PROB+rescue,b=KEP_ODDS-1;
  const ev=pEff*b-(1-pEff);
  return {rescue,probEffective:pEff,evPerUnit:ev,
    kelly:Math.max(0,ev/b),
    breakevenProb:1/KEP_ODDS-rescue};}
function analyzeKellyEarlyPayout(rescue=0.05){
  const chosen=kepTerms(rescue),b=KEP_ODDS-1;
  const pNeeded=(KEP_TARGET+1/b)/(1+1/b);
  return {chosen,plain:kepTerms(0),
    breakevenRescueForTarget:pNeeded-KEP_PROB,
    ladder:KEP_LADDER.map(kepTerms)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyEarlyPayout};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const r=Number($("kep-rescue").value)/1000;
    const a=analyzeKellyEarlyPayout(r);
    $("val-kep-rescue").textContent="rescate supuesto "
      +fmt(r*100,1)+" pp supuestos";
    $("out-kep-main").textContent="probabilidad supuesta "
      +"efectiva supuesta "
      +fmt(a.chosen.probEffective*100,1)+" % supuesta; "
      +"Kelly supuesto "+fmt(a.chosen.kelly*100,2)
      +" % supuesto contra "+fmt(a.plain.kelly*100,2)
      +" % supuesto sin pago supuesto anticipado supuesto; "
      +"valor supuesto esperado supuesto "
      +fmt(a.chosen.evPerUnit,3)+" supuesto por unidad "
      +"supuesta";
    $("out-kep-breakeven").textContent="probabilidad "
      +"supuesta de equilibrio supuesto "
      +fmt(a.chosen.breakevenProb*100,2)+" % supuesta "
      +"contra "+fmt(a.plain.breakevenProb*100,2)
      +" % supuesta sin rescate supuesto";
    $("out-kep-share").textContent="rescate supuesto de "
      +"equilibrio para Kelly supuesto 25 % supuesto: "
      +fmt(a.breakevenRescueForTarget*100,1)
      +" pp supuestos";
    $("out-kep-ladder").textContent=a.ladder.map((x)=>
      fmt(x.rescue*100,1)+" pp supuestos: Kelly supuesto "
      +fmt(x.kelly*100,2)+" % supuesto").join(" · ");
  }
  $("kep-rescue").addEventListener("input",render);
  render();
}
