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
const TSDR_GROSS=0.46,TSDR_OPTIN=0.55,TSDR_GROWTH=0.04;
const TSDR_SHARE=0.10,TSDR_DISCOUNT=0.10,TSDR_YEARS=6;
const TSDR_LADDER=[1,2,3,6,8,10];
function tsdrSharePv(share,years,gross=TSDR_GROSS,
                    optIn=TSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+TSDR_GROWTH,t-1)*share
      /Math.pow(1+TSDR_DISCOUNT,t);
  return pv;}
function analyzeTransportStaffDataRights(upfront=0.12){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=tsdrSharePv(TSDR_SHARE,TSDR_YEARS);
  const pvGross=tsdrSharePv(1,TSDR_YEARS);
  const pvFirst1=tsdrSharePv(TSDR_SHARE,1);
  const pvNoOptIn=tsdrSharePv(TSDR_SHARE,TSDR_YEARS,
                               TSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:TSDR_GROSS*upfront/pv,
    breakevenOptIn:TSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:tsdrSharePv(TSDR_SHARE,8)-pv,
    ladder:TSDR_LADDER.map((y)=>({years:y,
      pvShare:tsdrSharePv(TSDR_SHARE,y)}))};}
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
