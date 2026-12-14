"use strict";
/* Derechos de datos del personal de logistica /
   logistics staff data (ola 79). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,50 M
   supuestos, adhesion supuesta declarada supuesta
   58 % supuesto, crecimiento supuesto 5 % supuesto,
   participacion supuesta 10 % supuesta, descuento
   supuesto 10 % supuesto, plazo supuesto 6 anos
   supuestos. Distinto del personal supuesto de
   almacen supuesto (ola 78) y del personal supuesto
   de retail supuesto (ola 77). Identico a
   crossover/logistics_staff_data_rights.py. */
const LSDR_GROSS=0.50,LSDR_OPTIN=0.58,LSDR_GROWTH=0.05;
const LSDR_SHARE=0.10,LSDR_DISCOUNT=0.10,LSDR_YEARS=6;
const LSDR_LADDER=[1,2,3,6,8,10];
function lsdrSharePv(share,years,gross=LSDR_GROSS,
                    optIn=LSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+LSDR_GROWTH,t-1)*share
      /Math.pow(1+LSDR_DISCOUNT,t);
  return pv;}
function analyzeLogisticsStaffDataRights(upfront=0.14){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=lsdrSharePv(LSDR_SHARE,LSDR_YEARS);
  const pvGross=lsdrSharePv(1,LSDR_YEARS);
  const pvFirst1=lsdrSharePv(LSDR_SHARE,1);
  const pvNoOptIn=lsdrSharePv(LSDR_SHARE,LSDR_YEARS,
                               LSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:LSDR_GROSS*upfront/pv,
    breakevenOptIn:LSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:lsdrSharePv(LSDR_SHARE,8)-pv,
    ladder:LSDR_LADDER.map((y)=>({years:y,
      pvShare:lsdrSharePv(LSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeLogisticsStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("logisticsdr-upfront").value);
    const a=analyzeLogisticsStaffDataRights(upfront);
    $("val-logisticsdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-logisticsdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-logisticsdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-logisticsdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-logisticsdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("logisticsdr-upfront").addEventListener("input",render);
  render();
}
