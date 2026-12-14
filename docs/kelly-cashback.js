"use strict";
/* Kelly con cashback (ola 47). SIMULADOR etiquetado:
   probabilidad supuesta 55 % supuesta, cuota supuesta
   2,0 supuesta, cashback supuesto en efectivo supuesto
   sin rollover supuesto. Identico a
   crossover/kelly_cashback.py. */
const KCB_PROB=0.55,KCB_ODDS=2,KCB_TARGET=0.20;
const KCB_LADDER=[0,0.05,0.10,0.20,0.30];
function kcbTerms(cashback){
  if(!(cashback>=0&&cashback<1))
    throw new Error("supuestos fuera de rango");
  const b=KCB_ODDS-1,loss=1-cashback;
  const ev=KCB_PROB*b-(1-KCB_PROB)*loss;
  return {cashback,lossPerUnit:loss,evPerUnit:ev,
    kelly:Math.max(0,ev/(b*loss)),
    breakevenProb:loss/(b+loss)};}
function analyzeKellyCashback(cashback=0.10){
  const chosen=kcbTerms(cashback);
  const b=KCB_ODDS-1;
  const denom=(1-KCB_PROB)+KCB_TARGET*b;
  const numer=KCB_TARGET*b-KCB_PROB*b+(1-KCB_PROB);
  return {chosen,plain:kcbTerms(0),
    breakevenCashbackForTarget:numer/denom,
    ladder:KCB_LADDER.map(kcbTerms)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyCashback};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const r=Number($("kcb-rate").value)/100;
    const a=analyzeKellyCashback(r);
    $("val-kcb-rate").textContent="cashback supuesto "
      +fmt(r*100,0)+" % supuesto en efectivo supuesto";
    $("out-kcb-main").textContent="Kelly supuesto "
      +fmt(a.chosen.kelly*100,2)+" % supuesto contra "
      +fmt(a.plain.kelly*100,2)+" % supuesto sin cashback "
      +"supuesto; valor supuesto esperado supuesto "
      +fmt(a.chosen.evPerUnit,3)+" supuesto por unidad "
      +"supuesta";
    $("out-kcb-breakeven").textContent="probabilidad "
      +"supuesta de equilibrio supuesto "
      +fmt(a.chosen.breakevenProb*100,2)+" % supuesta "
      +"contra "+fmt(a.plain.breakevenProb*100,2)
      +" % supuesta sin cashback supuesto";
    $("out-kcb-share").textContent="cashback supuesto de "
      +"equilibrio para Kelly supuesto 20 % supuesto: "
      +fmt(a.breakevenCashbackForTarget*100,2)
      +" % supuesto";
    $("out-kcb-ladder").textContent=a.ladder.map((x)=>
      fmt(x.cashback*100,0)+" % supuesto: Kelly supuesto "
      +fmt(x.kelly*100,2)+" % supuesto").join(" · ");
  }
  $("kcb-rate").addEventListener("input",render);
  render();
}
