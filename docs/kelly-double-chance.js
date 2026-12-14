"use strict";
/* Kelly doble oportunidad / draw-no-bet (ola 51).
   SIMULADOR etiquetado: vista supuesta 1X2 local
   supuesto 45 % supuesto, empate supuesto 28 %
   supuesto; cuotas supuestas 2,30/1,40/1,70
   supuestas. Identico a
   crossover/kelly_double_chance.py. */
const KDC_DRAW=0.28;
const KDC_ODDS={home:2.30,doubleChance:1.40,drawNoBet:1.70};
const KDC_LADDER=[0.35,0.40,0.45,0.50,0.55];
function kdcPackage(probWin,probPush,probLose,odds){
  if(!(probWin>0&&probWin<1)||probPush<0||!(probLose>0)
      ||!(odds>1)
      ||Math.abs(probWin+probPush+probLose-1)>1e-9)
    throw new Error("supuestos fuera de rango");
  const b=odds-1,ev=probWin*b-probLose;
  return {probWin,probPush,probLose,odds,evPerUnit:ev,
    kelly:Math.max(0,ev/(b*(1-probPush))),
    breakevenOdds:1+probLose/probWin};}
function kdcPackages(probHome){
  if(!(probHome>0&&probHome<1)
      ||probHome+KDC_DRAW>=1)
    throw new Error("supuestos fuera de rango");
  const probAway=1-probHome-KDC_DRAW;
  return {probHome,probDraw:KDC_DRAW,probAway,
    home:kdcPackage(probHome,0,KDC_DRAW+probAway,
      KDC_ODDS.home),
    doubleChance:kdcPackage(probHome+KDC_DRAW,0,
      probAway,KDC_ODDS.doubleChance),
    drawNoBet:kdcPackage(probHome,KDC_DRAW,probAway,
      KDC_ODDS.drawNoBet)};}
function analyzeKellyDoubleChance(probHome=0.45){
  return {chosen:kdcPackages(probHome),
    ladder:KDC_LADDER.map((p)=>({probHome:p,
      ...kdcPackages(p)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyDoubleChance};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const p=Number($("kdc-home").value)/1000;
    const a=analyzeKellyDoubleChance(p),c=a.chosen;
    $("val-kdc-home").textContent="local supuesto "
      +fmt(p*100,1)+" % supuesto";
    $("out-kdc-main").textContent="local supuesto "
      +fmt(c.probHome*100,1)+" % supuesto, empate "
      +"supuesto "+fmt(c.probDraw*100,1)+" % supuesto, "
      +"visita supuesta "+fmt(c.probAway*100,1)
      +" % supuesta; Kelly supuesto local supuesta "
      +fmt(c.home.kelly*100,2)+" % supuesto, doble "
      +"oportunidad supuesta "
      +fmt(c.doubleChance.kelly*100,2)+" % supuesto, "
      +"draw-no-bet supuesto "
      +fmt(c.drawNoBet.kelly*100,2)+" % supuesto";
    $("out-kdc-breakeven").textContent="cuotas supuestas "
      +"de equilibrio supuesto: local supuesta "
      +fmt(c.home.breakevenOdds,3)+" supuesta, doble "
      +"oportunidad supuesta "
      +fmt(c.doubleChance.breakevenOdds,3)+" supuesta, "
      +"draw-no-bet supuesto "
      +fmt(c.drawNoBet.breakevenOdds,3)+" supuesta";
    $("out-kdc-share").textContent="valor supuesto "
      +"esperado supuesto por unidad supuesta: local "
      +"supuesta "+fmt(c.home.evPerUnit,3)+" supuesto, "
      +"doble oportunidad supuesta "
      +fmt(c.doubleChance.evPerUnit,3)+" supuesto, "
      +"draw-no-bet supuesto "
      +fmt(c.drawNoBet.evPerUnit,3)+" supuesto";
    $("out-kdc-ladder").textContent=a.ladder.map((x)=>
      fmt(x.probHome*100,1)+" % supuesto: Kelly supuesto "
      +"draw-no-bet supuesto "
      +fmt(x.drawNoBet.kelly*100,2)+" % supuesto")
      .join(" · ");
  }
  $("kdc-home").addEventListener("input",render);
  render();
}
