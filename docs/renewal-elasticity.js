"use strict";
/* Elasticidad de renovacion de abonos (ola 34).
   ILUSTRATIVO etiquetado: precio, renovacion base y
   elasticidad supuestos. Identico a
   crossover/renewal_elasticity.py. */
const RE_PRICE=1000,RE_BASE=0.85,RE_CHANGE=0.10;
function reRenewal(eps){
  if(eps<0) throw new Error("elasticidad supuesta >= 0");
  return Math.min(1,RE_BASE*Math.pow(1+RE_CHANGE,-eps));}
function analyzeRenewalElasticity(elasticity=0.6){
  if(elasticity<0) throw new Error("elasticidad supuesta >= 0");
  const price=RE_PRICE*(1+RE_CHANGE);
  const baseRevenue=RE_PRICE*RE_BASE;
  const revenue=price*reRenewal(elasticity);
  return {elasticity,priceChange:RE_CHANGE,
    basePrice:RE_PRICE,price,baseRenewal:RE_BASE,
    renewal:reRenewal(elasticity),baseRevenue,revenue,
    revenueChangePct:revenue/baseRevenue-1,
    breakevenElasticity:1,
    breakevenRenewal:RE_BASE/(1+RE_CHANGE),
    ladder:[0.2,0.6,1.0,1.4,1.8].map((e)=>({
      elasticity:e,renewal:reRenewal(e),
      revenue:price*reRenewal(e)}))};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeRenewalElasticity};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const signed=(x,d=1)=>(x>0?"+":"")+fmt(x,d);
  function render(){
    const eps=Number($("re-eps").value)/100;
    const a=analyzeRenewalElasticity(eps);
    $("val-re-eps").textContent="elasticidad supuesta "
      +fmt(eps)+" (abono supuesto $1.000 a $1.100 "
      +"supuestos, renovacion base supuesta 85 %)";
    $("out-re-main").textContent="renovacion supuesta "
      +fmt(a.baseRenewal*100,1)+" % a "
      +fmt(a.renewal*100,1)+" %";
    $("out-re-revenue").textContent="ingreso por abonado "
      +"inicial supuesto $"+fmt(a.baseRevenue,0)+" a $"
      +fmt(a.revenue,0)+" supuestos ("
      +signed(a.revenueChangePct*100)+" % supuesto)";
    $("out-re-threshold").textContent="umbral exacto: "
      +"elasticidad supuesta 1,00 empata (piso de "
      +"renovacion supuesta "
      +fmt(a.breakevenRenewal*100,1)+" %); arriba de 1 "
      +"la subida supuesta destruye ingreso";
    $("out-re-ladder").textContent=a.ladder.map((r)=>
      "eps supuesta "+fmt(r.elasticity)+": renovacion "
      +fmt(r.renewal*100,1)+" %, ingreso $"
      +fmt(r.revenue,0)+" supuestos").join(" · ");
  }
  $("re-eps").addEventListener("input",render);
  render();
}
