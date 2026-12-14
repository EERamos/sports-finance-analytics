"use strict";
/* Derechos de datos medicos / medical data
   (ola 65). ILUSTRATIVO etiquetado: bruto supuesto
   inicial $1,10 M supuestos, consentimiento supuesto
   declarado supuesto 45 % supuesto, crecimiento
   supuesto 6 % supuesto, participacion supuesta 14 %
   supuesta, descuento supuesto 10 % supuesto, plazo
   supuesto 6 anos supuestos. Identico a
   crossover/medical_data_rights.py. */
const MEDDR_GROSS=1.10,MDR_CONSENT=0.45,MEDDR_GROWTH=0.06;
const MEDDR_SHARE=0.14,MEDDR_DISCOUNT=0.10,MEDDR_YEARS=6;
const MEDDR_LADDER=[1,2,4,6,8,10];
function meddrSharePv(share,years,gross=MEDDR_GROSS,
                    consent=MDR_CONSENT){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(consent>0&&consent<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*consent*Math.pow(1+MEDDR_GROWTH,t-1)*share
      /Math.pow(1+MEDDR_DISCOUNT,t);
  return pv;}
function analyzeMedicalDataRights(upfront=0.42){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=meddrSharePv(MEDDR_SHARE,MEDDR_YEARS);
  const pvGross=meddrSharePv(1,MEDDR_YEARS);
  const pvFirst1=meddrSharePv(MEDDR_SHARE,1);
  const pvNoConsent=meddrSharePv(MEDDR_SHARE,MEDDR_YEARS,
                               MEDDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:MEDDR_GROSS*upfront/pv,
    breakevenConsent:MDR_CONSENT*upfront/pv,
    pvNoConsentHaircut:pvNoConsent,
    consentCost:pvNoConsent-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:meddrSharePv(MEDDR_SHARE,8)-pv,
    ladder:MEDDR_LADDER.map((y)=>({years:y,
      pvShare:meddrSharePv(MEDDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeMedicalDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("meddr-upfront").value);
    const a=analyzeMedicalDataRights(upfront);
    $("val-meddr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-meddr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-meddr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"consentimiento supuesto de equilibrio "
      +fmt(a.breakevenConsent*100,1)+" % supuesto";
    $("out-meddr-tail").textContent="el consentimiento "
      +"supuesto declarado supuesto cuesta supuesto $"
      +fmt(a.consentCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-meddr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("meddr-upfront").addEventListener("input",render);
  render();
}
