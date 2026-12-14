"use strict";
/* Compensación de formación de academia (ola 36).
   ILUSTRATIVO etiquetado: costo, años, cohorte y
   pesos supuestos; ningúna regla real. Identico a
   crossover/academy_training_compensation.py. */
const ATC_COST=60000,ATC_COHORT=25,ATC_RATE=0.05;
function atcFee(years){return years*ATC_COST;}
function atcCap(years){
  let s=0;
  for(let t=0;t<years;t++)
    s+=ATC_COST*Math.pow(1+ATC_RATE,years-1-t);
  return s;}
function analyzeAcademyTrainingCompensation(years=9){
  if(years<=0) throw new Error("años supuestos > 0");
  const fee=atcFee(years),cohortCost=ATC_COHORT*fee;
  const solidarity=20000000*0.05*0.50;
  return {years,annualCost:ATC_COST,cohort:ATC_COHORT,pros:1,
    rate:ATC_RATE,fee,capitalizedCost:atcCap(years),
    pvShortfall:atcCap(years)-fee,cohortCost,
    feesCollected:fee,coverage:fee/cohortCost,
    expectedFeePerEntrant:fee/ATC_COHORT,
    solidarityIfFutureFee:solidarity,
    totalIfBoth:fee+solidarity,prosToBreakEven:ATC_COHORT,
    ladder:[5,7,9,11].map((y)=>({years:y,fee:atcFee(y),
      capitalized:atcCap(y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeAcademyTrainingCompensation};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const years=Number($("atc-years").value);
    const a=analyzeAcademyTrainingCompensation(years);
    $("val-atc-years").textContent=fmt(years,0)
      +" años supuestos a $60.000 supuestos/año (cohorte "
      +"supuesta 25, 1 profesional supuesto)";
    $("out-atc-main").textContent="compensación supuesta $"
      +fmt(a.fee,0)+" supuestos; costo supuesto "
      +"capitalizado al 5 % supuesto $"
      +fmt(a.capitalizedCost,0)+" supuestos";
    $("out-atc-cohort").textContent="cohorte supuesta: $"
      +fmt(a.cohortCost/1e6,1)+" M supuestos; un profesional "
      +"supuesto cubre "+fmt(a.coverage*100,1)+" % supuesto; "
      +"esperado supuesto por ingresante $"
      +fmt(a.expectedFeePerEntrant,0)+" supuestos";
    $("out-atc-solidarity").textContent="solidaridad supuesta "
      +"si hay traspaso futuro supuesto de $20 M: $"
      +fmt(a.solidarityIfFutureFee,0)+" supuestos; total "
      +"supuesto $"+fmt(a.totalIfBoth,0)+" supuestos";
    $("out-atc-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.fee,0)
      +" supuestos (capitalizado $"
      +fmt(r.capitalized,0)+" supuestos)").join(" · ");
  }
  $("atc-years").addEventListener("input",render);
  render();
}
