"use strict";
/* Derechos de datos de aficionados / CRM (ola 54).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $0,65 M supuestos, crecimiento supuesto 12 %
   supuesto, participacion supuesta 20 % supuesta,
   descuento supuesto 10 % supuesto. Identico a
   crossover/fan_crm_data_rights.py. */
const FCD_GROSS=0.65,FCD_GROWTH=0.12,FCD_SHARE=0.20;
const FCD_DISCOUNT=0.10,FCD_YEARS=7;
const FCD_LADDER=[1,3,5,7,9];
function fcdSharePv(share,years,gross=FCD_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+FCD_GROWTH,t-1)*share
      /Math.pow(1+FCD_DISCOUNT,t);
  return pv;}
function analyzeFanCrmDataRights(upfront=0.85){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=fcdSharePv(FCD_SHARE,FCD_YEARS);
  const pvGross=fcdSharePv(1,FCD_YEARS);
  const pvFirst1=fcdSharePv(FCD_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:FCD_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension7To9:fcdSharePv(FCD_SHARE,9)-pv,
    ladder:FCD_LADDER.map((y)=>({years:y,
      pvShare:fcdSharePv(FCD_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeFanCrmDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("fcd-upfront").value);
    const a=analyzeFanCrmDataRights(upfront);
    $("val-fcd-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-fcd-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-fcd-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-fcd-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 7 a 9 años supuestos suma $"
      +fmt(a.extension7To9)+" M supuestos";
    $("out-fcd-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("fcd-upfront").addEventListener("input",render);
  render();
}
