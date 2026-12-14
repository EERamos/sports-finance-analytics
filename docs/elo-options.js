"use strict";
/* Futuros/opciones sobre Elo (ola 9), mercado HIPOTÉTICO, modelo
   Bachelier (normal). Anclas reales citadas: rating y sigma mensual
   31-42 (olas 4-8, Sackmann CC BY-NC-SA, corte 2026-05-25).
   Mismas fórmulas que crossover/elo_options.py. */
function phiPdf(x){return Math.exp(-0.5*x*x)/Math.sqrt(2*Math.PI);}
function phiCdf(x){ // Abramowitz-Stegun 7.1.26 vía erf aprox. suficiente 1e-7
  const s=x<0?-1:1, ax=Math.abs(x)/Math.sqrt(2);
  const t=1/(1+0.3275911*ax);
  const y=1-((((1.061405429*t-1.453152027)*t+1.421413741)*t-0.284496736)*t+0.254829592)*t*Math.exp(-ax*ax);
  return 0.5*(1+s*y);
}
function analyzeEloOptions(rating=2249.6, strike=2300, sigmaMonthly=35, months=6, driftMonthly=0){
  const forward=rating+driftMonthly*months;
  const sigmaT=sigmaMonthly*Math.sqrt(months);
  const d=(forward-strike)/sigmaT;
  const call=(forward-strike)*phiCdf(d)+sigmaT*phiPdf(d);
  const put=call-(forward-strike);
  return {forward,sigmaT,d,call,put,pAbove:phiCdf(d),deltaCall:phiCdf(d),
    deltaPut:phiCdf(d)-1,vega:phiPdf(d)*Math.sqrt(months),
    breakevenCall:strike+call,breakevenPut:strike-put};
}
if(typeof module!=="undefined"&&module.exports){module.exports={analyzeEloOptions,phiCdf,phiPdf};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",{minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["eo-rating","eo-strike","eo-sigma","eo-months","eo-drift"];
  function render(){
    const rating=Number($("eo-rating").value), strike=Number($("eo-strike").value);
    const sigma=Number($("eo-sigma").value), months=Number($("eo-months").value);
    const drift=Number($("eo-drift").value);
    $("val-eo-rating").textContent=fmt(rating,0);
    $("val-eo-strike").textContent=fmt(strike,0);
    $("val-eo-sigma").textContent=fmt(sigma,0)+" pts/mes";
    $("val-eo-months").textContent=months+" meses";
    $("val-eo-drift").textContent=(drift>0?"+":"")+fmt(drift,0)+" pts/mes";
    const a=analyzeEloOptions(rating,strike,sigma,months,drift);
    $("out-eo-forward").textContent=fmt(a.forward,1);
    $("out-eo-call").textContent=fmt(a.call,1)+" pts";
    $("out-eo-put").textContent=fmt(a.put,1)+" pts";
    $("out-eo-pabove").textContent=fmt(a.pAbove*100,1)+" %";
    $("out-eo-sigmat").textContent="±"+fmt(a.sigmaT,0)+" pts";
    $("out-eo-delta").textContent=fmt(a.deltaCall,2);
    $("out-eo-breakeven").textContent=fmt(a.breakevenCall,0);
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
