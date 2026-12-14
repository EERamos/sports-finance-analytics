"use strict";
/* Derechos de datos del personal de flota / fleet
   staff data (ola 82). ILUSTRATIVO etiquetado: bruto
   supuesto inicial $0,34 M supuestos, adhesion
   supuesta declarada supuesta 48 % supuesto,
   crecimiento supuesto 3 % supuesto, participacion
   supuesta 10 % supuesta, descuento supuesto 10 %
   supuesto, plazo supuesto 6 anos supuestos. Distinto
   del personal supuesto de conduccion supuesta (ola
   81). Identico a
   crossover/fleet_staff_data_rights.py. */
const FSDR_GROSS=0.34,FSDR_OPTIN=0.48,FSDR_GROWTH=0.03;
const FSDR_SHARE=0.10,FSDR_DISCOUNT=0.10,FSDR_YEARS=6;
const FSDR_LADDER=[1,2,3,6,8,10];
function fsdrSharePv(share,years,gross=FSDR_GROSS,
                    optIn=FSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+FSDR_GROWTH,t-1)*share
      /Math.pow(1+FSDR_DISCOUNT,t);
  return pv;}
function analyzeFleetStaffDataRights(upfront=0.09){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=fsdrSharePv(FSDR_SHARE,FSDR_YEARS);
  const pvGross=fsdrSharePv(1,FSDR_YEARS);
  const pvFirst1=fsdrSharePv(FSDR_SHARE,1);
  const pvNoOptIn=fsdrSharePv(FSDR_SHARE,FSDR_YEARS,
                               FSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:FSDR_GROSS*upfront/pv,
    breakevenOptIn:FSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:fsdrSharePv(FSDR_SHARE,8)-pv,
    ladder:FSDR_LADDER.map((y)=>({years:y,
      pvShare:fsdrSharePv(FSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeFleetStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("fleetdr-upfront").value);
    const a=analyzeFleetStaffDataRights(upfront);
    $("val-fleetdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-fleetdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-fleetdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-fleetdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-fleetdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("fleetdr-upfront").addEventListener("input",render);
  render();
}
