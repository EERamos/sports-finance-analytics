"use strict";
/* Derechos de datos del programa de lealtad (ola 59).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $0,55 M supuestos, crecimiento supuesto 9 %
   supuesto, participacion supuesta 18 % supuesta,
   descuento supuesto 10 % supuesto, plazo supuesto 6
   anos supuestos. Identico a
   crossover/loyalty_program_data_rights.py. */
const LPDR_GROSS=0.55,LPDR_GROWTH=0.09,LPDR_SHARE=0.18;
const LPDR_DISCOUNT=0.10,LPDR_YEARS=6;
const LPDR_LADDER=[1,3,6,8,10];
function lpdrSharePv(share,years,gross=LPDR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+LPDR_GROWTH,t-1)*share
      /Math.pow(1+LPDR_DISCOUNT,t);
  return pv;}
function analyzeLoyaltyProgramDataRights(upfront=0.52){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=lpdrSharePv(LPDR_SHARE,LPDR_YEARS);
  const pvGross=lpdrSharePv(1,LPDR_YEARS);
  const pvFirst1=lpdrSharePv(LPDR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:LPDR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:lpdrSharePv(LPDR_SHARE,8)-pv,
    ladder:LPDR_LADDER.map((y)=>({years:y,
      pvShare:lpdrSharePv(LPDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeLoyaltyProgramDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("lpdr-upfront").value);
    const a=analyzeLoyaltyProgramDataRights(upfront);
    $("val-lpdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-lpdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-lpdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-lpdr-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 6 a 8 años supuestos suma $"
      +fmt(a.extension6To8)+" M supuestos";
    $("out-lpdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("lpdr-upfront").addEventListener("input",render);
  render();
}
