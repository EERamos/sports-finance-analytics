"use strict";
/* Derechos de datos del museo / museum data (ola 60).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $0,48 M supuestos, crecimiento supuesto 7 %
   supuesto, participacion supuesta 18 % supuesta,
   descuento supuesto 10 % supuesto, plazo supuesto 5
   anos supuestos. Identico a
   crossover/museum_data_rights.py. */
const MDR_GROSS=0.48,MDR_GROWTH=0.07,MDR_SHARE=0.18;
const MDR_DISCOUNT=0.10,MDR_YEARS=5;
const MDR_LADDER=[1,3,5,7,10];
function mdrSharePv(share,years,gross=MDR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+MDR_GROWTH,t-1)*share
      /Math.pow(1+MDR_DISCOUNT,t);
  return pv;}
function analyzeMuseumDataRights(upfront=0.40){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=mdrSharePv(MDR_SHARE,MDR_YEARS);
  const pvGross=mdrSharePv(1,MDR_YEARS);
  const pvFirst1=mdrSharePv(MDR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:MDR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension5To7:mdrSharePv(MDR_SHARE,7)-pv,
    ladder:MDR_LADDER.map((y)=>({years:y,
      pvShare:mdrSharePv(MDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeMuseumDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("mdr-upfront").value);
    const a=analyzeMuseumDataRights(upfront);
    $("val-mdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-mdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-mdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-mdr-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 5 a 7 años supuestos suma $"
      +fmt(a.extension5To7)+" M supuestos";
    $("out-mdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("mdr-upfront").addEventListener("input",render);
  render();
}
