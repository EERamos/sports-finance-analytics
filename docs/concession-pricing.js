"use strict";
/* Elasticidad de concesiones (ola 28). ILUSTRATIVO
   etiquetado: precio, demanda, costo y capacidad supuestos.
   Idéntico a crossover/concession_pricing.py. */
const CP_LADDER=[-0.8,-1.2,-1.5,-1.8,-2.2];
function cpQuantity(price,elasticity,p0=10,q0=20000){
  if(price<=0||elasticity>=0) throw new Error("supuestos");
  return q0*Math.pow(price/p0,elasticity);}
function cpProfit(price,elasticity,cost=3){
  return (price-cost)*cpQuantity(price,elasticity);}
function cpOptimal(elasticity,cost=3){
  if(elasticity>=-1) return null;
  return cost*elasticity/(elasticity+1);}
function analyzeConcessionPricing(elasticity=-1.8){
  const p0=10,q0=20000,cost=3,capacity=25000;
  const pStar=cpOptimal(elasticity,cost);
  const pCapacity=p0*Math.pow(capacity/q0,1/elasticity);
  let pFeasible=null;
  if(pStar!==null)
    pFeasible=cpQuantity(pStar,elasticity)>capacity
      ?pCapacity:pStar;
  return {elasticity,p0,q0,cost,capacity,
    profitCurrent:cpProfit(p0,elasticity),
    revenueCurrent:p0*q0,pStar,
    qStar:pStar===null?null:cpQuantity(pStar,elasticity),
    profitStar:pStar===null?null:cpProfit(pStar,elasticity),
    pCapacity,pFeasible,
    qFeasible:pFeasible===null?null
      :cpQuantity(pFeasible,elasticity),
    profitFeasible:pFeasible===null?null
      :cpProfit(pFeasible,elasticity),
    ladder:CP_LADDER.map((eps)=>{
      const ps=cpOptimal(eps,cost);
      return {elasticity:eps,pStar:ps,
        qStar:ps===null?null:cpQuantity(ps,eps),
        profitStar:ps===null?null:cpProfit(ps,eps),
        profitCurrent:cpProfit(p0,eps)};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeConcessionPricing,cpQuantity,
    cpProfit,CP_LADDER};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=0)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const eps=Number($("cp-eps").value)/10;
    $("val-cp-eps").textContent="ε = "+fmt(eps,1)+" supuesto";
    const a=analyzeConcessionPricing(eps);
    $("out-cp-main").textContent=a.pStar===null
      ?"con ε ≥ −1 el modelo dice «sube sin límite»: es el "
        +"modelo rompiéndose, no un consejo"
      :"P* sin restricción $"+fmt(a.pStar,2)+" supuestos, "
        +fmt(a.qStar)+" unidades, beneficio $"
        +fmt(a.profitStar)+" supuestos/partido";
    $("out-cp-feasible").textContent=a.pFeasible===null
      ?"sin óptimo interior con esta elasticidad supuesta"
      :"factible con cocina supuesta de 25.000: $"
        +fmt(a.pFeasible,2)+", "+fmt(a.qFeasible)
        +" unidades, beneficio $"+fmt(a.profitFeasible)
        +" contra $"+fmt(a.profitCurrent)+" a $10 supuestos";
    $("out-cp-capacity").textContent="precio que llena justo "
      +"la capacidad supuesta: $"+fmt(a.pCapacity,2);
    $("out-cp-ladder").textContent=a.ladder.map((r)=>
      "ε "+fmt(r.elasticity,1)+": "
      +(r.pStar===null?"sin óptimo interior"
        :"P* $"+fmt(r.pStar,2)+", beneficio $"
          +fmt(r.profitStar))).join(" · ");
  }
  $("cp-eps").addEventListener("input",render);
  render();
}
