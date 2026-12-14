"use strict";
/* Precio del estacionamiento de evento (ola 36).
   ILUSTRATIVO etiquetado: demanda, capacidad, costo
   y externalidad supuestos. Identico a
   crossover/parking_event_pricing.py. */
const PEP_A=3200,PEP_B=60,PEP_CAP=1800,PEP_COST=2;
function pepAt(price,ext){
  const qDemand=Math.max(0,PEP_A-PEP_B*price);
  const sold=Math.min(PEP_CAP,qDemand);
  return {price,demand:qDemand,sold,occupancy:sold/PEP_CAP,
    revenue:price*sold,profit:(price-PEP_COST)*sold,
    turnedAway:Math.max(0,qDemand-PEP_CAP),
    externalityCost:ext*sold};}
function pepMono(marginal){return (PEP_A/PEP_B+marginal)/2;}
function analyzeParkingEventPricing(externality=8){
  if(externality<0) throw new Error("externalidad supuesta >= 0");
  const fill=pepAt((PEP_A-PEP_CAP)/PEP_B,externality);
  const cheap=pepAt(15,externality);
  return {capacity:PEP_CAP,cost:PEP_COST,externality,fill,
    profitMax:pepAt(pepMono(PEP_COST),externality),
    social:pepAt(pepMono(PEP_COST+externality),externality),
    cheap,revenueForgoneCheap:fill.revenue-cheap.revenue,
    ladder:[0,4,8,16].map((ext)=>{
      const r=pepAt(pepMono(PEP_COST+ext),ext);
      return {externality:ext,price:r.price,sold:r.sold,
        occupancy:r.occupancy};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeParkingEventPricing};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const ext=Number($("pep-ext").value);
    const a=analyzeParkingEventPricing(ext);
    $("val-pep-ext").textContent="externalidad supuesta $"
      +fmt(ext,0)+"/auto supuesto (capacidad supuesta "
      +"1.800 lugares)";
    $("out-pep-main").textContent="llenar justo: $"
      +fmt(a.fill.price)+" supuesto, "+fmt(a.fill.sold,0)
      +" autos supuestos, beneficio supuesto $"
      +fmt(a.fill.profit,0);
    $("out-pep-profit").textContent="beneficio máximo "
      +"supuesto: $"+fmt(a.profitMax.price)+" supuesto, "
      +fmt(a.profitMax.sold,0)+" autos supuestos ("
      +fmt(a.profitMax.occupancy*100,1)+" % supuesto), $"
      +fmt(a.profitMax.profit,0)+" supuestos";
    $("out-pep-social").textContent="precio social supuesto: $"
      +fmt(a.social.price)+" supuesto, "
      +fmt(a.social.sold,0)+" autos supuestos ("
      +fmt(a.social.occupancy*100,1)+" % supuesto); a $15 "
      +"supuesto se rechazan "+fmt(a.cheap.turnedAway,0)
      +" autos supuestos";
    $("out-pep-ladder").textContent=a.ladder.map((r)=>
      "ext. supuesta $"+fmt(r.externality,0)+": $"
      +fmt(r.price)+" supuesto, "
      +fmt(r.occupancy*100,1)+" % supuesto").join(" · ");
  }
  $("pep-ext").addEventListener("input",render);
  render();
}
