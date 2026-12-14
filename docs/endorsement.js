"use strict";
/* Patrocinio como opción (ola 10), ILUSTRATIVO etiquetado: base fija
   (anualidad) + bono call Black-Scholes sobre un índice de audiencia
   (100 hoy) + renovación aproximada, con riesgo de corte anual.
   Ningún atleta/marca/contrato real. Mismas fórmulas que
   crossover/endorsement.py. */
function phiCdfEN(x){const s=x<0?-1:1,ax=Math.abs(x)/Math.sqrt(2);
  const t=1/(1+0.3275911*ax);
  const y=1-((((1.061405429*t-1.453152027)*t+1.421413741)*t
    -0.284496736)*t+0.254829592)*t*Math.exp(-ax*ax);
  return 0.5*(1+s*y);}
function analyzeEndorsement(baseAnnual=2,years=3,bonusShare=0.05,
    strikeIndex=120,vol=0.35,discount=0.08,hazard=0.05,renewalYears=2){
  const index0=100; let pvBase=0;
  for(let t=1;t<=years;t++)
    pvBase+=baseAnnual*Math.pow(1-hazard,t)/Math.pow(1+discount,t);
  const d1=(Math.log(index0/strikeIndex)
    +(discount+0.5*vol*vol)*years)/(vol*Math.sqrt(years));
  const d2=d1-vol*Math.sqrt(years);
  const callIndex=index0*phiCdfEN(d1)
    -strikeIndex*Math.exp(-discount*years)*phiCdfEN(d2);
  const survival=Math.pow(1-hazard,years);
  const pvBonus=bonusShare*callIndex*survival;
  const pvRenewal=renewalYears>0?(pvBonus/Math.max(years,1))*renewalYears:0;
  const pvTotal=pvBase+pvBonus+pvRenewal;
  return {pvBase,nominalBase:baseAnnual*years,pvBonus,pvRenewal,pvTotal,
    optionShare:pvTotal?(pvBonus+pvRenewal)/pvTotal:0,pBonusPays:phiCdfEN(d2),
    callIndex,survival,
    breakevenIndex:bonusShare>0?strikeIndex+baseAnnual/bonusShare:Infinity};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEndorsement,phiCdfEN};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["en-base","en-years","en-vol","en-strike","en-hazard"];
  function render(){
    const base=Number($("en-base").value)/2, years=Number($("en-years").value);
    const vol=Number($("en-vol").value)/100;
    const strike=Number($("en-strike").value);
    const hazard=Number($("en-hazard").value)/100;
    $("val-en-base").textContent="$"+fmt(base,1)+" M/año";
    $("val-en-years").textContent=years+" años";
    $("val-en-vol").textContent=fmt(vol*100,0)+" %";
    $("val-en-strike").textContent=fmt(strike,0);
    $("val-en-hazard").textContent=fmt(hazard*100,0)+" %/año";
    const a=analyzeEndorsement(base,years,0.05,strike,vol,0.08,hazard,2);
    $("out-en-total").textContent="$"+fmt(a.pvTotal,2)+" M";
    $("out-en-base").textContent="$"+fmt(a.pvBase,2)+" M";
    $("out-en-option").textContent="$"+fmt(a.pvBonus+a.pvRenewal,2)+" M";
    $("out-en-share").textContent=fmt(a.optionShare*100,0)+" %";
    $("out-en-pbonus").textContent=fmt(a.pBonusPays*100,0)+" %";
    $("out-en-breakeven").textContent=fmt(a.breakevenIndex,0);
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
