"use strict";
/* Derechos de datos del personal de mensajeria /
   courier staff data (ola 83). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,30 M
   supuestos, adhesion supuesta declarada supuesta
   46 % supuesto, crecimiento supuesto 3 % supuesto,
   participacion supuesta 10 % supuesta, descuento
   supuesto 10 % supuesto, plazo supuesto 6 anos
   supuestos. Distinto del personal supuesto de flota
   supuesta (ola 82). Identico a
   crossover/courier_staff_data_rights.py. */
const COURIERDR_GROSS=0.30,COURIERDR_OPTIN=0.46,COURIERDR_GROWTH=0.03;
const COURIERDR_SHARE=0.10,COURIERDR_DISCOUNT=0.10,COURIERDR_YEARS=6;
const COURIERDR_LADDER=[1,2,3,6,8,10];
function courierdrSharePv(share,years,gross=COURIERDR_GROSS,
                    optIn=COURIERDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+COURIERDR_GROWTH,t-1)*share
      /Math.pow(1+COURIERDR_DISCOUNT,t);
  return pv;}
function analyzeCourierStaffDataRights(upfront=0.08){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=courierdrSharePv(COURIERDR_SHARE,COURIERDR_YEARS);
  const pvGross=courierdrSharePv(1,COURIERDR_YEARS);
  const pvFirst1=courierdrSharePv(COURIERDR_SHARE,1);
  const pvNoOptIn=courierdrSharePv(COURIERDR_SHARE,COURIERDR_YEARS,
                               COURIERDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:COURIERDR_GROSS*upfront/pv,
    breakevenOptIn:COURIERDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:courierdrSharePv(COURIERDR_SHARE,8)-pv,
    ladder:COURIERDR_LADDER.map((y)=>({years:y,
      pvShare:courierdrSharePv(COURIERDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCourierStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("courierdr-upfront").value);
    const a=analyzeCourierStaffDataRights(upfront);
    $("val-courierdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-courierdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-courierdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-courierdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-courierdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("courierdr-upfront").addEventListener("input",render);
  render();
}
