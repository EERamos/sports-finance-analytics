"use strict";
/* Derechos de datos biometricos / wearable (ola 51).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $0,50 M supuestos, crecimiento supuesto 15 %
   supuesto, participacion supuesta 30 % supuesta,
   descuento supuesto 12 % supuesto. Identico a
   crossover/biometric_data_rights.py. */
const BDR_GROSS=0.50,BDR_GROWTH=0.15,BDR_SHARE=0.30;
const BDR_DISCOUNT=0.12,BDR_YEARS=6;
const BDR_LADDER=[1,3,6,8,10];
function bdrSharePv(share,years,gross=BDR_GROSS){
  if(!(share>0)||!Number.isInteger(years)||years<1)
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+BDR_GROWTH,t-1)*share
      /Math.pow(1+BDR_DISCOUNT,t);
  return pv;}
function analyzeBiometricDataRights(upfront=0.70){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=bdrSharePv(BDR_SHARE,BDR_YEARS);
  const pvGross=bdrSharePv(1,BDR_YEARS);
  const pvFirst1=bdrSharePv(BDR_SHARE,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:BDR_GROSS*upfront/pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To10:bdrSharePv(BDR_SHARE,10)-pv,
    ladder:BDR_LADDER.map((y)=>({years:y,
      pvShare:bdrSharePv(BDR_SHARE,y)}))};}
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
