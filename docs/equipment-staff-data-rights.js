"use strict";
/* Derechos de datos del personal de equipamiento /
   equipment staff data (ola 70). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,72 M
   supuestos, adhesion supuesta declarada supuesta
   52 % supuesto, crecimiento supuesto 7 % supuesto,
   participacion supuesta 13 % supuesta, descuento
   supuesto 10 % supuesto, plazo supuesto 6 anos
   supuestos. Identico a
   crossover/equipment_staff_data_rights.py. */
const ESDR_GROSS=0.72,ESDR_OPTIN=0.52,ESDR_GROWTH=0.07;
const ESDR_SHARE=0.13,ESDR_DISCOUNT=0.10,ESDR_YEARS=6;
const ESDR_LADDER=[1,2,3,6,8,10];
function esdrSharePv(share,years,gross=ESDR_GROSS,
                    optIn=ESDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+ESDR_GROWTH,t-1)*share
      /Math.pow(1+ESDR_DISCOUNT,t);
  return pv;}
function analyzeEquipmentStaffDataRights(upfront=0.22){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=esdrSharePv(ESDR_SHARE,ESDR_YEARS);
  const pvGross=esdrSharePv(1,ESDR_YEARS);
  const pvFirst1=esdrSharePv(ESDR_SHARE,1);
  const pvNoOptIn=esdrSharePv(ESDR_SHARE,ESDR_YEARS,
                               ESDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:ESDR_GROSS*upfront/pv,
    breakevenOptIn:ESDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:esdrSharePv(ESDR_SHARE,8)-pv,
    ladder:ESDR_LADDER.map((y)=>({years:y,
      pvShare:esdrSharePv(ESDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeEquipmentStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("esdr-upfront").value);
    const a=analyzeEquipmentStaffDataRights(upfront);
    $("val-esdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-esdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-esdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-esdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-esdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("esdr-upfront").addEventListener("input",render);
  render();
}
