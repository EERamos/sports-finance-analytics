"use strict";
/* Precio dinámico de boletos (ola 11), simulador ILUSTRATIVO:
   demanda isoelástica D=D0*m*(p/p0)^-eps (eps>1, supuesto del
   lector, no estimado), capacidad fija, inventario perecedero.
   Ningún equipo ni precio real. Mismas fórmulas que
   crossover/ticket_pricing.py. */
function analyzeTickets(capacity=20000,baseDemand=26000,refPrice=50,
    elasticity=1.4,price=50,multiplier=1,marginalCost=5){
  const demand=baseDemand*multiplier*Math.pow(price/refPrice,-elasticity);
  const sales=Math.min(capacity,demand);
  const clearing=refPrice*Math.pow(baseDemand*multiplier/capacity,
    1/elasticity);
  const monopoly=marginalCost*elasticity/(elasticity-1);
  const demandAtMonopoly=monopoly>0?baseDemand*multiplier
    *Math.pow(monopoly/refPrice,-elasticity):Infinity;
  const optimal=demandAtMonopoly>=capacity?clearing:monopoly;
  const optSales=Math.min(capacity,baseDemand*multiplier
    *Math.pow(optimal/refPrice,-elasticity));
  return {demandAtPrice:demand,sales,turnedAway:Math.max(demand-capacity,0),
    unsold:capacity-sales,occupancy:sales/capacity,revenue:price*sales,
    profit:(price-marginalCost)*sales,clearingPrice:clearing,
    clearingRevenue:clearing*capacity,optimalPrice:optimal,
    optimalRevenue:optimal*optSales,
    capacityBinds:demandAtMonopoly>=capacity};
}
function dynamicPrice(remainingDemandAtRef,remainingSeats,refPrice=50,
    elasticity=1.4){
  return refPrice*Math.pow(remainingDemandAtRef/remainingSeats,
    1/elasticity);}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeTickets,dynamicPrice};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["tp-price","tp-demand","tp-elasticity","tp-multiplier"];
  function render(){
    const price=Number($("tp-price").value);
    const demand=Number($("tp-demand").value)*1000;
    const eps=Number($("tp-elasticity").value)/10;
    const mult=Number($("tp-multiplier").value)/100;
    $("val-tp-price").textContent="$"+fmt(price);
    $("val-tp-demand").textContent=fmt(demand);
    $("val-tp-elasticity").textContent=fmt(eps,1);
    $("val-tp-multiplier").textContent="×"+fmt(mult,2);
    const a=analyzeTickets(20000,demand,50,eps,price,mult,5);
    $("out-tp-sales").textContent=fmt(a.sales);
    $("out-tp-revenue").textContent="$"+fmt(a.revenue/1e6,2)+" M";
    $("out-tp-occupancy").textContent=fmt(a.occupancy*100,0)+" %";
    $("out-tp-clearing").textContent="$"+fmt(a.clearingPrice,2);
    $("out-tp-clearing-rev").textContent="$"
      +fmt(a.clearingRevenue/1e6,2)+" M";
    $("out-tp-left").textContent=a.turnedAway>0
      ?fmt(a.turnedAway)+" fuera":fmt(a.unsold)+" vacíos";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
