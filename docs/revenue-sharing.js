"use strict";
/* Reparto de ingresos e impuesto de equilibrio (ola 12), SIMULADOR ILUSTRATIVO: ninguna liga ni cifra real. Liga
   hipotética de 8 equipos; pool de fracción s + impuesto t sobre
   el exceso sobre la mediana, repartido en partes iguales. Suma
   cero: cambia la dispersión (Gini, máx/mín), no el total. Mismas
   fórmulas que crossover/revenue_sharing.py. */
const REVENUES=[400,320,260,210,170,140,115,95];
function gini(values){
  const xs=[...values].sort((a,b)=>a-b), n=xs.length;
  const total=xs.reduce((s,x)=>s+x,0);
  return xs.reduce((s,x,i)=>s+(2*(i+1)-n-1)*x,0)/(n*total);
}
function analyzeRevenueSharing(poolShare=0.40,taxRate=0.20){
  const rev=REVENUES, ordered=[...rev].sort((a,b)=>a-b);
  const median=0.5*(ordered[3]+ordered[4]);
  const taxes=rev.map((r)=>taxRate*Math.max(0,r-median));
  const pool=poolShare*rev.reduce((s,r)=>s+r,0)
    +taxes.reduce((s,t)=>s+t,0);
  const shareEach=pool/rev.length;
  const post=rev.map((r,i)=>r*(1-poolShare)-taxes[i]+shareEach);
  return {revenues:rev.slice(),post,median,pool,shareEach,taxes,
    total:rev.reduce((s,r)=>s+r,0),
    totalPost:post.reduce((s,r)=>s+r,0),
    giniBefore:gini(rev),giniAfter:gini(post),
    ratioBefore:Math.max(...rev)/Math.min(...rev),
    ratioAfter:Math.max(...post)/Math.min(...post),
    marginalKeep:(1-poolShare)+poolShare/rev.length};
}
if(typeof module!=="undefined"&&module.exports){
  module.exports={analyzeRevenueSharing,REVENUES};}
if(typeof document!=="undefined"){
  const $=(id)=>document.getElementById(id);
  const fmt=(x,d=1)=>x.toLocaleString("es-MX",
    {minimumFractionDigits:d,maximumFractionDigits:d});
  const ids=["rs-pool","rs-tax"];
  function render(){
    const s=Number($("rs-pool").value)/100,
      t=Number($("rs-tax").value)/100;
    $("val-rs-pool").textContent=fmt(s*100,0)+" %";
    $("val-rs-tax").textContent=fmt(t*100,0)+" %";
    const a=analyzeRevenueSharing(s,t);
    $("out-rs-gini").textContent=fmt(a.giniBefore,3)+" → "
      +fmt(a.giniAfter,3);
    $("out-rs-ratio").textContent=fmt(a.ratioBefore,2)+"× → "
      +fmt(a.ratioAfter,2)+"×";
    $("out-rs-pool").textContent="$"+fmt(a.pool,0)+" M";
    $("out-rs-top").textContent="$"+fmt(a.post[0],0)+" M";
    $("out-rs-bottom").textContent="$"+fmt(a.post[7],0)+" M";
    $("out-rs-keep").textContent=fmt(a.marginalKeep*100,0)+" ¢";
  }
  ids.forEach((id)=>$(id).addEventListener("input",render)); render();
}
