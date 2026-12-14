"use strict";
/* Derechos de datos juveniles / youth data (ola 61).
   ILUSTRATIVO etiquetado: bruto supuesto inicial
   $0,35 M supuestos, consentimiento supuesto declarado
   supuesto 72 % supuesto, crecimiento supuesto 10 %
   supuesto, participacion supuesta 16 % supuesta,
   descuento supuesto 10 % supuesto, plazo supuesto 6
   anos supuestos. Identico a
   crossover/youth_data_rights.py. */
const YDR_GROSS=0.35,YDR_CONSENT=0.72,YDR_GROWTH=0.10;
const YDR_SHARE=0.16,YDR_DISCOUNT=0.10,YDR_YEARS=6;
const YDR_LADDER=[1,3,6,8,10];
function ydrSharePv(share,years,gross=YDR_GROSS,
                    consent=YDR_CONSENT){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(consent>0&&consent<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*consent*Math.pow(1+YDR_GROWTH,t-1)*share
      /Math.pow(1+YDR_DISCOUNT,t);
  return pv;}
function analyzeYouthDataRights(upfront=0.20){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=ydrSharePv(YDR_SHARE,YDR_YEARS);
  const pvGross=ydrSharePv(1,YDR_YEARS);
  const pvFirst1=ydrSharePv(YDR_SHARE,1);
  const pvNoConsent=ydrSharePv(YDR_SHARE,YDR_YEARS,
                               YDR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:YDR_GROSS*upfront/pv,
    breakevenConsent:YDR_CONSENT*upfront/pv,
    pvNoConsentHaircut:pvNoConsent,
    consentCost:pvNoConsent-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension6To8:ydrSharePv(YDR_SHARE,8)-pv,
    ladder:YDR_LADDER.map((y)=>({years:y,
      pvShare:ydrSharePv(YDR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeYouthDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("ydr-upfront").value);
    const a=analyzeYouthDataRights(upfront);
    $("val-ydr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-ydr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-ydr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"consentimiento supuesto de equilibrio "
      +fmt(a.breakevenConsent*100,1)+" % supuesto";
    $("out-ydr-tail").textContent="el consentimiento "
      +"supuesto declarado supuesto cuesta supuesto $"
      +fmt(a.consentCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-ydr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("ydr-upfront").addEventListener("input",render);
  render();
}
