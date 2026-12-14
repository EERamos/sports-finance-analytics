"use strict";
/* Derechos de datos / feed (ola 47). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $1,20 M supuestos,
   crecimiento supuesto 15 % supuesto, participacion
   supuesta 40 % supuesta, descuento supuesto 10 %
   supuesto. Identico a crossover/data_rights_feed.py. */
const DRF_GROSS=1.20,DRF_GROWTH=0.15,DRF_SHARE=0.40;
const DRF_DISCOUNT=0.10,DRF_YEARS=4;
const DRF_LADDER=[1,2,4,6,8];
function drfSharePv(share,years,gross=DRF_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+DRF_GROWTH,t-1)*share
      /Math.pow(1+DRF_DISCOUNT,t);
  return pv;}
function analyzeDataRightsFeed(upfront=1.60){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=drfSharePv(DRF_SHARE,DRF_YEARS);
  const pvGross=drfSharePv(1,DRF_YEARS);
  const pvFirst1=drfSharePv(DRF_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:DRF_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension4To8:drfSharePv(DRF_SHARE,8)-pv,
    ladder:DRF_LADDER.map((y)=>({years:y,
      pvShare:drfSharePv(DRF_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeDataRightsFeed};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("drf-upfront").value);
    const a=analyzeDataRightsFeed(upfront);
    $("val-drf-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-drf-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-drf-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)
      +" % supuesta; bruto supuesto inicial de "
      +"equilibrio $"+fmt(a.breakevenGrossYear1)
      +" M supuestos";
    $("out-drf-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 4 a 8 años supuestos suma $"
      +fmt(a.extension4To8)+" M supuestos";
    $("out-drf-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("drf-upfront").addEventListener("input",render);
  render();
}
