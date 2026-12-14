"use strict";
/* Derechos de datos para scouting (ola 49). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,60 M supuestos,
   crecimiento supuesto 8 % supuesto, participacion
   supuesta 40 % supuesta, descuento supuesto 10 %
   supuesto. Identico a crossover/scouting_data_rights.py. */
const SDR_GROSS=0.60,SDR_GROWTH=0.08,SDR_SHARE=0.40;
const SDR_DISCOUNT=0.10,SDR_YEARS=4;
const SDR_LADDER=[1,2,4,6,8];
function sdrSharePv(share,years,gross=SDR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+SDR_GROWTH,t-1)*share
      /Math.pow(1+SDR_DISCOUNT,t);
  return pv;}
function analyzeScoutingDataRights(upfront=0.80){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=sdrSharePv(SDR_SHARE,SDR_YEARS);
  const pvGross=sdrSharePv(1,SDR_YEARS);
  const pvFirst1=sdrSharePv(SDR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:SDR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension4To8:sdrSharePv(SDR_SHARE,8)-pv,
    ladder:SDR_LADDER.map((y)=>({years:y,
      pvShare:sdrSharePv(SDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeScoutingDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("sdr-upfront").value);
    const a=analyzeScoutingDataRights(upfront);
    $("val-sdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-sdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-sdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)
      +" % supuesta; bruto supuesto inicial de "
      +"equilibrio $"+fmt(a.breakevenGrossYear1)
      +" M supuestos";
    $("out-sdr-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 4 a 8 años supuestos suma $"
      +fmt(a.extension4To8)+" M supuestos";
    $("out-sdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("sdr-upfront").addEventListener("input",render);
  render();
}
