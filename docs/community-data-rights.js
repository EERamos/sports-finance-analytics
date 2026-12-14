"use strict";
/* Derechos de datos comunitarios / community data
   (ola 62). ILUSTRATIVO etiquetado: bruto supuesto
   inicial $0,55 M supuestos, adhesion supuesta
   declarada supuesta 58 % supuesto, crecimiento
   supuesto 8 % supuesto, participacion supuesta 14 %
   supuesta, descuento supuesto 10 % supuesto, plazo
   supuesto 7 anos supuestos. Identico a
   crossover/community_data_rights.py. */
const CMDR_GROSS=0.55,CMDR_OPT_IN=0.58,CMDR_GROWTH=0.08;
const CMDR_SHARE=0.14,CMDR_DISCOUNT=0.10,CMDR_YEARS=7;
const CMDR_LADDER=[1,3,5,7,9,10];
function cmdrSharePv(share,years,gross=CMDR_GROSS,
                    optIn=CMDR_OPT_IN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+CMDR_GROWTH,t-1)*share
      /Math.pow(1+CMDR_DISCOUNT,t);
  return pv;}
function analyzeCommunityDataRights(upfront=0.28){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=cmdrSharePv(CMDR_SHARE,CMDR_YEARS);
  const pvGross=cmdrSharePv(1,CMDR_YEARS);
  const pvFirst1=cmdrSharePv(CMDR_SHARE,1);
  const pvNoOptIn=cmdrSharePv(CMDR_SHARE,CMDR_YEARS,
                             CMDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:CMDR_GROSS*upfront/pv,
    breakevenOptIn:CMDR_OPT_IN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension7To9:cmdrSharePv(CMDR_SHARE,9)-pv,
    ladder:CMDR_LADDER.map((y)=>({years:y,
      pvShare:cmdrSharePv(CMDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCommunityDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("cmdr-upfront").value);
    const a=analyzeCommunityDataRights(upfront);
    $("val-cmdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-cmdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-cmdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-cmdr-tail").textContent="la adhesion supuesta "
      +"declarada supuesta cuesta supuesto $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-cmdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("cmdr-upfront").addEventListener("input",render);
  render();
}
