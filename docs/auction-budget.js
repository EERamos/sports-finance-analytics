"use strict";
/* Presupuesto de subasta por posición (ola 15). Ilustrativo: curvas
   inventadas V=A(1-exp(-x/s)), óptimo por marginales iguales
   (water-filling), idéntico a crossover/auction_budget.py.
   B=200: QB 61,4 / RB 51,8 / WR 54,9 / TE 31,8, valor 188,7 vs
   186,2 del reparto igual (+1,4 %). Ningún jugador ni liga real. */
const AB_POSITIONS=[["QB",60,25],["RB",55,20],["WR",55,22],["TE",35,12]];
function analyzeAuctionBudget(budget=200,qbScarcity=1,steepness=1){
  const curves=AB_POSITIONS.map(([name,a,s])=>
    [name,a*(name==="QB"?qbScarcity:1),s/steepness]);
  const spend=(lam)=>curves.reduce((sum,[,a,s])=>
    sum+(lam<a/s?s*Math.log((a/s)/lam):0),0);
  let lo=1e-9,hi=Math.max(...curves.map(([,a,s])=>a/s));
  for(let i=0;i<200;i++){const mid=(lo+hi)/2;
    if(spend(mid)>budget)lo=mid;else hi=mid;}
  const lam=(lo+hi)/2;
  const rows=curves.map(([name,a,s])=>{
    const x=lam<a/s?s*Math.log((a/s)/lam):0;
    return {position:name,spend:x,
      value:a*(1-Math.exp(-x/s)),marginal:(a/s)*Math.exp(-x/s)};});
  const total=rows.reduce((sum,r)=>sum+r.value,0);
  const equalEach=budget/curves.length;
  const equalTotal=curves.reduce((sum,[,a,s])=>
    sum+a*(1-Math.exp(-equalEach/s)),0);
  return {budget,qbScarcity,steepness,lambda:lam,rows,
    spent:rows.reduce((sum,r)=>sum+r.spend,0),
    totalValue:total,equalValue:equalTotal,gain:total-equalTotal,
    gainPct:100*(total/equalTotal-1)};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeAuctionBudget};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["ab-budget","ab-scarcity","ab-steep"];
  function render(){
    const budget=Number($("ab-budget").value),
      scarcity=Number($("ab-scarcity").value)/100,
      steep=Number($("ab-steep").value)/100;
    $("val-ab-budget").textContent=fmt(budget,0)+" unidades";
    $("val-ab-scarcity").textContent="×"+fmt(scarcity,2);
    $("val-ab-steep").textContent="×"+fmt(steep,2);
    const a=analyzeAuctionBudget(budget,scarcity,steep);
    $("out-ab-split").textContent=a.rows.map(
      (r)=>r.position+" "+fmt(r.spend)).join(" · ");
    $("out-ab-total").textContent=fmt(a.totalValue)+" vs "
      +fmt(a.equalValue)+" igual";
    $("out-ab-gain").textContent="+"+fmt(a.gain)+" (+"
      +fmt(a.gainPct)+" %)";
    $("out-ab-lambda").textContent=fmt(a.lambda,2)
      +" valor por unidad extra";
    $("out-ab-values").textContent=a.rows.map(
      (r)=>r.position+" "+fmt(r.value)).join(" · ");
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
