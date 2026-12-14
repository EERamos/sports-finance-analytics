"use strict";
/* Derechos de datos de retail/merch (ola 58).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $0,40 M supuestos, crecimiento supuesto 12 %
   supuesto, participacion supuesta 20 % supuesta,
   descuento supuesto 10 % supuesto. Identico a
   crossover/retail_merch_data_rights.py. */
const RMDR_GROSS=0.40,RMDR_GROWTH=0.12,RMDR_SHARE=0.20;
const RMDR_DISCOUNT=0.10,RMDR_YEARS=5;
const RMDR_LADDER=[1,3,5,7,9];
function rmdrSharePv(share,years,gross=RMDR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+RMDR_GROWTH,t-1)*share
      /Math.pow(1+RMDR_DISCOUNT,t);
  return pv;}
function analyzeRetailMerchDataRights(upfront=0.46){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=rmdrSharePv(RMDR_SHARE,RMDR_YEARS);
  const pvGross=rmdrSharePv(1,RMDR_YEARS);
  const pvFirst1=rmdrSharePv(RMDR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:RMDR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension5To7:rmdrSharePv(RMDR_SHARE,7)-pv,
    ladder:RMDR_LADDER.map((y)=>({years:y,
      pvShare:rmdrSharePv(RMDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeRetailMerchDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("rmdr-upfront").value);
    const a=analyzeRetailMerchDataRights(upfront);
    $("val-rmdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-rmdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-rmdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-rmdr-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 5 a 7 años supuestos suma $"
      +fmt(a.extension5To7)+" M supuestos";
    $("out-rmdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("rmdr-upfront").addEventListener("input",render);
  render();
}
