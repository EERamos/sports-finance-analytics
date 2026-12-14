"use strict";
/* Derechos de datos del personal de conduccion /
   driving staff data (ola 81). ILUSTRATIVO
   etiquetado: bruto supuesto inicial $0,38 M
   supuestos, adhesion supuesta declarada supuesta
   52 % supuesto, crecimiento supuesto 3 % supuesto,
   participacion supuesta 10 % supuesta, descuento
   supuesto 10 % supuesto, plazo supuesto 6 anos
   supuestos. Distinto del personal supuesto de
   transporte supuesto (ola 80). Identico a
   crossover/driving_staff_data_rights.py. */
const DSDR_GROSS=0.38,DSDR_OPTIN=0.52,DSDR_GROWTH=0.03;
const DSDR_SHARE=0.10,DSDR_DISCOUNT=0.10,DSDR_YEARS=6;
const DSDR_LADDER=[1,2,3,6,8,10];
function dsdrSharePv(share,years,gross=DSDR_GROSS,
                    optIn=DSDR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+DSDR_GROWTH,t-1)*share
      /Math.pow(1+DSDR_DISCOUNT,t);
  return pv;}
function analyzeDrivingStaffDataRights(upfront=0.10){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=dsdrSharePv(DSDR_SHARE,DSDR_YEARS);
  const pvGross=dsdrSharePv(1,DSDR_YEARS);
  const pvFirst1=dsdrSharePv(DSDR_SHARE,1);
  const pvNoOptIn=dsdrSharePv(DSDR_SHARE,DSDR_YEARS,
                               DSDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:DSDR_GROSS*upfront/pv,
    breakevenOptIn:DSDR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:dsdrSharePv(DSDR_SHARE,8)-pv,
    ladder:DSDR_LADDER.map((y)=>({years:y,
      pvShare:dsdrSharePv(DSDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeDrivingStaffDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("drivingdr-upfront").value);
    const a=analyzeDrivingStaffDataRights(upfront);
    $("val-drivingdr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-drivingdr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-drivingdr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-drivingdr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-drivingdr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("drivingdr-upfront").addEventListener("input",render);
  render();
}
