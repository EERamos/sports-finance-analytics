"use strict";
/* Naming rights como anualidad (ola 21). ILUSTRATIVO
   etiquetado: ningún estadio ni patrocinador real; misma
   anualidad creciente de derechos de medios (ola 7) más
   hazard de contraparte supuesto. Idéntico a
   crossover/naming_rights.py. */
function nrPresentValue(first,growth,discount,years){
  let s=0;
  for(let t=0;t<years;t++)
    s+=first*Math.pow(1+growth,t)/Math.pow(1+discount,t);
  return s;}
function nrExpectedPv(first,growth,discount,years,hazard){
  let s=0;
  for(let t=0;t<years;t++)
    s+=first*Math.pow(1+growth,t)*Math.pow(1-hazard,t)
      /Math.pow(1+discount,t);
  return s;}
function analyzeNamingRights(firstYear=10,growth=0.03,
    discount=0.08,years=20,hazard=0.01){
  if(firstYear<=0||years<1||Math.floor(years)!==years)
    throw new Error("fee/años");
  if(!(hazard>=0&&hazard<1))throw new Error("hazard");
  const pv=nrExpectedPv(firstYear,growth,discount,years,hazard);
  const pvNoHazard=nrPresentValue(firstYear,growth,discount,years);
  let nominal=0;
  for(let t=0;t<years;t++)
    nominal+=firstYear*Math.pow(1+growth,t);
  const ladder=[5,10,20,30].map((y)=>{
    const pvT=nrExpectedPv(firstYear,growth,discount,y,hazard);
    let nom=0;
    for(let t=0;t<y;t++)nom+=firstYear*Math.pow(1+growth,t);
    return {years:y,pv:pvT,pvPerYear:pvT/y,nominal:nom};});
  return {firstYear,growth,discount,years,hazard,pv,pvNoHazard,
    hazardCost:pvNoHazard-pv,nominalTotal:nominal,
    pvShareNominal:nominal?pv/nominal:0,
    flatEquivalent:pv/nrPresentValue(1,0,discount,years),
    lastYearFee:firstYear*Math.pow(1+growth,years-1),ladder};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeNamingRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const fee=Number($("nr-fee").value);
    const years=Number($("nr-years").value);
    const hazard=Number($("nr-hazard").value)/10;
    $("val-nr-fee").textContent="$"+fmt(fee,0)+" M supuesto";
    $("val-nr-years").textContent=years+" años";
    $("val-nr-hazard").textContent=fmt(hazard,1)+" % anual supuesto";
    const a=analyzeNamingRights(fee,0.03,0.08,years,hazard/100);
    $("out-nr-pv").textContent="PV esperado $"+fmt(a.pv)
      +" M vs nominal $"+fmt(a.nominalTotal,0)+" M ("
      +fmt(a.pvShareNominal*100)+" %)";
    $("out-nr-hazard").textContent="sin hazard $"
      +fmt(a.pvNoHazard)+" M · el riesgo de contraparte se lleva $"
      +fmt(a.hazardCost)+" M";
    $("out-nr-flat").textContent="anualidad plana equivalente $"
      +fmt(a.flatEquivalent,2)+" M/año · último fee $"
      +fmt(a.lastYearFee)+" M";
    $("out-nr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años: PV $"+fmt(r.pv,0)+" M ($"
      +fmt(r.pvPerYear,2)+" M/año)").join(" · ");
  }
  ["nr-fee","nr-years","nr-hazard"].forEach((id)=>
    $(id).addEventListener("input",render));
  render();
}
