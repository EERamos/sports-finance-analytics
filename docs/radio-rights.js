"use strict";
/* Derechos de radio (ola 44). ILUSTRATIVO etiquetado:
   AQH supuesto 40 mil supuestos, 12 espacios supuestos,
   82 partidos supuestos, CPM supuesto $18 supuesto,
   llenado supuesto 70 % supuesto, erosion supuesta
   5 % supuesto, participacion supuesta 60 % supuesta.
   Identico a crossover/radio_rights.py. */
const RR_EROSION=0.05,RR_SHARE=0.60,RR_DISCOUNT=0.10;
const RR_YEARS=4,RR_LADDER=[1,2,3,4,5],RR_AQH=40;
function rrGrossYear1(aqh){
  return aqh/1000*12*82*18*0.70/1000;}
function rrSharePv(share,years,aqh){
  const gross=rrGrossYear1(aqh);
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1-RR_EROSION,t-1)*share
      /Math.pow(1+RR_DISCOUNT,t);
  return pv;}
function analyzeRadioRights(upfront=0.8){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const pv=rrSharePv(RR_SHARE,RR_YEARS,RR_AQH);
  const pvGross=rrSharePv(1,RR_YEARS,RR_AQH);
  return {upfront,share:RR_SHARE,years:RR_YEARS,
    aqhThousands:RR_AQH,grossYear1:rrGrossYear1(RR_AQH),
    pvShare:pv,pvGross,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenAqh:RR_AQH*upfront/pv,
    ladder:RR_LADDER.map((y)=>({years:y,
      pvShare:rrSharePv(RR_SHARE,y,RR_AQH)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeRadioRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("rr-upfront").value);
    const a=analyzeRadioRights(upfront);
    $("val-rr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,1)+" M supuestos";
    $("out-rr-main").textContent="bruto supuesto año "
      +"supuesto uno $"+fmt(a.grossYear1,3)+" M "
      +"supuestos; PV supuesto de la participación "
      +"supuesta $"+fmt(a.pvShare)+" M supuestos contra "
      +"licencia supuesta $"+fmt(a.upfront,1)+" M "
      +"supuestos (brecha supuesta $"+fmt(a.gap)+" M "
      +"supuestos)";
    $("out-rr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+"% supuesta; AQH "
      +"supuesto de equilibrio "+fmt(a.breakevenAqh,1)
      +" mil supuestos";
    $("out-rr-erosion").textContent="la audiencia "
      +"supuesta erosiona "+fmt(RR_EROSION*100,0)
      +"% supuesto/año supuesto: el inventario supuesto "
      +"es perecedero, no se guarda";
    $("out-rr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: PV supuesto $"
      +fmt(r.pvShare)+" M supuestos").join(" · ");
  }
  $("rr-upfront").addEventListener("input",render);
  render();
}
