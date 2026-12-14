"use strict";
/* Derechos de datos del personal / staff data
   (ola 64). ILUSTRATIVO etiquetado: bruto supuesto
   inicial $0,75 M supuestos, adhesion supuesta
   declarada supuesta 60 % supuesto, crecimiento
   supuesto 8 % supuesto, participacion supuesta 11 %
   supuesta, descuento supuesto 10 % supuesto, plazo
   supuesto 7 anos supuestos. Identico a
   crossover/staff_data_rights.py. */
const STDR_GROSS=0.75,SDR_OPT_IN=0.60,STDR_GROWTH=0.08;
const STDR_SHARE=0.11,STDR_DISCOUNT=0.10,STDR_YEARS=7;
const STDR_LADDER=[1,2,4,6,8,10];
function stdrSharePv(share,years,gross=STDR_GROSS,
                    optIn=SDR_OPT_IN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+STDR_GROWTH,t-1)*share
      /Math.pow(1+STDR_DISCOUNT,t);
  return pv;}
function analyzeStaffDataRights(upfront=0.30){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=stdrSharePv(STDR_SHARE,STDR_YEARS);
  const pvGross=stdrSharePv(1,STDR_YEARS);
  const pvFirst1=stdrSharePv(STDR_SHARE,1);
  const pvNoOptIn=stdrSharePv(STDR_SHARE,STDR_YEARS,
                             STDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:STDR_GROSS*upfront/pv,
    breakevenOptIn:SDR_OPT_IN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension7To9:stdrSharePv(STDR_SHARE,9)-pv,
    ladder:STDR_LADDER.map((y)=>({years:y,
      pvShare:stdrSharePv(STDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("staffdr-upfront").value);
    const a=analyzeStaffDataRights(upfront);
    $("val-staffdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-staffdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-staffdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-staffdr-tail").textContent="la adhesion supuesta "
      +"declarada supuesta cuesta supuesto $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-staffdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("staffdr-upfront").addEventListener("input",render);
  render();
}
