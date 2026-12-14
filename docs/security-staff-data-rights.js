"use strict";
/* Derechos de datos del personal de seguridad /
   security staff data (ola 72). ILUSTRATIVO etiquetado:
   bruto supuesto inicial $0,58 M supuestos, adhesion
   supuesta declarada supuesta 58 % supuesto,
   crecimiento supuesto 5 % supuesto, participacion
   supuesta 11 % supuesta, descuento supuesto 10 %
   supuesto, plazo supuesto 6 anos supuestos. Identico a
   crossover/security_staff_data_rights.py. */
const SSDR_GROSS=0.58,SSDR_OPTIN=0.58,SSDR_GROWTH=0.05;
const SSDR_SHARE=0.11,SSDR_DISCOUNT=0.10,SSDR_YEARS=6;
const SSDR_LADDER=[1,2,3,6,8,10];
function ssdrSharePv(share,years,gross=SSDR_GROSS,
                    optIn=SSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+SSDR_GROWTH,t-1)*share
      /Math.pow(1+SSDR_DISCOUNT,t);
  return pv;}
function analyzeSecurityStaffDataRights(upfront=0.17){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=ssdrSharePv(SSDR_SHARE,SSDR_YEARS);
  const pvGross=ssdrSharePv(1,SSDR_YEARS);
  const pvFirst1=ssdrSharePv(SSDR_SHARE,1);
  const pvNoOptIn=ssdrSharePv(SSDR_SHARE,SSDR_YEARS,
                               SSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:SSDR_GROSS*upfront/pv,
    breakevenOptIn:SSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:ssdrSharePv(SSDR_SHARE,8)-pv,
    ladder:SSDR_LADDER.map((y)=>({years:y,
      pvShare:ssdrSharePv(SSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeSecurityStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("secdr-upfront").value);
    const a=analyzeSecurityStaffDataRights(upfront);
    $("val-secdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-secdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-secdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-secdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-secdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("secdr-upfront").addEventListener("input",render);
  render();
}
