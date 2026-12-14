"use strict";
/* Concesiones dinamicas por ventana (ola 35).
   ILUSTRATIVO etiquetado: escalas, elasticidades,
   costo e inventario supuestos. Identico a
   crossover/concession_dynamic.py. */
const CDYN_WINDOWS=[["antes",0.6,-2.2],
  ["medio tiempo",1.6,-1.2],["cierre",0.4,-1.5]];
const CDYN_COST=3.0;
function cdynQ(scale,eps,price){
  return scale*10000*Math.pow(price/10,eps);}
function cdynPrices(lam){
  return CDYN_WINDOWS.map((w)=>(CDYN_COST+lam)*w[2]/(w[2]+1));}
function cdynTotal(lam){
  const ps=cdynPrices(lam);
  return CDYN_WINDOWS.reduce((s,w,i)=>s+cdynQ(w[1],w[2],ps[i]),0);}
function cdynLambda(inventory){
  if(inventory<=0) throw new Error("inventario supuesto > 0");
  if(cdynTotal(0)<=inventory) return 0;
  let lo=0,hi=1;
  while(cdynTotal(hi)>inventory) hi*=2;
  for(let i=0;i<200;i++){const mid=(lo+hi)/2;
    if(cdynTotal(mid)>inventory) lo=mid; else hi=mid;}
  return (lo+hi)/2;}
function cdynStatic(inventory){
  const total=(p)=>CDYN_WINDOWS.reduce(
    (s,w)=>s+cdynQ(w[1],w[2],p),0);
  let lo=CDYN_COST,hi=CDYN_COST+1;
  while(total(hi)>inventory) hi*=2;
  for(let i=0;i<200;i++){const mid=(lo+hi)/2;
    if(total(mid)>inventory) lo=mid; else hi=mid;}
  return (lo+hi)/2;}
function analyzeConcessionDynamic(inventory=30000){
  if(inventory<=0) throw new Error("inventario supuesto > 0");
  const lam=cdynLambda(inventory),ps=cdynPrices(lam);
  const rows=CDYN_WINDOWS.map((w,i)=>({window:w[0],scale:w[1],
    elasticity:w[2],price:ps[i],quantity:cdynQ(w[1],w[2],ps[i])}));
  const pStatic=cdynStatic(inventory);
  const profit=(rs)=>rs.reduce(
    (s,r)=>s+(r.price-CDYN_COST)*r.quantity,0);
  const staticRows=CDYN_WINDOWS.map((w)=>({window:w[0],
    price:pStatic,quantity:cdynQ(w[1],w[2],pStatic)}));
  return {inventory,cost:CDYN_COST,lambda:lam,rows,
    totalQuantity:rows.reduce((s,r)=>s+r.quantity,0),
    profitDynamic:profit(rows),staticPrice:pStatic,staticRows,
    profitStatic:profit(staticRows),
    gainPct:profit(rows)/profit(staticRows)-1,
    ladder:[20000,30000,45000,60000].map((inv)=>{
      const l=cdynLambda(inv),pp=cdynPrices(l);
      return {inventory:inv,lambda:l,prices:pp,
        profit:CDYN_WINDOWS.reduce((s,w,i)=>
          s+(pp[i]-CDYN_COST)*cdynQ(w[1],w[2],pp[i]),0)};})};}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeConcessionDynamic};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=2)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  function render(){
    const inv=Number($("cdyn-inv").value)*1000;
    const a=analyzeConcessionDynamic(inv);
    $("val-cdyn-inv").textContent="inventario supuesto "
      +fmt(inv,0)+" unidades supuestas (costo supuesto $3)";
    $("out-cdyn-main").textContent=a.rows.map((r)=>
      r.window+" $"+fmt(r.price)+" supuesto").join(" · ");
    $("out-cdyn-profit").textContent="beneficio supuesto $"
      +fmt(a.profitDynamic,0)+" contra $"
      +fmt(a.profitStatic,0)+" del precio unico supuesto $"
      +fmt(a.staticPrice)+" (+"+fmt(a.gainPct*100,1)
      +" % supuesto)";
    $("out-cdyn-shadow").textContent="precio sombra supuesto $"
      +fmt(a.lambda)+"; vende "+fmt(a.totalQuantity,0)
      +" unidades supuestas de "+fmt(inv,0);
    $("out-cdyn-ladder").textContent=a.ladder.map((r)=>
      "inv. supuesto "+fmt(r.inventory,0)+": $"
      +fmt(r.profit,0)+" supuestos").join(" · ");
  }
  $("cdyn-inv").addEventListener("input",render);
  render();
}
