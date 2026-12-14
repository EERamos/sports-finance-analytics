"use strict";
/* Incertidumbre del rating, RD estilo Glicko (ola 13). Simulador
   ilustrativo etiquetado: ratings inventados, precio puntual Elo vs
   precio atenuado g(RD), banda de precio y tamaño Kelly. +100 pts:
   64,0 % puntual, 61,9 % con RD=200, 59,5 % con RD=350. Mismas
   fórmulas que crossover/rating_uncertainty.py. */
function glickoG(rd){
  const q=Math.log(10)/400;
  return 1/Math.sqrt(1+3*q*q*rd*rd/(Math.PI*Math.PI));
}
function analyzeRatingUncertainty(diff=100,rd=200,odds=1.91){
  const g=glickoG(rd);
  const pPoint=1/(1+Math.pow(10,-diff/400));
  const pGlicko=1/(1+Math.pow(10,-g*diff/400));
  const halfBand=1.96*Math.sqrt(2)*rd;
  const pLow=1/(1+Math.pow(10,-(diff-halfBand)/400));
  const pHigh=1/(1+Math.pow(10,-(diff+halfBand)/400));
  const b=odds-1;
  const kelly=(p)=>Math.max(0,(b*p-(1-p))/b);
  return {diff,rd,odds,g,pPoint,pGlicko,
    shrinkPp:100*(pPoint-pGlicko),fairOddsPoint:1/pPoint,
    fairOddsGlicko:1/pGlicko,pLow,pHigh,
    bandWidthPp:100*(pHigh-pLow),kellyPoint:kelly(pPoint),
    kellyGlicko:kelly(pGlicko)};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeRatingUncertainty,glickoG};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=0)=>(x>0?"+":"")+fmt(x,d);
  const ids=["ru-diff","ru-rd","ru-odds"];
  function render(){
    const diff=Number($("ru-diff").value),
      rd=Number($("ru-rd").value), odds=Number($("ru-odds").value);
    $("val-ru-diff").textContent=signed(diff)+" pts Elo";
    $("val-ru-rd").textContent="RD "+fmt(rd,0);
    $("val-ru-odds").textContent=fmt(odds,2);
    const a=analyzeRatingUncertainty(diff,rd,odds);
    $("out-ru-p").textContent=fmt(a.pGlicko*100)+" %";
    $("out-ru-point").textContent=fmt(a.pPoint*100)+" %";
    $("out-ru-shrink").textContent="−"+fmt(a.shrinkPp,1)+" pp";
    $("out-ru-odds").textContent=fmt(a.fairOddsPoint,2)+" → "
      +fmt(a.fairOddsGlicko,2);
    $("out-ru-band").textContent=fmt(a.pLow*100)+" % – "
      +fmt(a.pHigh*100)+" %";
    $("out-ru-kelly").textContent=fmt(a.kellyPoint*100)+" % → "
      +fmt(a.kellyGlicko*100)+" %";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
