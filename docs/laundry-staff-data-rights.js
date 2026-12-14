"use strict";
/* Derechos de datos del personal de lavanderia /
   laundry staff data (ola 85). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,24 M
   supuestos, adhesion supuesta declarada supuesta
   42 % supuesto, crecimiento supuesto 3 % supuesto,
   participacion supuesta 10 % supuesta, descuento
   supuesto 10 % supuesto, plazo supuesto 6 anos
   supuestos. Distinto del personal supuesto de
   limpieza supuesta (ola 84). Identico a
   crossover/laundry_staff_data_rights.py. */
const LAUNDRYDR_GROSS=0.24,LAUNDRYDR_OPTIN=0.42,LAUNDRYDR_GROWTH=0.03;
const LAUNDRYDR_SHARE=0.10,LAUNDRYDR_DISCOUNT=0.10,LAUNDRYDR_YEARS=6;
const LAUNDRYDR_LADDER=[1,2,3,6,8,10];
function laundrydrSharePv(share,years,gross=LAUNDRYDR_GROSS,
                    optIn=LAUNDRYDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+LAUNDRYDR_GROWTH,t-1)*share
      /Math.pow(1+LAUNDRYDR_DISCOUNT,t);
  return pv;}
function analyzeLaundryStaffDataRights(upfront=0.06){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=laundrydrSharePv(LAUNDRYDR_SHARE,LAUNDRYDR_YEARS);
  const pvGross=laundrydrSharePv(1,LAUNDRYDR_YEARS);
  const pvFirst1=laundrydrSharePv(LAUNDRYDR_SHARE,1);
  const pvNoOptIn=laundrydrSharePv(LAUNDRYDR_SHARE,LAUNDRYDR_YEARS,
                               LAUNDRYDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:LAUNDRYDR_GROSS*upfront/pv,
    breakevenOptIn:LAUNDRYDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:laundrydrSharePv(LAUNDRYDR_SHARE,8)-pv,
    ladder:LAUNDRYDR_LADDER.map((y)=>({years:y,
      pvShare:laundrydrSharePv(LAUNDRYDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeLaundryStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("laundrydr-upfront").value);
    const a=analyzeLaundryStaffDataRights(upfront);
    $("val-laundrydr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-laundrydr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-laundrydr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-laundrydr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-laundrydr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("laundrydr-upfront").addEventListener("input",render);
  render();
}
