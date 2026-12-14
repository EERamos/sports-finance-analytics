"use strict";
/* Derechos de datos del cuerpo tecnico / coaching data
   (ola 67). ILUSTRATIVO etiquetado: bruto supuesto
   inicial $0,92 M supuestos, adhesion supuesta declarada
   supuesta 50 % supuesto, crecimiento supuesto 8 %
   supuesto, participacion supuesta 16 % supuesta,
   descuento supuesto 10 % supuesto, plazo supuesto 7
   anos supuestos. Identico a
   crossover/coaching_data_rights.py. */
const CODR_GROSS=0.92,CODR_OPTIN=0.50,CODR_GROWTH=0.08;
const CODR_SHARE=0.16,CODR_DISCOUNT=0.10,CODR_YEARS=7;
const CODR_LADDER=[1,2,4,7,9,10];
function codrSharePv(share,years,gross=CODR_GROSS,
                    optIn=CODR_OPTIN){
  if(!(share>0)||!Number.isInteger(years)||years<1
     ||!(optIn>0&&optIn<=1))
    throw new Error("supuestos positivos, anos enteros");
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*optIn*Math.pow(1+CODR_GROWTH,t-1)*share
      /Math.pow(1+CODR_DISCOUNT,t);
  return pv;}
function analyzeCoachingDataRights(upfront=0.38){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=codrSharePv(CODR_SHARE,CODR_YEARS);
  const pvGross=codrSharePv(1,CODR_YEARS);
  const pvFirst1=codrSharePv(CODR_SHARE,1);
  const pvNoOptIn=codrSharePv(CODR_SHARE,CODR_YEARS,
                               CODR_GROSS,1);
  return {upfront,pvShare:pv,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:CODR_GROSS*upfront/pv,
    breakevenOptIn:CODR_OPTIN*upfront/pv,
    pvNoOptInHaircut:pvNoOptIn,
    optInCost:pvNoOptIn-pv,
    tailShareAfterYear1:(pv-pvFirst1)/pv,
    extension7To9:codrSharePv(CODR_SHARE,9)-pv,
    ladder:CODR_LADDER.map((y)=>({years:y,
      pvShare:codrSharePv(CODR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeCoachingDataRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("codr-upfront").value);
    const a=analyzeCoachingDataRights(upfront);
    $("val-codr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,2)+" M supuestos";
    $("out-codr-main").textContent="PV supuesto de la "
      +"participación supuesta $"+fmt(a.pvShare)
      +" M supuestos contra licencia supuesta $"
      +fmt(a.upfront,2)+" M supuestos";
    $("out-codr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+" % supuesta; "
      +"adhesion supuesta de equilibrio "
      +fmt(a.breakevenOptIn*100,1)+" % supuesto";
    $("out-codr-tail").textContent="la adhesion "
      +"supuesta declarada supuesta cuesta supuesta $"
      +fmt(a.optInCost)+" M supuestos de PV supuesto; "
      +"cola supuesta tras el año supuesto 1: "
      +fmt(a.tailShareAfterYear1*100,1)
      +" % supuesto del PV supuesto";
    $("out-codr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: $"+fmt(r.pvShare)
      +" M supuestos").join(" · ");
  }
  $("codr-upfront").addEventListener("input",render);
  render();
}
