"use strict";
/* Derechos de datos de rendimiento (ola 50).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $0,90 M supuestos, crecimiento supuesto 12 %
   supuesto, participacion supuesta 35 % supuesta,
   descuento supuesto 10 % supuesto. Identico a
   crossover/performance_data_rights.py. */
const PDR_GROSS=0.90,PDR_GROWTH=0.12,PDR_SHARE=0.35;
const PDR_DISCOUNT=0.10,PDR_YEARS=5;
const PDR_LADDER=[1,3,5,8,10];
function pdrSharePv(share,years,gross=PDR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+PDR_GROWTH,t-1)*share
      /Math.pow(1+PDR_DISCOUNT,t);
  return pv;}
function analyzePerformanceDataRights(upfront=1.20){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=pdrSharePv(PDR_SHARE,PDR_YEARS);
  const pvGross=pdrSharePv(1,PDR_YEARS);
  const pvFirst1=pdrSharePv(PDR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:PDR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension5To10:pdrSharePv(PDR_SHARE,10)-pv,
    ladder:PDR_LADDER.map((y)=>({years:y,
      pvShare:pdrSharePv(PDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePerformanceDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("pdr-upfront").value);
    const a=analyzePerformanceDataRights(upfront);
    $("val-pdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-pdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-pdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-pdr-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 5 a 10 años supuestos suma $"
      +fmt(a.extension5To10)+" M supuestos";
    $("out-pdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("pdr-upfront").addEventListener("input",render);
  render();
}
