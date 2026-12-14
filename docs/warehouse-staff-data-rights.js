"use strict";
/* Derechos de datos del personal de almacen /
   warehouse staff data (ola 78). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,52 M
   supuestos, adhesion supuesta declarada supuesta
   59 % supuesto, crecimiento supuesto 5 % supuesto,
   participacion supuesta 10 % supuesta, descuento
   supuesto 10 % supuesto, plazo supuesto 6 anos
   supuestos. Distinto del personal supuesto de
   retail supuesto (ola 77) y del personal supuesto
   de merchandising supuesto (ola 76). Identico a
   crossover/warehouse_staff_data_rights.py. */
const WSDR_GROSS=0.52,WSDR_OPTIN=0.59,WSDR_GROWTH=0.05;
const WSDR_SHARE=0.10,WSDR_DISCOUNT=0.10,WSDR_YEARS=6;
const WSDR_LADDER=[1,2,3,6,8,10];
function wsdrSharePv(share,years,gross=WSDR_GROSS,
                    optIn=WSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+WSDR_GROWTH,t-1)*share
      /Math.pow(1+WSDR_DISCOUNT,t);
  return pv;}
function analyzeWarehouseStaffDataRights(upfront=0.15){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=wsdrSharePv(WSDR_SHARE,WSDR_YEARS);
  const pvGross=wsdrSharePv(1,WSDR_YEARS);
  const pvFirst1=wsdrSharePv(WSDR_SHARE,1);
  const pvNoOptIn=wsdrSharePv(WSDR_SHARE,WSDR_YEARS,
                               WSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:WSDR_GROSS*upfront/pv,
    breakevenOptIn:WSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:wsdrSharePv(WSDR_SHARE,8)-pv,
    ladder:WSDR_LADDER.map((y)=>({years:y,
      pvShare:wsdrSharePv(WSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeWarehouseStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("warehousedr-upfront").value);
    const a=analyzeWarehouseStaffDataRights(upfront);
    $("val-warehousedr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-warehousedr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-warehousedr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-warehousedr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-warehousedr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("warehousedr-upfront").addEventListener("input",render);
  render();
}
