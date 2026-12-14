"use strict";
/* Licencia de asiento club, CSL (ola 39).
   ILUSTRATIVO etiquetado: precios y plazo supuestos.
   Identico a crossover/club_seat_license.py. */
const CSL_YEARS=10,CSL_DISCOUNT=0.05,CSL_UPFRONT=15000;
function cslPvAnnual(amount,growth=0){
  let total=0;
  for(let t=0;t<CSL_YEARS;t++)
    total+=amount*Math.pow(1+growth,t)
      /Math.pow(1+CSL_DISCOUNT,t);
  return total;}
function cslEac(pv){
  return pv*CSL_DISCOUNT
    /(1-Math.pow(1+CSL_DISCOUNT,-CSL_YEARS));}
function analyzeClubSeatLicense(annual=6000){
  if(!(annual>0))
    throw new Error("cuota club supuesta positiva");
  const cslPv=CSL_UPFRONT+cslPvAnnual(annual);
  const pslPv=25000+cslPvAnnual(2000,0.03)
    -25000/Math.pow(1+CSL_DISCOUNT,CSL_YEARS);
  const perPv=cslPvAnnual(450*10);
  const annuity=cslPvAnnual(1);
  return {years:CSL_YEARS,annual,cslPv,
    cslEac:cslEac(cslPv),pslPv,pslEac:cslEac(pslPv),
    perGamePv:perPv,perGameEac:cslEac(perPv),
    amenityBreakevenVsPsl:(cslPv-pslPv)/annuity,
    amenityBreakevenVsPerGame:(cslPv-perPv)/annuity,
    upfrontEac:cslEac(CSL_UPFRONT),
    ladder:[4000,5000,6000,7000].map((a)=>({annual:a,
      cslPv:CSL_UPFRONT+cslPvAnnual(a),
      cslEac:cslEac(CSL_UPFRONT+cslPvAnnual(a))}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeClubSeatLicense};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const annual=Number($("csl-annual").value);
    const a=analyzeClubSeatLicense(annual);
    $("val-csl-annual").textContent="cuota club "
      +"supuesta $"+fmt(annual)+" supuestos/año supuesto";
    $("out-csl-main").textContent="CSL supuesta PV "
      +"supuesto $"+fmt(a.cslPv)+" supuestos (EAC "
      +"supuesto $"+fmt(a.cslEac)+" supuestos) contra "
      +"PSL supuesta PV supuesto $"+fmt(a.pslPv)
      +" supuestos y premium suelto supuesto $"
      +fmt(a.perGamePv)+" supuestos";
    $("out-csl-amenity").textContent="amenidades "
      +"supuestas de equilibrio: $"
      +fmt(a.amenityBreakevenVsPsl)+" supuestos/año "
      +"supuesto sobre la PSL supuesta; $"
      +fmt(a.amenityBreakevenVsPerGame)
      +" supuestos/año supuesto sobre el premium "
      +"suelto supuesto";
    $("out-csl-upfront").textContent="upfront "
      +"supuesto $15.000 supuestos no transferible: "
      +"EAC supuesto $"+fmt(a.upfrontEac)
      +" supuestos, costo hundido supuesto al salir";
    $("out-csl-ladder").textContent=a.ladder.map((r)=>
      "cuota supuesta $"+fmt(r.annual)+": PV supuesto $"
      +fmt(r.cslPv)+" supuestos").join(" · ");
  }
  $("csl-annual").addEventListener("input",render);
  render();
}
