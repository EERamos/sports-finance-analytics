"use strict";
/* Derechos de podcast (ola 43). ILUSTRATIVO etiquetado:
   descargas supuestas 1,5 M supuestas/mes supuesto, 2
   espacios supuestos, CPM supuesto $30 supuesto,
   llenado supuesto 80 % supuesto, crecimiento supuesto
   15 % supuesto, participacion supuesta 60 % supuesta.
   Identico a crossover/podcast_rights.py. */
const PR_GROWTH=0.15,PR_SHARE=0.60,PR_DISCOUNT=0.10;
const PR_YEARS=3,PR_LADDER=[1,2,3,4,5];
function prGrossYear1(downloads){
  return downloads*12*2*30*0.80/1000;}
function prSharePv(share,years,downloads){
  const gross=prGrossYear1(downloads);
  let pv=0;
  for(let t=1;t<=years;t++)
    pv+=gross*Math.pow(1+PR_GROWTH,t-1)*share
      /Math.pow(1+PR_DISCOUNT,t);
  return pv;}
function analyzePodcastRights(upfront=1.2){
  if(!(upfront>0))
    throw new Error("licencia supuesta positiva");
  const downloads=1.5;
  const pv=prSharePv(PR_SHARE,PR_YEARS,downloads);
  const pvGross=prSharePv(1,PR_YEARS,downloads);
  return {upfront,share:PR_SHARE,years:PR_YEARS,
    downloads,grossYear1:prGrossYear1(downloads),
    pvShare:pv,pvGross,gap:pv-upfront,
    breakevenShare:upfront/pvGross,
    breakevenDownloads:downloads*upfront/pv,
    ladder:PR_LADDER.map((y)=>({years:y,
      pvShare:prSharePv(PR_SHARE,y,downloads)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzePodcastRights};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const upfront=Number($("pr-upfront").value);
    const a=analyzePodcastRights(upfront);
    $("val-pr-upfront").textContent="licencia supuesta $"
      +fmt(upfront,1)+" M supuestos";
    $("out-pr-main").textContent="bruto supuesto año "
      +"supuesto uno $"+fmt(a.grossYear1,3)+" M "
      +"supuestos; PV supuesto de la participación "
      +"supuesta $"+fmt(a.pvShare)+" M supuestos contra "
      +"licencia supuesta $"+fmt(a.upfront,1)+" M "
      +"supuestos (brecha supuesta $"+fmt(a.gap)+" M "
      +"supuestos)";
    $("out-pr-breakeven").textContent="participación "
      +"supuesta de equilibrio "
      +fmt(a.breakevenShare*100,1)+"% supuesta; "
      +"descargas supuestas de equilibrio "
      +fmt(a.breakevenDownloads)+" M supuestas/mes "
      +"supuesto";
    $("out-pr-growth").textContent="el bruto supuesto "
      +"crece "+fmt(PR_GROWTH*100,0)+"% supuesto/año "
      +"supuesto: el plazo supuesto añade, no gotea";
    $("out-pr-ladder").textContent=a.ladder.map((r)=>
      r.years+" años supuestos: PV supuesto $"
      +fmt(r.pvShare)+" M supuestos").join(" · ");
  }
  $("pr-upfront").addEventListener("input",render);
  render();
}
