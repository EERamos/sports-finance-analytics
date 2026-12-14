"use strict";
/* Derechos de documental all-access (ola 42).
   ILUSTRATIVO etiquetado: ingreso bruto supuesto $8 M
   supuestos decayendo 25 % supuesto, participacion
   supuesta 15 % supuesta, descuento supuesto 10 %
   supuesto, plazo supuesto 5 anos supuestos. Identico
   a crossover/documentary_rights.py. */
const DOCR_GROSS=8,DOCR_DECAY=0.25,DOCR_SHARE=0.15;
const DOCR_DISCOUNT=0.10,DOCR_YEARS=5;
const DOCR_LADDER=[1,3,5,8,10];
function docrPv(share,years){
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=DOCR_GROSS*Math.pow(1-DOCR_DECAY,t-1)*share
      /Math.pow(1+DOCR_DISCOUNT,t);
  return pv;}
function analyzeDocumentaryRights(upfront=2.5){
  if(!(upfront>0)) throw new Error("supuestos positivos");
  const pv=docrPv(DOCR_SHARE,DOCR_YEARS);
  const pvGross=docrPv(1,DOCR_YEARS);
  return {upfront,share:DOCR_SHARE,years:DOCR_YEARS,
    pvShare:pv,pvGross,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenGrossYear1:DOCR_GROSS*upfront/pv,
    ladder:DOCR_LADDER.map((y)=>({years:y,
      pvShare:docrPv(DOCR_SHARE,y)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeDocumentaryRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("docr-upfront").value);
    const a=analyzeDocumentaryRights(upfront);
    $("val-docr-upfront").textContent=
      "pago unico supuesto $"+fmt(upfront,1)
      +" M supuestos";
    $("out-docr-main").textContent="PV supuesto de la "
      +"participacion supuesta $"+fmt(a.pvShare)
      +" M supuestos contra pago unico supuesto $"
      +fmt(a.upfront,1)+" M supuestos (diferencia "
      +"supuesta $"+fmt(a.gap)+" M supuestos)";
    $("out-docr-breakeven").textContent="participacion "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100)+"% supuesta; ingreso "
      +"bruto supuesto de equilibrio del primer ano "
      +"supuesto $"+fmt(a.breakevenGrossYear1)
      +" M supuestos";
    $("out-docr-tail").textContent="la cola supuesta "
      +"pesa poco: de 5 a 10 anos supuestos el PV "
      +"supuesto solo suma $"
      +fmt(a.ladder[4].pvShare-a.ladder[2].pvShare)
      +" M supuestos";
    $("out-docr-ladder").textContent=a.ladder.map((r)=>
      r.years+" anos supuestos: PV supuesto $"
      +fmt(r.pvShare)+" M supuestos").join(" · ");
  }
  $("docr-upfront").addEventListener("input",render);
  render();
}
