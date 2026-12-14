"use strict";
/* Derechos de datos del personal de cocina /
   kitchen staff data (ola 86). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,21 M
   supuestos, adhesion supuesta declarada supuesta
   40 % supuesto, crecimiento supuesto 3 % supuesto,
   participacion supuesta 10 % supuesta, descuento
   supuesto 10 % supuesto, plazo supuesto 6 anos
   supuestos. Distinto del personal supuesto de
   lavanderia supuesta (ola 85). Identico a
   crossover/kitchen_staff_data_rights.py. */
const KITCHENDR_GROSS=0.21,KITCHENDR_OPTIN=0.40,KITCHENDR_GROWTH=0.03;
const KITCHENDR_SHARE=0.10,KITCHENDR_DISCOUNT=0.10,KITCHENDR_YEARS=6;
const KITCHENDR_LADDER=[1,2,3,6,8,10];
function kitchendrSharePv(share,years,gross=KITCHENDR_GROSS,
                    optIn=KITCHENDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+KITCHENDR_GROWTH,t-1)*share
      /Math.pow(1+KITCHENDR_DISCOUNT,t);
  return pv;}
function analyzeKitchenStaffDataRights(upfront=0.05){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=kitchendrSharePv(KITCHENDR_SHARE,KITCHENDR_YEARS);
  const pvGross=kitchendrSharePv(1,KITCHENDR_YEARS);
  const pvFirst1=kitchendrSharePv(KITCHENDR_SHARE,1);
  const pvNoOptIn=kitchendrSharePv(KITCHENDR_SHARE,KITCHENDR_YEARS,
                               KITCHENDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:KITCHENDR_GROSS*upfront/pv,
    breakevenOptIn:KITCHENDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:kitchendrSharePv(KITCHENDR_SHARE,8)-pv,
    ladder:KITCHENDR_LADDER.map((y)=>({years:y,
      pvShare:kitchendrSharePv(KITCHENDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeKitchenStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("kitchendr-upfront").value);
    const a=analyzeKitchenStaffDataRights(upfront);
    $("val-kitchendr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-kitchendr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-kitchendr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-kitchendr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-kitchendr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("kitchendr-upfront").addEventListener("input",render);
  render();
}
