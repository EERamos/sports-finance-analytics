"use strict";
/* Derechos de datos de boleteria (ola 55). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,55 M supuestos,
   crecimiento supuesto 9 % supuesto, participacion
   supuesta 22 % supuesta, descuento supuesto 10 %
   supuesto. Identico a
   crossover/ticketing_data_rights.py. */
const TDR_GROSS=0.55,TDR_GROWTH=0.09,TDR_SHARE=0.22;
const TDR_DISCOUNT=0.10,TDR_YEARS=6;
const TDR_LADDER=[1,3,5,6,8];
function tdrSharePv(share,years,gross=TDR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+TDR_GROWTH,t-1)*share
      /Math.pow(1+TDR_DISCOUNT,t);
  return pv;}
function analyzeTicketingDataRights(upfront=0.68){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=tdrSharePv(TDR_SHARE,TDR_YEARS);
  const pvGross=tdrSharePv(1,TDR_YEARS);
  const pvFirst1=tdrSharePv(TDR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:TDR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:tdrSharePv(TDR_SHARE,8)-pv,
    ladder:TDR_LADDER.map((y)=>({years:y,
      pvShare:tdrSharePv(TDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeTicketingDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("tdr-upfront").value);
    const a=analyzeTicketingDataRights(upfront);
    $("val-tdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-tdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-tdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-tdr-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 6 a 8 años supuestos suma $"
      +fmt(a.extension6To8)+" M supuestos";
    $("out-tdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("tdr-upfront").addEventListener("input",render);
  render();
}
