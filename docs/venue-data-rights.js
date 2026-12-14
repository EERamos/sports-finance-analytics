"use strict";
/* Derechos de datos del estadio / venue (ola 53).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $1,00 M supuestos, crecimiento supuesto 8 % supuesto,
   participacion supuesta 20 % supuesta, descuento
   supuesto 10 % supuesto. Identico a
   crossover/venue_data_rights.py. */
const VDR_GROSS=1.00,VDR_GROWTH=0.08,VDR_SHARE=0.20;
const VDR_DISCOUNT=0.10,VDR_YEARS=8;
const VDR_LADDER=[1,3,5,8,10];
function vdrSharePv(share,years,gross=VDR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+VDR_GROWTH,t-1)*share
      /Math.pow(1+VDR_DISCOUNT,t);
  return pv;}
function analyzeVenueDataRights(upfront=1.10){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=vdrSharePv(VDR_SHARE,VDR_YEARS);
  const pvGross=vdrSharePv(1,VDR_YEARS);
  const pvFirst1=vdrSharePv(VDR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:VDR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension8To10:vdrSharePv(VDR_SHARE,10)-pv,
    ladder:VDR_LADDER.map((y)=>({years:y,
      pvShare:vdrSharePv(VDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeVenueDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("vdr-upfront").value);
    const a=analyzeVenueDataRights(upfront);
    $("val-vdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-vdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-vdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-vdr-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 8 a 10 años supuestos suma $"
      +fmt(a.extension8To10)+" M supuestos";
    $("out-vdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("vdr-upfront").addEventListener("input",render);
  render();
}
