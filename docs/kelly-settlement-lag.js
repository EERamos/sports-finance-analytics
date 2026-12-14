"use strict";
/* Kelly con rezago de liquidacion (ola 43). SIMULADOR
   etiquetado: p supuesta 55 %, cuota supuesta 2,00, una
   oportunidad supuesta diaria supuesta, stake supuesto
   bloqueado el rezago supuesto. Identico a
   crossover/kelly_settlement_lag.py. */
const KSL_P=0.55,KSL_ODDS=2;
const KSL_LADDER=[1,7,10,14,30];
function kslGrowth(f){
  if(f<0||f>=1) return -Infinity;
  const b=KSL_ODDS-1;
  return KSL_P*Math.log(1+b*f)
    +(1-KSL_P)*Math.log(1-f);}
function kslOptimal(lagDays){
  if(!Number.isInteger(lagDays)||lagDays<1)
    throw new Error("rezago supuesto positivo");
  const b=KSL_ODDS-1;
  const fStar=Math.max(0,(b*KSL_P-(1-KSL_P))/b);
  const fCap=1/lagDays;
  const fUsed=Math.min(fStar,fCap);
  return {lagDays,fStar,fCap,fUsed,
    lockedFree:fStar*lagDays,
    lockedUsed:fUsed*lagDays,
    growthFree:kslGrowth(fStar),
    growth:kslGrowth(fUsed),
    binds:fCap<fStar-1e-12};}
function analyzeKellySettlementLag(lagDays=14){
  const chosen=kslOptimal(lagDays);
  return {lagDays,chosen,
    breakevenLag:1/chosen.fStar,
    ladder:KSL_LADDER.map(kslOptimal)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellySettlementLag};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const lag=Number($("ksl-lag").value);
    const a=analyzeKellySettlementLag(lag);
    $("val-ksl-lag").textContent="rezago supuesto "
      +fmt(lag,0)+" días supuestos";
    $("out-ksl-main").textContent="f* supuesta libre "
      +fmt(a.chosen.fStar*100)+"% supuesta bloquearía "
      +fmt(a.chosen.lockedFree*100,0)+"% supuesto; con "
      +"tope supuesto f supuesta "
      +fmt(a.chosen.fUsed*100)+"% supuesta, g supuesto "
      +fmt(a.chosen.growth*100,3)+"% supuesto contra "
      +fmt(a.chosen.growthFree*100,3)+"% supuesto libre";
    $("out-ksl-locked").textContent="capital supuesto "
      +"bloqueado en estado estacionario supuesto: "
      +fmt(a.chosen.lockedUsed*100,0)+"% supuesto del "
      +"bankroll supuesto";
    $("out-ksl-breakeven").textContent="el rezago "
      +"supuesto empieza a morder desde "
      +fmt(a.breakevenLag,0)+" días supuestos";
    $("out-ksl-ladder").textContent=a.ladder.map((r)=>
      "rezago supuesto "+r.lagDays+" días supuestos: f "
      +"supuesta "+fmt(r.fUsed*100)+"% supuesta, g "
      +"supuesto "+fmt(r.growth*100,3)+"% supuesto")
      .join(" · ");
  }
  $("ksl-lag").addEventListener("input",render);
  render();
}
