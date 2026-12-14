"use strict";
/* Derechos de datos del personal de retail / retail
   staff data (ola 77). ILUSTRATIVO etiquetado: bruto
   supuesto inicial $0,58 M supuestos, adhesion
   supuesta declarada supuesta 57 % supuesto,
   crecimiento supuesto 6 % supuesto, participacion
   supuesta 10 % supuesta, descuento supuesto 10 %
   supuesto, plazo supuesto 6 anos supuestos. Distinto
   de los datos supuestos de retail supuesto (la
   compra supuesta del cliente supuesto) y del personal
   supuesto de merchandising supuesto (ola 76).
   Identico a crossover/retail_staff_data_rights.py. */
const RSDR_GROSS=0.58,RSDR_OPTIN=0.57,RSDR_GROWTH=0.06;
const RSDR_SHARE=0.10,RSDR_DISCOUNT=0.10,RSDR_YEARS=6;
const RSDR_LADDER=[1,2,3,6,8,10];
function rsdrSharePv(share,years,gross=RSDR_GROSS,
                    optIn=RSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+RSDR_GROWTH,t-1)*share
      /Math.pow(1+RSDR_DISCOUNT,t);
  return pv;}
function analyzeRetailStaffDataRights(upfront=0.17){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=rsdrSharePv(RSDR_SHARE,RSDR_YEARS);
  const pvGross=rsdrSharePv(1,RSDR_YEARS);
  const pvFirst1=rsdrSharePv(RSDR_SHARE,1);
  const pvNoOptIn=rsdrSharePv(RSDR_SHARE,RSDR_YEARS,
                               RSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:RSDR_GROSS*upfront/pv,
    breakevenOptIn:RSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:rsdrSharePv(RSDR_SHARE,8)-pv,
    ladder:RSDR_LADDER.map((y)=>({years:y,
      pvShare:rsdrSharePv(RSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeRetailStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("retaildr-upfront").value);
    const a=analyzeRetailStaffDataRights(upfront);
    $("val-retaildr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-retaildr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-retaildr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-retaildr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-retaildr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("retaildr-upfront").addEventListener("input",render);
  render();
}
