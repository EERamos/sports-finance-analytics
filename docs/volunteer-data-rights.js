"use strict";
/* Derechos de datos de voluntarios / volunteer data
   (ola 63). ILUSTRATIVO etiquetado: bruto supuesto
   inicial $0,42 M supuestos, adhesion supuesta
   declarada supuesta 66 % supuesto, crecimiento
   supuesto 7 % supuesto, participacion supuesta 13 %
   supuesta, descuento supuesto 10 % supuesto, plazo
   supuesto 6 anos supuestos. Identico a
   crossover/volunteer_data_rights.py. */
const VOLDR_GROSS=0.42,VDR_OPT_IN=0.66,VOLDR_GROWTH=0.07;
const VOLDR_SHARE=0.13,VOLDR_DISCOUNT=0.10,VOLDR_YEARS=6;
const VOLDR_LADDER=[1,2,4,6,8,10];
function voldrSharePv(share,years,gross=VOLDR_GROSS,
                    optIn=VDR_OPT_IN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+VOLDR_GROWTH,t-1)*share
      /Math.pow(1+VOLDR_DISCOUNT,t);
  return pv;}
function analyzeVolunteerDataRights(upfront=0.18){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=voldrSharePv(VOLDR_SHARE,VOLDR_YEARS);
  const pvGross=voldrSharePv(1,VOLDR_YEARS);
  const pvFirst1=voldrSharePv(VOLDR_SHARE,1);
  const pvNoOptIn=voldrSharePv(VOLDR_SHARE,VOLDR_YEARS,
                             VOLDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:VOLDR_GROSS*upfront/pv,
    breakevenOptIn:VDR_OPT_IN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:voldrSharePv(VOLDR_SHARE,8)-pv,
    ladder:VOLDR_LADDER.map((y)=>({years:y,
      pvShare:voldrSharePv(VOLDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeVolunteerDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("voldr-upfront").value);
    const a=analyzeVolunteerDataRights(upfront);
    $("val-voldr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-voldr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-voldr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-voldr-tail").textContent="la adhesion supuesta "
      +"declarada supuesta cuesta supuesto $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-voldr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("voldr-upfront").addEventListener("input",render);
  render();
}
