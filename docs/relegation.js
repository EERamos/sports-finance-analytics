"use strict";
/* Descenso/ascenso como DP (ola 20). ILUSTRATIVO etiquetado:
   ninguna liga ni ingreso real; supuestos del lector.
   Idéntico a crossover/relegation.py. */
function analyzeRelegation(revTop=100,revSecond=40,pRelegated=0.15,
    pPromoted=0.25,parachute=30,discount=0.92,horizon=10){
  if(revTop<=0||revSecond<0||parachute<0
     ||!(pRelegated>=0&&pRelegated<=1)
     ||!(pPromoted>=0&&pPromoted<=1)
     ||!(discount>0&&discount<=1)||horizon<1)
    throw new Error("rango");
  function values(par){
    let vTop=0,vPar=0,vSecond=0;
    for(let t=0;t<horizon;t++){
      const nTop=revTop+discount*((1-pRelegated)*vTop
        +pRelegated*vPar);
      const nPar=revSecond+par+discount*(pPromoted*vTop
        +(1-pPromoted)*vSecond);
      const nSecond=revSecond+discount*(pPromoted*vTop
        +(1-pPromoted)*vSecond);
      vTop=nTop;vPar=nPar;vSecond=nSecond;}
    return [vTop,vPar,vSecond];}
  const [vTop,vPar,vSecond]=values(parachute);
  const vTopNoPar=values(0)[0];
  let dTop=1,dPar=0,dSecond=0,expectedTop=0;
  for(let t=0;t<horizon;t++){
    expectedTop+=dTop;
    const nTop=dTop*(1-pRelegated)+(dPar+dSecond)*pPromoted;
    const nPar=dTop*pRelegated;
    const nSecond=(dPar+dSecond)*(1-pPromoted);
    dTop=nTop;dPar=nPar;dSecond=nSecond;}
  const cliff=vTop-vSecond;
  return {revTop,revSecond,pRelegated,pPromoted,parachute,
    discount,horizon,vTop,vParachuteYear:vPar,vSecond,
    vTopNoParachute:vTopNoPar,
    parachuteValueTop:vTop-vTopNoPar,cliff,
    cliffVsRevTop:cliff/revTop,cliffAfterParachute:vTop-vPar,
    expectedTopSeasons:expectedTop,
    pEverRelegated:1-Math.pow(1-pRelegated,horizon),
    pTopAtHorizon:dTop};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeRelegation};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const revSecond=Number($("rg-rev2").value);
    const pRel=Number($("rg-prel").value)/100;
    const parachute=Number($("rg-par").value);
    $("val-rg-rev2").textContent="$"+fmt(revSecond,0)+" M supuesto";
    $("val-rg-prel").textContent=fmt(pRel*100,0)+" % supuesto";
    $("val-rg-par").textContent="$"+fmt(parachute,0)+" M supuesto";
    const a=analyzeRelegation(100,revSecond,pRel,0.25,parachute);
    $("out-rg-values").textContent="V primera $"+fmt(a.vTop,0)
      +" M · V segunda $"+fmt(a.vSecond,0)+" M (10 temporadas)";
    $("out-rg-cliff").textContent="acantilado $"+fmt(a.cliff,0)
      +" M ("+fmt(a.cliffVsRevTop,2)+"× el ingreso de primera)";
    $("out-rg-par").textContent="parachute: +$"
      +fmt(a.parachuteValueTop,1)+" M a V primera; sin él $"
      +fmt(a.vTopNoParachute,0)+" M";
    $("out-rg-seasons").textContent="P(descender ≥1 vez en 10) "
      +fmt(a.pEverRelegated*100)+" % · temporadas arriba "
      +fmt(a.expectedTopSeasons)+" de 10";
  }
  ["rg-rev2","rg-prel","rg-par"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
