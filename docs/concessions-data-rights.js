"use strict";
/* Derechos de datos de concesiones (ola 56). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,48 M supuestos,
   crecimiento supuesto 11 % supuesto, participacion
   supuesta 20 % supuesta, descuento supuesto 10 %
   supuesto. Identico a
   crossover/concessions_data_rights.py. */
const CDR_GROSS=0.48,CDR_GROWTH=0.11,CDR_SHARE=0.20;
const CDR_DISCOUNT=0.10,CDR_YEARS=5;
const CDR_LADDER=[1,3,5,7,9];
function cdrSharePv(share,years,gross=CDR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+CDR_GROWTH,t-1)*share
      /Math.pow(1+CDR_DISCOUNT,t);
  return pv;}
function analyzeConcessionsDataRights(upfront=0.52){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=cdrSharePv(CDR_SHARE,CDR_YEARS);
  const pvGross=cdrSharePv(1,CDR_YEARS);
  const pvFirst1=cdrSharePv(CDR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:CDR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension5To7:cdrSharePv(CDR_SHARE,7)-pv,
    ladder:CDR_LADDER.map((y)=>({years:y,
      pvShare:cdrSharePv(CDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeConcessionsDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("cdr-upfront").value);
    const a=analyzeConcessionsDataRights(upfront);
    $("val-cdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-cdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-cdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-cdr-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 5 a 7 años supuestos suma $"
      +fmt(a.extension5To7)+" M supuestos";
    $("out-cdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("cdr-upfront").addEventListener("input",render);
  render();
}
