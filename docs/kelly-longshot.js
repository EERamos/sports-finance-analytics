"use strict";
/* Kelly en futuros/longshots (ola 16). SIMULADOR etiquetado, sin
   cuotas reales: sesgo favorito-longshot SUPUESTO por el lector,
   p = q(1-sesgo(1-q)), q=1/cuota. Sesgo 30 % a cuota 10: p=7,3 %,
   EV -27 %, Kelly 0. Con el mismo ROI +5 %, Kelly manda 20,0 % a
   cuota 1,25 y 0,56 % a cuota 10. Idéntico a
   crossover/kelly_longshot.py. Educación, no consejo. */
const KL_ASYM_ODDS=[1.25,2,5,10,20];
function klKelly(p,odds){return Math.max(0,(p*odds-1)/(odds-1));}
function klGrowth(p,odds,f){
  if(f<=0)return 0;
  return p*Math.log(1+f*(odds-1))+(1-p)*Math.log(1-f);}
function analyzeKellyLongshot(odds=10,bias=0.30,bets=50){
  if(odds<=1)throw new Error("cuota > 1");
  if(!(bias>=0&&bias<1))throw new Error("sesgo en [0,1)");
  const q=1/odds, p=q*(1-bias*(1-q)), f=klKelly(p,odds);
  const favP=0.8*(1-bias*0.2);
  const asymmetry=KL_ASYM_ODDS.map((o)=>{
    const po=1.05/o, fo=klKelly(po,o);
    return {odds:o,p:po,kelly:fo,growth:klGrowth(po,o,fo),
      pNoWin50:Math.pow(1-po,50)};});
  return {odds,implied:q,pTrue:p,ev:p*odds-1,kelly:f,
    growth:klGrowth(p,odds,f),pNoWin:Math.pow(1-p,bets),
    expectedWins:bets*p,favoriteEv:favP*1.25-1,asymmetry};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKellyLongshot};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ODDS=[1.25,1.5,2,3,5,10,20,50];
  function render(){
    const odds=ODDS[Number($("kl-odds").value)];
    const bias=Number($("kl-bias").value)/100;
    const bets=Number($("kl-bets").value);
    $("val-kl-odds").textContent=fmt(odds,2);
    $("val-kl-bias").textContent=fmt(bias*100,0)+" % supuesto";
    $("val-kl-bets").textContent=bets+" apuestas";
    const a=analyzeKellyLongshot(odds,bias,bets);
    $("out-kl-p").textContent=fmt(a.implied*100)+" % → "
      +fmt(a.pTrue*100)+" % verdadera (supuesta)";
    $("out-kl-ev").textContent=fmt(a.ev*100)+" % por unidad";
    $("out-kl-kelly").textContent=fmt(a.kelly*100,2)+" % del bankroll";
    $("out-kl-fav").textContent=fmt(a.favoriteEv*100)
      +" % (favorito a 1,25, mismo sesgo)";
    $("out-kl-nowin").textContent=fmt(a.pNoWin*100)
      +" % sin ganar ninguna; esperadas "+fmt(a.expectedWins,1);
    $("out-kl-asym").textContent=a.asymmetry.map((r)=>
      fmt(r.odds,2)+"→"+fmt(r.kelly*100,2)+" %").join(" · ")
      +" (mismo ROI +5 %)";
  }
  ["kl-odds","kl-bias","kl-bets"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
