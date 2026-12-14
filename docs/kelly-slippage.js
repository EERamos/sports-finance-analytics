"use strict";
/* Kelly con slippage de ejecucion (ola 41).
   SIMULADOR etiquetado: p supuesta 55 %, cuota cotizada
   supuesta 2,00, slippage supuesto sobre la cuota neta
   supuesta. Identico a crossover/kelly_slippage.py. */
const KS_P=0.55,KS_QUOTED=2.0;
const KS_LADDER=[0,0.01,0.02,0.05,0.10,0.15];
function ksEffective(slippage){
  if(!(slippage>=0&&slippage<1))
    throw new Error("slippage supuesto en [0,1)");
  return 1+(KS_QUOTED-1)*(1-slippage);}
function ksGrowth(f,slippage){
  const b=ksEffective(slippage)-1;
  if(f<0||f>=1) return -Infinity;
  return KS_P*Math.log(1+b*f)
    +(1-KS_P)*Math.log(1-f);}
function ksOptimal(slippage){
  const b=ksEffective(slippage)-1;
  const fStar=Math.max(0,(b*KS_P-(1-KS_P))/b);
  const naiveF=Math.max(0,
    ((KS_QUOTED-1)*KS_P-(1-KS_P))/(KS_QUOTED-1));
  return {slippage,effectiveOdds:ksEffective(slippage),
    edge:KS_P*ksEffective(slippage)-1,fStar,
    growth:ksGrowth(fStar,slippage),naiveF,
    naiveGrowth:ksGrowth(naiveF,slippage)};}
function analyzeKellySlippage(slippage=0.02){
  return {slippage,chosen:ksOptimal(slippage),
    noSlippage:ksOptimal(0),
    ladder:KS_LADDER.map(ksOptimal),
    breakevenSlippage:1-(1-KS_P)/(KS_P*(KS_QUOTED-1))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellySlippage};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const bps=Number($("ks-bps").value);
    const a=analyzeKellySlippage(bps/10000);
    $("val-ks-bps").textContent="slippage supuesto "
      +fmt(bps,0)+" pb supuestos";
    $("out-ks-main").textContent="cuota efectiva "
      +"supuesta "+fmt(a.chosen.effectiveOdds)
      +" supuesta: f* supuesta "
      +fmt(a.chosen.fStar*100)+"% supuesta, g supuesto "
      +fmt(a.chosen.growth*100,3)
      +"% supuesto/apuesta supuesta";
    $("out-ks-naive").textContent="dimensionando con "
      +"la cotizada supuesta (f supuesto "
      +fmt(a.chosen.naiveF*100)+"% supuesto): g supuesto "
      +"realizado "+fmt(a.chosen.naiveGrowth*100,3)
      +"% supuesto; slippage supuesto que mata la "
      +"ventaja supuesta: "
      +fmt(a.breakevenSlippage*100)+"% supuesto";
    $("out-ks-none").textContent="sin slippage "
      +"supuesto: f* supuesta "
      +fmt(a.noSlippage.fStar*100)+"% supuesta, "
      +"g supuesto "+fmt(a.noSlippage.growth*100,3)
      +"% supuesto/apuesta supuesta";
    $("out-ks-ladder").textContent=a.ladder.map((r)=>
      "s supuesto "+fmt(r.slippage*100,0)+"% supuesto: "
      +"f* supuesta "+fmt(r.fStar*100)+"% supuesta, "
      +"g supuesto "+fmt(r.growth*100,3)+"% supuesto, "
      +"ingenuo supuesto "+fmt(r.naiveGrowth*100,3)
      +"% supuesto").join(" · ");
  }
  $("ks-bps").addEventListener("input",render);
  render();
}
