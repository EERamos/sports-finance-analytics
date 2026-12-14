"use strict";
/* Derechos de datos del personal de hospitality /
   hospitality staff data (ola 74). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,60 M supuestos,
   adhesion supuesta declarada supuesta 55 % supuesto,
   crecimiento supuesto 5 % supuesto, participacion
   supuesta 10 % supuesta, descuento supuesto 10 %
   supuesto, plazo supuesto 6 anos supuestos. Identico
   a crossover/hospitality_staff_data_rights.py. */
const HSDR_GROSS=0.60,HSDR_OPTIN=0.55,HSDR_GROWTH=0.05;
const HSDR_SHARE=0.10,HSDR_DISCOUNT=0.10,HSDR_YEARS=6;
const HSDR_LADDER=[1,2,3,6,8,10];
function hsdrSharePv(share,years,gross=HSDR_GROSS,
                    optIn=HSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+HSDR_GROWTH,t-1)*share
      /Math.pow(1+HSDR_DISCOUNT,t);
  return pv;}
function analyzeHospitalityStaffDataRights(upfront=0.18){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=hsdrSharePv(HSDR_SHARE,HSDR_YEARS);
  const pvGross=hsdrSharePv(1,HSDR_YEARS);
  const pvFirst1=hsdrSharePv(HSDR_SHARE,1);
  const pvNoOptIn=hsdrSharePv(HSDR_SHARE,HSDR_YEARS,
                               HSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:HSDR_GROSS*upfront/pv,
    breakevenOptIn:HSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:hsdrSharePv(HSDR_SHARE,8)-pv,
    ladder:HSDR_LADDER.map((y)=>({years:y,
      pvShare:hsdrSharePv(HSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeHospitalityStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("hospdr-upfront").value);
    const a=analyzeHospitalityStaffDataRights(upfront);
    $("val-hospdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-hospdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-hospdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-hospdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-hospdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("hospdr-upfront").addEventListener("input",render);
  render();
}
