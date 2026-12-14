"use strict";
/* Derechos de datos del personal de transporte /
   transport staff data (ola 80). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,46 M
   supuestos, adhesion supuesta declarada supuesta
   55 % supuesto, crecimiento supuesto 4 % supuesto,
   participacion supuesta 10 % supuesta, descuento
   supuesto 10 % supuesto, plazo supuesto 6 anos
   supuestos. Distinto del personal supuesto de
   logistica supuesta (ola 79). Identico a
   crossover/transport_staff_data_rights.py. */
const TRSDR_GROSS=0.46,TRSDR_OPTIN=0.55,TRSDR_GROWTH=0.04;
const TRSDR_SHARE=0.10,TRSDR_DISCOUNT=0.10,TRSDR_YEARS=6;
const TRSDR_LADDER=[1,2,3,6,8,10];
function trsdrSharePv(share,years,gross=TRSDR_GROSS,
                    optIn=TRSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+TRSDR_GROWTH,t-1)*share
      /Math.pow(1+TRSDR_DISCOUNT,t);
  return pv;}
function analyzeTransportStaffDataRights(upfront=0.12){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=trsdrSharePv(TRSDR_SHARE,TRSDR_YEARS);
  const pvGross=trsdrSharePv(1,TRSDR_YEARS);
  const pvFirst1=trsdrSharePv(TRSDR_SHARE,1);
  const pvNoOptIn=trsdrSharePv(TRSDR_SHARE,TRSDR_YEARS,
                               TRSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:TRSDR_GROSS*upfront/pv,
    breakevenOptIn:TRSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:trsdrSharePv(TRSDR_SHARE,8)-pv,
    ladder:TRSDR_LADDER.map((y)=>({years:y,
      pvShare:trsdrSharePv(TRSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeTransportStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("transportdr-upfront").value);
    const a=analyzeTransportStaffDataRights(upfront);
    $("val-transportdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-transportdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-transportdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-transportdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-transportdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("transportdr-upfront").addEventListener("input",render);
  render();
}
