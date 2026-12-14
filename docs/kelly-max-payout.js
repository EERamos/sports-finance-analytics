"use strict";
/* Kelly con pago maximo (ola 42). SIMULADOR etiquetado:
   p supuesta 12 %, cuota supuesta 10,00, bankroll
   supuesto $10.000 supuestos, tope supuesto sobre la
   ganancia supuesta. Identico a
   crossover/kelly_max_payout.py. */
const KMP_P=0.12,KMP_ODDS=10,KMP_BANKROLL=10000;
const KMP_LADDER=[250,500,1000,2000,4000];
function kmpGrowth(f,netOdds){
  if(f<0||f>=1) return -Infinity;
  return KMP_P*Math.log(1+netOdds*f)
    +(1-KMP_P)*Math.log(1-f);}
function kmpOptimal(maxPayout){
  if(!(maxPayout>0))
    throw new Error("pago maximo supuesto positivo");
  const b=KMP_ODDS-1;
  const fStar=Math.max(0,(b*KMP_P-(1-KMP_P))/b);
  const fCap=maxPayout/(b*KMP_BANKROLL);
  const fUsed=Math.min(fStar,fCap);
  const naiveNet=fStar>0
    ?Math.min(b,maxPayout/(fStar*KMP_BANKROLL)):b;
  return {maxPayout,fStar,
    stakeStar:fStar*KMP_BANKROLL,
    profitStar:fStar*KMP_BANKROLL*b,
    fCap,stakeCap:maxPayout/b,fUsed,
    growthFree:kmpGrowth(fStar,b),
    growth:kmpGrowth(fUsed,b),
    naiveEffectiveOdds:1+naiveNet,
    naiveGrowth:kmpGrowth(fStar,naiveNet),
    binds:fCap<fStar-1e-12};}
function analyzeKellyMaxPayout(maxPayout=1000){
  const chosen=kmpOptimal(maxPayout);
  return {maxPayout,chosen,
    breakevenPayout:chosen.profitStar,
    ladder:KMP_LADDER.map(kmpOptimal)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyMaxPayout};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const cap=Number($("kmp-cap").value);
    const a=analyzeKellyMaxPayout(cap);
    $("val-kmp-cap").textContent="pago maximo supuesto $"
      +fmt(cap,0)+" supuestos";
    $("out-kmp-main").textContent="f* supuesta libre "
      +fmt(a.chosen.fStar*100)+"% supuesta ($"
      +fmt(a.chosen.stakeStar,0)+" supuestos); con tope "
      +"supuesto f supuesta "+fmt(a.chosen.fUsed*100)
      +"% supuesta ($"+fmt(a.chosen.stakeCap,0)
      +" supuestos), g supuesto "
      +fmt(a.chosen.growth*100,3)+"% supuesto contra "
      +fmt(a.chosen.growthFree*100,3)+"% supuesto libre";
    $("out-kmp-naive").textContent="ignorando el tope "
      +"supuesto la cuota supuesta efectiva cae a "
      +fmt(a.chosen.naiveEffectiveOdds)+" supuesta y g "
      +"supuesto realizado es "
      +fmt(a.chosen.naiveGrowth*100,3)+"% supuesto";
    $("out-kmp-breakeven").textContent="el tope supuesto "
      +"deja de morder desde $"+fmt(a.breakevenPayout,0)
      +" supuestos de ganancia supuesta maxima";
    $("out-kmp-ladder").textContent=a.ladder.map((r)=>
      "tope supuesto $"+fmt(r.maxPayout,0)
      +" supuestos: f supuesta "+fmt(r.fUsed*100)
      +"% supuesta, g supuesto "+fmt(r.growth*100,3)
      +"% supuesto, ingenuo supuesto "
      +fmt(r.naiveGrowth*100,3)+"% supuesto").join(" · ");
  }
  $("kmp-cap").addEventListener("input",render);
  render();
}
