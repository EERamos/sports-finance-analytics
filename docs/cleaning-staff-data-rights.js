"use strict";
/* Derechos de datos del personal de limpieza /
   cleaning staff data (ola 84). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,26 M
   supuestos, adhesion supuesta declarada supuesta
   44 % supuesto, crecimiento supuesto 3 % supuesto,
   participacion supuesta 10 % supuesta, descuento
   supuesto 10 % supuesto, plazo supuesto 6 anos
   supuestos. Distinto del personal supuesto de
   mensajeria supuesta (ola 83). Identico a
   crossover/cleaning_staff_data_rights.py. */
const CLEANINGDR_GROSS=0.26,CLEANINGDR_OPTIN=0.44,CLEANINGDR_GROWTH=0.03;
const CLEANINGDR_SHARE=0.10,CLEANINGDR_DISCOUNT=0.10,CLEANINGDR_YEARS=6;
const CLEANINGDR_LADDER=[1,2,3,6,8,10];
function cleaningdrSharePv(share,years,gross=CLEANINGDR_GROSS,
                    optIn=CLEANINGDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+CLEANINGDR_GROWTH,t-1)*share
      /Math.pow(1+CLEANINGDR_DISCOUNT,t);
  return pv;}
function analyzeCleaningStaffDataRights(upfront=0.07){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=cleaningdrSharePv(CLEANINGDR_SHARE,CLEANINGDR_YEARS);
  const pvGross=cleaningdrSharePv(1,CLEANINGDR_YEARS);
  const pvFirst1=cleaningdrSharePv(CLEANINGDR_SHARE,1);
  const pvNoOptIn=cleaningdrSharePv(CLEANINGDR_SHARE,CLEANINGDR_YEARS,
                               CLEANINGDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:CLEANINGDR_GROSS*upfront/pv,
    breakevenOptIn:CLEANINGDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:cleaningdrSharePv(CLEANINGDR_SHARE,8)-pv,
    ladder:CLEANINGDR_LADDER.map((y)=>({years:y,
      pvShare:cleaningdrSharePv(CLEANINGDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCleaningStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("cleaningdr-upfront").value);
    const a=analyzeCleaningStaffDataRights(upfront);
    $("val-cleaningdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-cleaningdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-cleaningdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-cleaningdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-cleaningdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("cleaningdr-upfront").addEventListener("input",render);
  render();
}
