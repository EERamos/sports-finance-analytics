"use strict";
/* Derechos de datos del personal de rendimiento /
   performance staff data (ola 66). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,85 M
   supuestos, adhesion supuesta declarada supuesta
   55 % supuesto, crecimiento supuesto 7 % supuesto,
   participacion supuesta 15 % supuesta, descuento
   supuesto 10 % supuesto, plazo supuesto 7 anos
   supuestos. Identico a
   crossover/performance_staff_data_rights.py. */
const PSDR_GROSS=0.85,PSDR_OPTIN=0.55,PSDR_GROWTH=0.07;
const PSDR_SHARE=0.15,PSDR_DISCOUNT=0.10,PSDR_YEARS=7;
const PSDR_LADDER=[1,2,4,7,9,10];
function psdrSharePv(share,years,gross=PSDR_GROSS,
                    optIn=PSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+PSDR_GROWTH,t-1)*share
      /Math.pow(1+PSDR_DISCOUNT,t);
  return pv;}
function analyzePerformanceStaffDataRights(upfront=0.34){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=psdrSharePv(PSDR_SHARE,PSDR_YEARS);
  const pvGross=psdrSharePv(1,PSDR_YEARS);
  const pvFirst1=psdrSharePv(PSDR_SHARE,1);
  const pvNoOptIn=psdrSharePv(PSDR_SHARE,PSDR_YEARS,
                               PSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:PSDR_GROSS*upfront/pv,
    breakevenOptIn:PSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension7To9:psdrSharePv(PSDR_SHARE,9)-pv,
    ladder:PSDR_LADDER.map((y)=>({years:y,
      pvShare:psdrSharePv(PSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePerformanceStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("psdr-upfront").value);
    const a=analyzePerformanceStaffDataRights(upfront);
    $("val-psdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-psdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-psdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-psdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-psdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("psdr-upfront").addEventListener("input",render);
  render();
}
