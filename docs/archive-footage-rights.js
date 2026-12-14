"use strict";
/* Derechos de archivo audiovisual (ola 45). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,60 M supuestos,
   decaimiento supuesto 5 % supuesto, participacion
   supuesta 50 % supuesta, descuento supuesto 10 %
   supuesto. Identico a
   crossover/archive_footage_rights.py. */
const AFR_GROSS=0.60,AFR_DECAY=0.05,AFR_SHARE=0.50;
const AFR_DISCOUNT=0.10,AFR_YEARS=10;
const AFR_LADDER=[3,5,10,15,20];
function afrSharePv(share,years,gross=AFR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1-AFR_DECAY,t-1)*share
      /Math.pow(1+AFR_DISCOUNT,t);
  return pv;}
function analyzeArchiveFootageRights(upfront=1.0){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=afrSharePv(AFR_SHARE,AFR_YEARS);
  const pvGross=afrSharePv(1,AFR_YEARS);
  const pvFirst5=afrSharePv(AFR_SHARE,5);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:AFR_GROSS*upfront/pv,
    tailShareAfterYear5:(pv-pvFirst5)/pv,
    ladder:AFR_LADDER.map((y)=>({years:y,
      pvShare:afrSharePv(AFR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeArchiveFootageRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("afr-upfront").value);
    const a=analyzeArchiveFootageRights(upfront);
    $("val-afr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,1)+" M supuestos";
    $("out-afr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,1)+" M supuestos";
    $("out-afr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)
      +" % supuesta; bruto supuesto inicial de "
      +"equilibrio $"+fmt(a.breakevenGrossYear1)
      +" M supuestos";
    $("out-afr-tail").textContent="cola supuesta tras el "
      +"año supuesto 5: "+fmt(a.tailShareAfterYear5*100,1)
      +" % supuesto del PV supuesto";
    $("out-afr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("afr-upfront").addEventListener("input",render);
  render();
}
