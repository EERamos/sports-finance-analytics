"use strict";
/* Derechos de datos de arbitraje / VAR (ola 52).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $0,80 M supuestos, crecimiento supuesto 10 % supuesto,
   participacion supuesta 25 % supuesta, descuento
   supuesto 11 % supuesto. Identico a
   crossover/officiating_var_data_rights.py. */
const OVD_GROSS=0.80,OVD_GROWTH=0.10,OVD_SHARE=0.25;
const OVD_DISCOUNT=0.11,OVD_YEARS=7;
const OVD_LADDER=[1,3,5,7,10];
function ovdSharePv(share,years,gross=OVD_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+OVD_GROWTH,t-1)*share
      /Math.pow(1+OVD_DISCOUNT,t);
  return pv;}
function analyzeOfficiatingVarDataRights(upfront=0.90){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=ovdSharePv(OVD_SHARE,OVD_YEARS);
  const pvGross=ovdSharePv(1,OVD_YEARS);
  const pvFirst1=ovdSharePv(OVD_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:OVD_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension7To10:ovdSharePv(OVD_SHARE,10)-pv,
    ladder:OVD_LADDER.map((y)=>({years:y,
      pvShare:ovdSharePv(OVD_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeOfficiatingVarDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("ovd-upfront").value);
    const a=analyzeOfficiatingVarDataRights(upfront);
    $("val-ovd-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-ovd-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-ovd-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-ovd-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 7 a 10 años supuestos suma $"
      +fmt(a.extension7To10)+" M supuestos";
    $("out-ovd-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("ovd-upfront").addEventListener("input",render);
  render();
}
