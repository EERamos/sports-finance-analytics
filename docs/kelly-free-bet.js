"use strict";
/* Kelly con apuesta gratis / free bet (ola 46).
   SIMULADOR etiquetado: token supuesto $100 supuestos,
   stake supuesto no devuelto supuesto, margen supuesto
   5 % supuesto. Identico a crossover/kelly_free_bet.py. */
const KFB_TOKEN=100,KFB_EDGE=0.05,KFB_TARGET=0.70;
const KFB_LADDER=[1.5,2,3,4,6,10];
function kfbValue(odds,stakeReturned=false){
  if(!(odds>1))
    throw new Error("supuestos fuera de rango");
  const prob=(1-KFB_EDGE)/odds;
  const payout=stakeReturned?KFB_TOKEN*odds
    :KFB_TOKEN*(odds-1);
  const value=payout*prob;
  return {odds,prob,payoutIfWins:payout,
    expectedValue:value,conversion:value/KFB_TOKEN};}
function analyzeKellyFreeBet(odds=4){
  if(!(odds>1))
    throw new Error("cuota supuesta mayor que 1 supuesta");
  const denom=1-KFB_TARGET/(1-KFB_EDGE);
  return {chosen:kfbValue(odds),
    breakevenOddsForTarget:denom>0?1/denom:null,
    stakeReturnedValue:kfbValue(odds,true).expectedValue,
    ladder:KFB_LADDER.map((o)=>kfbValue(o))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyFreeBet};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const o=Number($("kfb-odds").value);
    const a=analyzeKellyFreeBet(o);
    $("val-kfb-odds").textContent="cuota supuesta "
      +fmt(o,1)+" supuesta, token supuesto $"
      +fmt(KFB_TOKEN)+" supuestos";
    $("out-kfb-main").textContent="probabilidad supuesta "
      +fmt(a.chosen.prob*100,2)+" % supuesta: valor "
      +"supuesto esperado $"+fmt(a.chosen.expectedValue,2)
      +" supuestos, conversión supuesta "
      +fmt(a.chosen.conversion*100,2)+" % supuesta";
    $("out-kfb-breakeven").textContent="cuota supuesta de "
      +"equilibrio para convertir 70 % supuesto: "
      +fmt(a.breakevenOddsForTarget,2)+" supuesta";
    $("out-kfb-share").textContent="si el stake supuesto "
      +"se devolviera supuesto valdría $"
      +fmt(a.stakeReturnedValue,2)+" supuestos brutos "
      +"supuestos: la letra chica supuesta manda";
    $("out-kfb-ladder").textContent=a.ladder.map((r)=>
      fmt(r.odds,1)+" supuesta: $"
      +fmt(r.expectedValue,2)+" supuestos").join(" · ");
  }
  $("kfb-odds").addEventListener("input",render);
  render();
}
