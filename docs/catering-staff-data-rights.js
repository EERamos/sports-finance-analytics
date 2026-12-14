"use strict";
/* Derechos de datos del personal de catering /
   catering staff data (ola 73). ILUSTRATIVO etiquetado:
   bruto supuesto inicial $0,52 M supuestos, adhesion
   supuesta declarada supuesta 52 % supuesto,
   crecimiento supuesto 4 % supuesto, participacion
   supuesta 10 % supuesta, descuento supuesto 10 %
   supuesto, plazo supuesto 6 anos supuestos. Identico a
   crossover/catering_staff_data_rights.py. */
const CSDR_GROSS=0.52,CSDR_OPTIN=0.52,CSDR_GROWTH=0.04;
const CSDR_SHARE=0.10,CSDR_DISCOUNT=0.10,CSDR_YEARS=6;
const CSDR_LADDER=[1,2,3,6,8,10];
function csdrSharePv(share,years,gross=CSDR_GROSS,
                    optIn=CSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+CSDR_GROWTH,t-1)*share
      /Math.pow(1+CSDR_DISCOUNT,t);
  return pv;}
function analyzeCateringStaffDataRights(upfront=0.15){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=csdrSharePv(CSDR_SHARE,CSDR_YEARS);
  const pvGross=csdrSharePv(1,CSDR_YEARS);
  const pvFirst1=csdrSharePv(CSDR_SHARE,1);
  const pvNoOptIn=csdrSharePv(CSDR_SHARE,CSDR_YEARS,
                               CSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:CSDR_GROSS*upfront/pv,
    breakevenOptIn:CSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:csdrSharePv(CSDR_SHARE,8)-pv,
    ladder:CSDR_LADDER.map((y)=>({years:y,
      pvShare:csdrSharePv(CSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCateringStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("catdr-upfront").value);
    const a=analyzeCateringStaffDataRights(upfront);
    $("val-catdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-catdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-catdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-catdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-catdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("catdr-upfront").addEventListener("input",render);
  render();
}
