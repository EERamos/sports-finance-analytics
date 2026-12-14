"use strict";
/* Derechos de datos biometricos / wearable (ola 51).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $0,50 M supuestos, crecimiento supuesto 15 %
   supuesto, participacion supuesta 30 % supuesta,
   descuento supuesto 12 % supuesto. Identico a
   crossover/biometric_data_rights.py. */
const BIODR_GROSS=0.50,BIODR_GROWTH=0.15,BIODR_SHARE=0.30;
const BIODR_DISCOUNT=0.12,BIODR_YEARS=6;
const BIODR_LADDER=[1,3,6,8,10];
function biodrSharePv(share,years,gross=BIODR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+BIODR_GROWTH,t-1)*share
      /Math.pow(1+BIODR_DISCOUNT,t);
  return pv;}
function analyzeBiometricDataRights(upfront=0.70){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=biodrSharePv(BIODR_SHARE,BIODR_YEARS);
  const pvGross=biodrSharePv(1,BIODR_YEARS);
  const pvFirst1=biodrSharePv(BIODR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:BIODR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To10:biodrSharePv(BIODR_SHARE,10)-pv,
    ladder:BIODR_LADDER.map((y)=>({years:y,
      pvShare:biodrSharePv(BIODR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeBiometricDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("bmd-upfront").value);
    const a=analyzeBiometricDataRights(upfront);
    $("val-bmd-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-bmd-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-bmd-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; bruto "
      +"supuesto inicial de equilibrio $"
      +fmt(a.breakevenGrossYear1)+" M supuestos";
    $("out-bmd-tail").textContent="cola supuesta tras el "
      +"año supuesto 1: "+fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto; extender supuesto "
      +"de 6 a 10 años supuestos suma $"
      +fmt(a.extension6To10)+" M supuestos";
    $("out-bmd-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("bmd-upfront").addEventListener("input",render);
  render();
}
