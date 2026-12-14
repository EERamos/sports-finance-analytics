"use strict";
/* Derechos de datos de estacionamiento (ola 57).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $0,34 M supuestos, crecimiento supuesto 13 %
   supuesto, participacion supuesta 18 % supuesta,
   descuento supuesto 10 % supuesto. Identico a
   crossover/parking_data_rights.py. */
const PKDR_GROSS=0.34,PKDR_GROWTH=0.13,PKDR_SHARE=0.18;
const PKDR_DISCOUNT=0.10,PKDR_YEARS=5;
const PKDR_LADDER=[1,3,5,7,9];
function pkdrSharePv(share,years,gross=PKDR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+PKDR_GROWTH,t-1)*share
      /Math.pow(1+PKDR_DISCOUNT,t);
  return pv;}
function analyzeParkingDataRights(upfront=0.38){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=pkdrSharePv(PKDR_SHARE,PKDR_YEARS);
  const pvGross=pkdrSharePv(1,PKDR_YEARS);
  const pvFirst1=pkdrSharePv(PKDR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:PKDR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension5To7:pkdrSharePv(PKDR_SHARE,7)-pv,
    ladder:PKDR_LADDER.map((y)=>({years:y,
      pvShare:pkdrSharePv(PKDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeParkingDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("pkdr-upfront").value);
    const a=analyzeParkingDataRights(upfront);
    $("val-pkdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-pkdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-pkdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-pkdr-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 5 a 7 años supuestos suma $"
      +fmt(a.extension5To7)+" M supuestos";
    $("out-pkdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("pkdr-upfront").addEventListener("input",render);
  render();
}
