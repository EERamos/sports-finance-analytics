"use strict";
/* Derechos de datos del personal de analitica /
   analytics staff data (ola 68). ILUSTRATIVO etiquetado:
   bruto supuesto inicial $0,98 M supuestos, adhesion
   supuesta declarada supuesta 48 % supuesto, crecimiento
   supuesto 9 % supuesto, participacion supuesta 15 %
   supuesta, descuento supuesto 10 % supuesto, plazo
   supuesto 7 anos supuestos. Identico a
   crossover/analytics_staff_data_rights.py. */
const ASDR_GROSS=0.98,ASDR_OPTIN=0.48,ASDR_GROWTH=0.09;
const ASDR_SHARE=0.15,ASDR_DISCOUNT=0.10,ASDR_YEARS=7;
const ASDR_LADDER=[1,2,4,7,9,10];
function asdrSharePv(share,years,gross=ASDR_GROSS,
                    optIn=ASDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+ASDR_GROWTH,t-1)*share
      /Math.pow(1+ASDR_DISCOUNT,t);
  return pv;}
function analyzeAnalyticsStaffDataRights(upfront=0.36){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=asdrSharePv(ASDR_SHARE,ASDR_YEARS);
  const pvGross=asdrSharePv(1,ASDR_YEARS);
  const pvFirst1=asdrSharePv(ASDR_SHARE,1);
  const pvNoOptIn=asdrSharePv(ASDR_SHARE,ASDR_YEARS,
                               ASDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:ASDR_GROSS*upfront/pv,
    breakevenOptIn:ASDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension7To9:asdrSharePv(ASDR_SHARE,9)-pv,
    ladder:ASDR_LADDER.map((y)=>({years:y,
      pvShare:asdrSharePv(ASDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeAnalyticsStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("asdr-upfront").value);
    const a=analyzeAnalyticsStaffDataRights(upfront);
    $("val-asdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-asdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-asdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-asdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-asdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("asdr-upfront").addEventListener("input",render);
  render();
}
