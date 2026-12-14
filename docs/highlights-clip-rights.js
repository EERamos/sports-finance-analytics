"use strict";
/* Derechos de clips de highlights (ola 46). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,90 M supuestos,
   decaimiento supuesto 40 % supuesto, participacion
   supuesta 50 % supuesta, descuento supuesto 10 %
   supuesto. Identico a
   crossover/highlights_clip_rights.py. */
const HCR_GROSS=0.90,HCR_DECAY=0.40,HCR_SHARE=0.50;
const HCR_DISCOUNT=0.10,HCR_YEARS=3;
const HCR_LADDER=[1,2,3,5,10];
function hcrSharePv(share,years,gross=HCR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1-HCR_DECAY,t-1)*share
      /Math.pow(1+HCR_DISCOUNT,t);
  return pv;}
function analyzeHighlightsClipRights(upfront=0.50){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=hcrSharePv(HCR_SHARE,HCR_YEARS);
  const pvGross=hcrSharePv(1,HCR_YEARS);
  const pvFirst1=hcrSharePv(HCR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:HCR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    ladder:HCR_LADDER.map((y)=>({years:y,
      pvShare:hcrSharePv(HCR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeHighlightsClipRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("hcr-upfront").value);
    const a=analyzeHighlightsClipRights(upfront);
    $("val-hcr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-hcr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-hcr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)
      +" % supuesta; bruto supuesto inicial de "
      +"equilibrio $"+fmt(a.breakevenGrossYear1)
      +" M supuestos";
    $("out-hcr-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-hcr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("hcr-upfront").addEventListener("input",render);
  render();
}
