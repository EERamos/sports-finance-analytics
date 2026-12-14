"use strict";
/* Derechos de datos del personal de cancha / grounds
   staff data (ola 71). ILUSTRATIVO etiquetado: bruto
   supuesto inicial $0,64 M supuestos, adhesion supuesta
   declarada supuesta 54 % supuesto, crecimiento
   supuesto 6 % supuesto, participacion supuesta 12 %
   supuesta, descuento supuesto 10 % supuesto, plazo
   supuesto 6 anos supuestos. Identico a
   crossover/grounds_staff_data_rights.py. */
const GSDR_GROSS=0.64,GSDR_OPTIN=0.54,GSDR_GROWTH=0.06;
const GSDR_SHARE=0.12,GSDR_DISCOUNT=0.10,GSDR_YEARS=6;
const GSDR_LADDER=[1,2,3,6,8,10];
function gsdrSharePv(share,years,gross=GSDR_GROSS,
                    optIn=GSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+GSDR_GROWTH,t-1)*share
      /Math.pow(1+GSDR_DISCOUNT,t);
  return pv;}
function analyzeGroundsStaffDataRights(upfront=0.19){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=gsdrSharePv(GSDR_SHARE,GSDR_YEARS);
  const pvGross=gsdrSharePv(1,GSDR_YEARS);
  const pvFirst1=gsdrSharePv(GSDR_SHARE,1);
  const pvNoOptIn=gsdrSharePv(GSDR_SHARE,GSDR_YEARS,
                               GSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:GSDR_GROSS*upfront/pv,
    breakevenOptIn:GSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:gsdrSharePv(GSDR_SHARE,8)-pv,
    ladder:GSDR_LADDER.map((y)=>({years:y,
      pvShare:gsdrSharePv(GSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeGroundsStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("gsdr-upfront").value);
    const a=analyzeGroundsStaffDataRights(upfront);
    $("val-gsdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-gsdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-gsdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-gsdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-gsdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("gsdr-upfront").addEventListener("input",render);
  render();
}
