"use strict";
/* Derechos de datos del personal de merchandising /
   merchandise staff data (ola 76). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,66 M supuestos,
   adhesion supuesta declarada supuesta 61 % supuesto,
   crecimiento supuesto 5 % supuesto, participacion
   supuesta 10 % supuesta, descuento supuesto 10 %
   supuesto, plazo supuesto 6 anos supuestos. Distinto
   de los datos supuestos de retail supuesto y del
   personal supuesto de ticketing supuesto (ola 75).
   Identico a
   crossover/merchandise_staff_data_rights.py. */
const MSDR_GROSS=0.66,MSDR_OPTIN=0.61,MSDR_GROWTH=0.05;
const MSDR_SHARE=0.10,MSDR_DISCOUNT=0.10,MSDR_YEARS=6;
const MSDR_LADDER=[1,2,3,6,8,10];
function msdrSharePv(share,years,gross=MSDR_GROSS,
                    optIn=MSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+MSDR_GROWTH,t-1)*share
      /Math.pow(1+MSDR_DISCOUNT,t);
  return pv;}
function analyzeMerchandiseStaffDataRights(upfront=0.19){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=msdrSharePv(MSDR_SHARE,MSDR_YEARS);
  const pvGross=msdrSharePv(1,MSDR_YEARS);
  const pvFirst1=msdrSharePv(MSDR_SHARE,1);
  const pvNoOptIn=msdrSharePv(MSDR_SHARE,MSDR_YEARS,
                               MSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:MSDR_GROSS*upfront/pv,
    breakevenOptIn:MSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:msdrSharePv(MSDR_SHARE,8)-pv,
    ladder:MSDR_LADDER.map((y)=>({years:y,
      pvShare:msdrSharePv(MSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeMerchandiseStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("merchdr-upfront").value);
    const a=analyzeMerchandiseStaffDataRights(upfront);
    $("val-merchdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-merchdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-merchdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-merchdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-merchdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("merchdr-upfront").addEventListener("input",render);
  render();
}
